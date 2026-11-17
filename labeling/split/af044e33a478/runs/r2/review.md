# Split extraction, a trial — AI Can Help Workers Gain New Technical Capabilities Without Gaining Knowledge (af044e33a478)

Four passes run 2026-11-17 06:04 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 133,146 input and 120,392 output tokens, about $1.71. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Coding task | Write Python code to clean and answer questions about two datasets. A post-experiment survey also tested retained data science knowledge without AI. | BCG consultants | p. 4 ✓ “The first task was a coding task testing workers’ ability to write code in Python.” |
| T2 | Statistics task | Identify and correct modeling errors, interpret residual plots, and calculate situational probability. A post-experiment survey tested retention without AI. | BCG consultants | p. 5 ✓ “The second task measured statistical understanding, the ability to fact-check GenAI’s statistical analysis recommendations” |
| T3 | Prediction task | Build a predictive model using historical data to develop an investment strategy. A post-experiment survey tested retention without AI. | BCG consultants | p. 5 ✓ “The third task was a prediction task, which required workers to create a predictive model using historical data on international football games” |
| T4 | First assigned task | The first data science task randomly assigned to the worker (either coding, statistics, or prediction). | BCG consultants | p. 5 ✓ “each participant two of the three tasks randomly, with the task order being randomized” |
| T5 | Second assigned task | The second data science task randomly assigned to the worker (either coding, statistics, or prediction). | BCG consultants | p. 5 ✓ “each participant two of the three tasks randomly, with the task order being randomized” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5 | yes | placebo_tool | Control | training on using Stack Overflow and other resources commonly used by data scientists | BCG consultants | 493 | p. 6 ✓ “Total workers allocated 983 493 493” | p. 2 ✓ “a control group, which receives training on using Stack Overflow and other resources commonly used by data scientists.” |
| T1 | T1, T2, T3, T4, T5 |  |  | Treatment | access to and training in ChatGPT (GPT-4) | BCG consultants | 493 | p. 6 ✓ “Total workers allocated 983 493 493” | p. 2 ✓ “a treatment group, which receives access to and training in ChatGPT” |
| C2 | T1, T2, T3 | yes | expert_benchmark | Data scientists | completed the tasks used in the experiment without using AI | BCG data scientists | 44 | p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark” | p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark for the “typical performance of a data scientist.”” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Submitted coding task | indicator | up | performance | completion_share | productivity_time | worker | binary indicator of whether any answer was submitted | p. 6 ✓ “Effect of treatment on submitting each task... completed coding task” |
| O2 | Submitted statistics task | indicator | up | performance | completion_share | productivity_time | worker | binary indicator of whether any answer was submitted | p. 6 ✓ “Effect of treatment on submitting each task... completed statistics task” |
| O3 | Submitted prediction task | indicator | up | performance | completion_share | productivity_time | worker | binary indicator of whether any answer was submitted | p. 6 ✓ “Effect of treatment on submitting each task... completed predictions task” |
| O4 | Submitted first assigned task | indicator | up | performance | completion_share | productivity_time | worker | binary indicator of whether any answer was submitted for the first task | p. 6 ✓ “Flow from initial allocation into analysis sample... completed first task” |
| O5 | Submitted second assigned task | indicator | up | performance | completion_share | productivity_time | worker | binary indicator of whether any answer was submitted for the second task | p. 6 ✓ “Flow from initial allocation into analysis sample... completed second task” |
| O6 | Minutes on coding task | minutes | down | performance | duration | productivity_time | worker | time taken by the worker to complete the task | p. 24 ✓ “The outcome in Column (3) is the number of minutes spent on the Coding task.” |
| O7 | Minutes on statistics task | minutes | down | performance | duration | productivity_time | worker | time taken by the worker to complete the task | p. 24 ✓ “The outcome in Column (1) is the number of minutes they spent on the Statistics task.” |
| O8 | Minutes on prediction task | minutes | down | performance | duration | productivity_time | worker | time taken by the worker to complete the task | p. 24 ✓ “The outcome in Column (2) is the number of minutes spent on the Problem Solving and Prediction task.” |
| O9 | Coding Task Score | score | up | performance | rating | productivity_quality | output | weighted correctness score by rubric, normalized to data scientists | p. 8 ✓ “The first outcome is the percentage of correct steps they take in answering the coding question.” |
| O10 | Statistics Task Score | score | up | performance | rating | productivity_quality | output | weighted correctness score by rubric, normalized to data scientists | p. 8 ✓ “The second outcome is the sum of the workers’ scores on each statistics question, divided by the total number of possible points.” |
| O11 | Prediction Task Score | score | up | performance | rating | productivity_quality | output | distance of predictability vectors submitted to the data scientists benchmark | p. 8 ✓ “The third outcome is the score they received on the prediction problem, which is 1 minus their mean absolute error.” |
| O12 | Data Cleaning | score | up | performance | pass_rate | productivity_quality | output | binary grade on a set of actions in Python | p. 37 ✓ “The first outcome is whether or not the worker correctly cleaned the data.” |
| O13 | Data Correct | score | up | performance | pass_rate | productivity_quality | output | binary grade on a set of actions in Python | p. 37 ✓ “The second outcome is whether or not they correctly handle nulls and duplicates.” |
| O14 | Merge & Filter | score | up | performance | pass_rate | productivity_quality | output | binary grade on a set of actions in Python | p. 37 ✓ “The third outcome is whether or not they correctly merge and then filter a dataset.” |
| O15 | Identifying Errors | score | up | performance | rating | productivity_quality | output | graded score on the specific set of problems | p. 39 ✓ “The first outcome is the workers’ score on a problem where they must identify errors in statistical reasoning.” |
| O16 | Visual ML Questions | score | up | performance | rating | productivity_quality | output | graded score on the specific set of problems | p. 39 ✓ “The second outcome is their score on questions where they look at data plotted and decide what types of classifier to use on it.” |
| O17 | Probability Questions | score | up | performance | rating | productivity_quality | output | graded score on the specific set of problems | p. 39 ✓ “The third outcome is their score on probability questions.” |
| O18 | Process Score | score | up | performance | rating | productivity_quality | output | percentage of correct steps taken in the prediction task | p. 39 ✓ “The second outcome is the percentage of “correct” steps they took.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 1, Table B4 | In Coding task, Treatment versus Control on Submitted coding task, for Full sample | p. 23 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |
| E2 | T1 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table B6 | In Coding task, Treatment versus Control on Minutes on coding task, for Full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion.” |
| E3 | T1 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Table B3, Fig. 1, Table B15, Table B16 | In Coding task, Treatment versus Control on Coding Task Score, for Full sample | p. 8 ✓ “This plot reports the effect of the treatment on the workers’ performance across the 3 tasks.” |
| E4 | T1 | C vs C2 | O9 | Full sample |  | vs_benchmark |  | Table B9, Fig. 1 | In Coding task, Control versus Data scientists on Coding Task Score, for Full sample | p. 2 ✓ “we measure the treatment and control group workers’ performance by comparing their output to a benchmark set by the performance of data scientists” |
| E5 | T1 | T1 vs C2 | O9 | Full sample |  | vs_benchmark |  | Table B9, Fig. 1 | In Coding task, Treatment versus Data scientists on Coding Task Score, for Full sample | p. 3 ✓ “Treated workers perform better on all three tasks than the control group and just as well as the data scientists on the coding task.” |
| E6 | T1 | T1 vs C | O9 | Never coded |  | ai_vs_no_ai |  | Table B11, Table B16, Fig. 2 | In Coding task, Treatment versus Control on Coding Task Score, for Never coded | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| E7 | T1 | T1 vs C | O9 | Coding basics |  | ai_vs_no_ai |  | Fig. 2 | In Coding task, Treatment versus Control on Coding Task Score, for Coding basics | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| E8 | T1 | T1 vs C | O9 | Competent coder |  | ai_vs_no_ai |  | Fig. 2 | In Coding task, Treatment versus Control on Coding Task Score, for Competent coder | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| E9 | T1 | T1 vs C | O9 | Coding basics vs Never coded |  | interaction |  | Table B11, Table B16 | In Coding task, Treatment versus Control on Coding Task Score, for Coding basics vs Never coded | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E10 | T1 | T1 vs C | O9 | Competent coder vs Never coded |  | interaction |  | Table B11, Table B16 | In Coding task, Treatment versus Control on Coding Task Score, for Competent coder vs Never coded | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E11 | T1 | T1 vs C | O9 | Lacking knowledge of GPT's strengths |  | ai_vs_no_ai |  | Table B12 | In Coding task, Treatment versus Control on Coding Task Score, for Lacking knowledge of GPT's strengths | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1 if” |
| E12 | T1 | T1 vs C | O9 | Knowledge of GPT's strengths vs lacking |  | interaction |  | Table B12 | In Coding task, Treatment versus Control on Coding Task Score, for Knowledge of GPT's strengths vs lacking | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1 if” |
| E13 | T1 | T1 vs C | O9 | Not overconfident |  | ai_vs_no_ai |  | Table B13 | In Coding task, Treatment versus Control on Coding Task Score, for Not overconfident | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Overconfident” is 1 if” |
| E14 | T1 | T1 vs C | O9 | Overconfident vs not overconfident |  | interaction |  | Table B13 | In Coding task, Treatment versus Control on Coding Task Score, for Overconfident vs not overconfident | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Overconfident” is 1 if” |
| E15 | T1 | T1 vs C | O9 | No Quant Degree |  | ai_vs_no_ai |  | Table B14 | In Coding task, Treatment versus Control on Coding Task Score, for No Quant Degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Quant Degree” is 1 if” |
| E16 | T1 | T1 vs C | O9 | Quant Degree vs no Quant Degree |  | interaction |  | Table B14 | In Coding task, Treatment versus Control on Coding Task Score, for Quant Degree vs no Quant Degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Quant Degree” is 1 if” |
| E17 | T1 | T1 vs C | O12 | Full sample |  | ai_vs_no_ai |  | Table B19, Fig. B3 | In Coding task, Treatment versus Control on Data Cleaning, for Full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E18 | T1 | C vs C2 | O12 | Full sample |  | vs_benchmark |  | Fig. B3 | In Coding task, Control versus Data scientists on Data Cleaning, for Full sample | p. 38 ✓ “The benchmark set by the data scientists is also plotted.” |
| E19 | T1 | T1 vs C2 | O12 | Full sample |  | vs_benchmark |  | Fig. B3 | In Coding task, Treatment versus Data scientists on Data Cleaning, for Full sample | p. 38 ✓ “The benchmark set by the data scientists is also plotted.” |
| E20 | T1 | T1 vs C | O13 | Full sample |  | ai_vs_no_ai |  | Table B19, Fig. B3 | In Coding task, Treatment versus Control on Data Correct, for Full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E21 | T1 | C vs C2 | O13 | Full sample |  | vs_benchmark |  | Fig. B3 | In Coding task, Control versus Data scientists on Data Correct, for Full sample | p. 38 ✓ “The benchmark set by the data scientists is also plotted.” |
| E22 | T1 | T1 vs C2 | O13 | Full sample |  | vs_benchmark |  | Fig. B3 | In Coding task, Treatment versus Data scientists on Data Correct, for Full sample | p. 38 ✓ “The benchmark set by the data scientists is also plotted.” |
| E23 | T1 | T1 vs C | O14 | Full sample |  | ai_vs_no_ai |  | Table B19, Fig. B3 | In Coding task, Treatment versus Control on Merge & Filter, for Full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E24 | T1 | C vs C2 | O14 | Full sample |  | vs_benchmark |  | Fig. B3 | In Coding task, Control versus Data scientists on Merge & Filter, for Full sample | p. 38 ✓ “The benchmark set by the data scientists is also plotted.” |
| E25 | T1 | T1 vs C2 | O14 | Full sample |  | vs_benchmark |  | Fig. B3 | In Coding task, Treatment versus Data scientists on Merge & Filter, for Full sample | p. 38 ✓ “The benchmark set by the data scientists is also plotted.” |
| E26 | T2 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 1, Table B4 | In Statistics task, Treatment versus Control on Submitted statistics task, for Full sample | p. 23 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |
| E27 | T2 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table B6 | In Statistics task, Treatment versus Control on Minutes on statistics task, for Full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion.” |
| E28 | T2 | T1 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table B3, Fig. 1, Table B15, Table B17 | In Statistics task, Treatment versus Control on Statistics Task Score, for Full sample | p. 8 ✓ “This plot reports the effect of the treatment on the workers’ performance across the 3 tasks.” |
| E29 | T2 | C vs C2 | O10 | Full sample |  | vs_benchmark |  | Table B9, Fig. 1 | In Statistics task, Control versus Data scientists on Statistics Task Score, for Full sample | p. 2 ✓ “we measure the treatment and control group workers’ performance by comparing their output to a benchmark set by the performance of data scientists” |
| E30 | T2 | T1 vs C2 | O10 | Full sample |  | vs_benchmark |  | Table B9, Fig. 1 | In Statistics task, Treatment versus Data scientists on Statistics Task Score, for Full sample | p. 3 ✓ “Treated workers perform better on all three tasks than the control group” |
| E31 | T2 | T1 vs C | O10 | Never coded |  | ai_vs_no_ai |  | Table B11, Table B17, Fig. 2 | In Statistics task, Treatment versus Control on Statistics Task Score, for Never coded | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| E32 | T2 | T1 vs C | O10 | Coding basics |  | ai_vs_no_ai |  | Fig. 2 | In Statistics task, Treatment versus Control on Statistics Task Score, for Coding basics | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| E33 | T2 | T1 vs C | O10 | Competent coder |  | ai_vs_no_ai |  | Fig. 2 | In Statistics task, Treatment versus Control on Statistics Task Score, for Competent coder | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| E34 | T2 | T1 vs C | O10 | Coding basics vs Never coded |  | interaction |  | Table B11, Table B17 | In Statistics task, Treatment versus Control on Statistics Task Score, for Coding basics vs Never coded | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E35 | T2 | T1 vs C | O10 | Competent coder vs Never coded |  | interaction |  | Table B11, Table B17 | In Statistics task, Treatment versus Control on Statistics Task Score, for Competent coder vs Never coded | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E36 | T2 | T1 vs C | O10 | Lacking knowledge of GPT's strengths |  | ai_vs_no_ai |  | Table B12 | In Statistics task, Treatment versus Control on Statistics Task Score, for Lacking knowledge of GPT's strengths | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1 if” |
| E37 | T2 | T1 vs C | O10 | Knowledge of GPT's strengths vs lacking |  | interaction |  | Table B12 | In Statistics task, Treatment versus Control on Statistics Task Score, for Knowledge of GPT's strengths vs lacking | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1 if” |
| E38 | T2 | T1 vs C | O10 | Not overconfident |  | ai_vs_no_ai |  | Table B13 | In Statistics task, Treatment versus Control on Statistics Task Score, for Not overconfident | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Overconfident” is 1 if” |
| E39 | T2 | T1 vs C | O10 | Overconfident vs not overconfident |  | interaction |  | Table B13 | In Statistics task, Treatment versus Control on Statistics Task Score, for Overconfident vs not overconfident | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Overconfident” is 1 if” |
| E40 | T2 | T1 vs C | O10 | No Quant Degree |  | ai_vs_no_ai |  | Table B14 | In Statistics task, Treatment versus Control on Statistics Task Score, for No Quant Degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Quant Degree” is 1 if” |
| E41 | T2 | T1 vs C | O10 | Quant Degree vs no Quant Degree |  | interaction |  | Table B14 | In Statistics task, Treatment versus Control on Statistics Task Score, for Quant Degree vs no Quant Degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Quant Degree” is 1 if” |
| E42 | T2 | T1 vs C | O15 | Full sample |  | ai_vs_no_ai |  | Table B20, Fig. B4 | In Statistics task, Treatment versus Control on Identifying Errors, for Full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E43 | T2 | C vs C2 | O15 | Full sample |  | vs_benchmark |  | Fig. B4 | In Statistics task, Control versus Data scientists on Identifying Errors, for Full sample | p. 40 ✓ “The benchmark set by the data scientists is also plotted.” |
| E44 | T2 | T1 vs C2 | O15 | Full sample |  | vs_benchmark |  | Fig. B4 | In Statistics task, Treatment versus Data scientists on Identifying Errors, for Full sample | p. 40 ✓ “The benchmark set by the data scientists is also plotted.” |
| E45 | T2 | T1 vs C | O16 | Full sample |  | ai_vs_no_ai |  | Table B20, Fig. B4 | In Statistics task, Treatment versus Control on Visual ML Questions, for Full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E46 | T2 | C vs C2 | O16 | Full sample |  | vs_benchmark |  | Fig. B4 | In Statistics task, Control versus Data scientists on Visual ML Questions, for Full sample | p. 40 ✓ “The benchmark set by the data scientists is also plotted.” |
| E47 | T2 | T1 vs C2 | O16 | Full sample |  | vs_benchmark |  | Fig. B4 | In Statistics task, Treatment versus Data scientists on Visual ML Questions, for Full sample | p. 40 ✓ “The benchmark set by the data scientists is also plotted.” |
| E48 | T2 | T1 vs C | O17 | Full sample |  | ai_vs_no_ai |  | Table B20, Fig. B4 | In Statistics task, Treatment versus Control on Probability Questions, for Full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E49 | T2 | C vs C2 | O17 | Full sample |  | vs_benchmark |  | Fig. B4 | In Statistics task, Control versus Data scientists on Probability Questions, for Full sample | p. 40 ✓ “The benchmark set by the data scientists is also plotted.” |
| E50 | T2 | T1 vs C2 | O17 | Full sample |  | vs_benchmark |  | Fig. B4 | In Statistics task, Treatment versus Data scientists on Probability Questions, for Full sample | p. 40 ✓ “The benchmark set by the data scientists is also plotted.” |
| E51 | T3 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 1, Table B4 | In Prediction task, Treatment versus Control on Submitted prediction task, for Full sample | p. 23 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |
| E52 | T3 | T1 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Table B6 | In Prediction task, Treatment versus Control on Minutes on prediction task, for Full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion.” |
| E53 | T3 | T1 vs C | O11 | Full sample |  | ai_vs_no_ai |  | Table B3, Fig. 1, Table B15, Table B18, Table B21 | In Prediction task, Treatment versus Control on Prediction Task Score, for Full sample | p. 8 ✓ “This plot reports the effect of the treatment on the workers’ performance across the 3 tasks.” |
| E54 | T3 | C vs C2 | O11 | Full sample |  | vs_benchmark |  | Table B9, Fig. 1, Fig. B5 | In Prediction task, Control versus Data scientists on Prediction Task Score, for Full sample | p. 2 ✓ “we measure the treatment and control group workers’ performance by comparing their output to a benchmark set by the performance of data scientists” |
| E55 | T3 | T1 vs C2 | O11 | Full sample |  | vs_benchmark |  | Table B9, Fig. 1, Fig. B5 | In Prediction task, Treatment versus Data scientists on Prediction Task Score, for Full sample | p. 3 ✓ “Treated workers perform better on all three tasks than the control group” |
| E56 | T3 | T1 vs C | O11 | Never coded |  | ai_vs_no_ai |  | Table B11, Table B18, Fig. 2 | In Prediction task, Treatment versus Control on Prediction Task Score, for Never coded | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| E57 | T3 | T1 vs C | O11 | Coding basics |  | ai_vs_no_ai |  | Fig. 2 | In Prediction task, Treatment versus Control on Prediction Task Score, for Coding basics | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| E58 | T3 | T1 vs C | O11 | Competent coder |  | ai_vs_no_ai |  | Fig. 2 | In Prediction task, Treatment versus Control on Prediction Task Score, for Competent coder | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| E59 | T3 | T1 vs C | O11 | Coding basics vs Never coded |  | interaction |  | Table B11, Table B18 | In Prediction task, Treatment versus Control on Prediction Task Score, for Coding basics vs Never coded | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E60 | T3 | T1 vs C | O11 | Competent coder vs Never coded |  | interaction |  | Table B11, Table B18 | In Prediction task, Treatment versus Control on Prediction Task Score, for Competent coder vs Never coded | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E61 | T3 | T1 vs C | O11 | Lacking knowledge of GPT's strengths |  | ai_vs_no_ai |  | Table B12 | In Prediction task, Treatment versus Control on Prediction Task Score, for Lacking knowledge of GPT's strengths | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1 if” |
| E62 | T3 | T1 vs C | O11 | Knowledge of GPT's strengths vs lacking |  | interaction |  | Table B12 | In Prediction task, Treatment versus Control on Prediction Task Score, for Knowledge of GPT's strengths vs lacking | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1 if” |
| E63 | T3 | T1 vs C | O11 | Not overconfident |  | ai_vs_no_ai |  | Table B13 | In Prediction task, Treatment versus Control on Prediction Task Score, for Not overconfident | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Overconfident” is 1 if” |
| E64 | T3 | T1 vs C | O11 | Overconfident vs not overconfident |  | interaction |  | Table B13 | In Prediction task, Treatment versus Control on Prediction Task Score, for Overconfident vs not overconfident | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Overconfident” is 1 if” |
| E65 | T3 | T1 vs C | O11 | No Quant Degree |  | ai_vs_no_ai |  | Table B14 | In Prediction task, Treatment versus Control on Prediction Task Score, for No Quant Degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Quant Degree” is 1 if” |
| E66 | T3 | T1 vs C | O11 | Quant Degree vs no Quant Degree |  | interaction |  | Table B14 | In Prediction task, Treatment versus Control on Prediction Task Score, for Quant Degree vs no Quant Degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Quant Degree” is 1 if” |
| E67 | T3 | T1 vs C | O18 | Full sample |  | ai_vs_no_ai |  | Table B21, Fig. B5 | In Prediction task, Treatment versus Control on Process Score, for Full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants performance on the prediction task.” |
| E68 | T3 | C vs C2 | O18 | Full sample |  | vs_benchmark |  | Fig. B5 | In Prediction task, Control versus Data scientists on Process Score, for Full sample | p. 41 ✓ “The benchmark set by the data scientists is also plotted.” |
| E69 | T3 | T1 vs C2 | O18 | Full sample |  | vs_benchmark |  | Fig. B5 | In Prediction task, Treatment versus Data scientists on Process Score, for Full sample | p. 41 ✓ “The benchmark set by the data scientists is also plotted.” |
| E70 | T4 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 1, Table B5 | In First assigned task, Treatment versus Control on Submitted first assigned task, for Full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |
| E71 | T5 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 1, Table B5 | In Second assigned task, Treatment versus Control on Submitted second assigned task, for Full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |

## b. The exhibits as printed

### Table 1 (p. 6) — Building the experimental sample

Cells found on the page: 27/27 (table_cells).

**Panel Flow from initial allocation into analysis sample**

**Flow from initial allocation into analysis sample**
|  | Total (N) | Treatment (N) | Control (N) | P-value |
|---|---|---|---|---|
| Total workers allocated | 983 | 493 | 493 |  |
| ,→ began survey | 573 | 298 | 275 | 0.33 |
| ,→ completed first task | 511 | 270 | 241 | 0.19 |
| ,→ completed second task | 487 | 260 | 227 | 0.13 |

**Panel Effect of treatment on submitting each task**

**Effect of treatment on submitting each task**
|  | Total (N) | Treatment (N) | Control (N) | P-value |
|---|---|---|---|---|
| ,→ completed coding task | 300 | 167 | 133 | 0.01 |
| ,→ completed statistics task | 329 | 175 | 154 | 0.10 |
| ,→ completed predictions task | 298 | 162 | 136 | 0.04 |

*Notes:* Notes: This table reports the means and standard errors of various pretreatment covariates for the treatment and control groups. The first panel describes the flow of the sample from the allocation to the sample we use for our main experimental analysis. The complete allocated sample is described in the first line, with each following line defined cumulatively. Each worker was assigned two tasks, and the following lines compare the number of workers who submitted any work for each of the tasks. Those who completed both tasks made up the main experimental sample. The second panel provides the sample size for each treatment group and each task and shows treatment effects on whether or not workers completed each task.

### Table B1 (p. 21) — Comparison of worker covariates by treatment assignment

Cells found on the page: 60/60 (table_cells).

**Panel Flow from initial allocation into analysis sample**

**Flow from initial allocation into analysis sample**
|  | Total (N) | Treatment (N) | Control (N) | P-value |
|---|---|---|---|---|
| Total workers allocated | 983 | 493 | 493 |  |
| ,→ began survey | 573 | 298 | 275 | 0.33 |
| ,→ completed first task | 511 | 270 | 241 | 0.19 |
| ,→ completed second task | 487 | 260 | 227 | 0.13 |

**Panel Pre-allocation attributes of final sample: N = 487**

**Pre-allocation attributes of final sample: N = 487**
|  | Treatment mean: ¯XTRT | Control mean: ¯XCTL | P-value |
|---|---|---|---|
| Female | 0.369 | 0.37 | 0.985 |
| Bachelors Degree | 0.238 | 0.291 | 0.192 |
| Masters Degree | 0.677 | 0.604 | 0.092 |
| Doctorate | 0.085 | 0.106 | 0.428 |
| Consultant | 0.515 | 0.493 | 0.361 |
| Low Tenure | 0.535 | 0.542 | 0.893 |
| Native English | 0.471 | 0.423 | 0.343 |
| Office in Africa | 0.019 | 0.018 | 0.896 |
| Office in Asia Pacific | 0.135 | 0.115 | 0.505 |
| Office in Central or South America | 0.019 | 0.004 | 0.14 |
| Office in Europe or Middle East | 0.492 | 0.52 | 0.546 |
| Office in North America | 0.335 | 0.344 | 0.835 |
| Code at Work | 0.277 | 0.285 | 0.875 |
| Some Python Familiarity | 0.335 | 0.331 | 0.922 |
| Familiar with ChatGPT for Coding | 0.413 | 0.381 | 0.518 |
| Use ChatGPT Daily for Work | 0.394 | 0.438 | 0.371 |

*Notes:* Notes: This table reports the means and standard errors of various pretreatment covariates for the treatment and control groups. The first panel describes the flow of the sample from the allocation to the sample we use for our main experimental analysis. The complete allocated sample is described in the first line, with each following line defined cumulatively. Each worker is assigned two tasks, and the following lines compare the number of workers who submit any work for each of the tasks. Those who complete both tasks make up the main experimental sample. The second panel looks at the pre-allocation characteristics of the job seekers in the sample we use for our analysis, N = 487. We report the fraction of workers on their self-reported i) gender, ii) highest degree achieved, and iii) office location. The reported p values are for two-sided t-tests of the null hypothesis of no difference in means across groups.

### Table B2 (p. 22) — Comparing those who submit something for both tasks (primary analysis sample) to attritors

Cells found on the page: 60/60 (table_cells).

|  | Sample Mean | Attritor Mean | P-value |
|---|---|---|---|
| Control | 0.38 | 0.48 | 0.18 |
| Treatment Female | 0.37 | 0.43 | 0.42 |
| Control | 0.52 | 0.43 | 0.19 |
| Treatment Ofice in Europe or Middle East | 0.50 | 0.57 | 0.38 |
| Control | 0.50 | 0.49 | 0.86 |
| Treatment Native English speaker | 0.41 | 0.48 | 0.41 |
| Control | 0.51 | 0.40 | 0.11 |
| Treatment New hire ( <1 year) | 0.54 | 0.55 | 0.98 |
| Control | 0.31 | 0.22 | 0.11 |
| Treatment Proficient coder or better | 0.32 | 0.20 | 0.09 |
| Control | 0.30 | 0.37 | 0.35 |
| Treatment Never coded | 0.31 | 0.32 | 0.93 |
| Control | 0.93 | 0.95 | 0.75 |
| Treatment At most 1 coding language | 0.96 | 1.00 | 0.00 |
| Control | 0.11 | 0.00 | 0.00 |
| Treatment PhD | 0.09 | 0.05 | 0.26 |
| Control | 0.38 | 0.48 | 0.16 |
| Treatment Uses ChatGPT daily for work | 0.45 | 0.50 | 0.52 |
| Control | 0.68 | 0.58 | 0.15 |
| Treatment Familiar with prompt engineering | 0.67 | 0.68 | 0.91 |
| Control | 0.59 | 0.68 | 0.28 |
| Treatment Never code for work | 0.61 | 0.69 | 0.42 |

*Notes:* Notes: This table reports the mean of various pre-experiment covariates amongst the primary analysis sample with those who attrit. The primary analysis sample is made up of workers who submitted anything to be graded for both of their two tasks. The sample here is made up of all workers who started the pre-experiment survey, N = 573. We run a Welch Two Sample t-test on each covariate for attritors and non-attritors, within each treatment group.

### Table B3 (p. 23) — Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 16/16 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.490∗∗∗ | 0.201∗∗∗ | 0.172∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.036) | (0.026) | (0.042) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.360 | 0.151 | 0.056 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error from the correct answer. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B4 (p. 23) — Effects of AI to whether or not they submit any answer on each task

Cells found on the page: 16/16 (table_cells).

|  | Stats Submitted (1) | Prediction Submitted (2) | Coding Submitted (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.062∗ | 0.018 | 0.069∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.033) | (0.035) | (0.040) |
| Mean Y in Control Group | 0.85 | 0.87 | 0.78 |
| Observations | 369 | 364 | 369 |
| R2 | 0.024 | 0.006 | 0.015 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants submitting any answer to each question. Text of problems can be found in Appendix Section A.

### Table B5 (p. 24) — Effects of AI to whether or not they get submit any answer on each task

Cells found on the page: 11/11 (table_cells).

|  | Task 1 Submitted (1) | Task 2 Submitted (2) |
|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.026 | 0.043 |
| GenAI Treatment Assigned (Trt) (SE) | (0.026) | (0.030) |
| Mean Y in Control Group | 0.88 | 0.83 |
| Observations | 573 | 573 |
| R2 | 0.014 | 0.016 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants submitting any answer to each question. Text of problems can be found in Appendix Section A.

### Table B6 (p. 24) — Effects of AI on number of minutes to complete each task

Cells found on the page: 16/16 (table_cells).

|  | Mins on Stats (1) | Mins on Prediction (2) | Mins on Coding (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 2.312 | −14.450∗∗∗ | −8.884∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (2.407) | (2.946) | (2.521) |
| Mean Y in Control Group | 63.34 | 68.48 | 78.48 |
| Observations | 327 | 318 | 303 |
| R2 | 0.021 | 0.094 | 0.058 |

*Notes:* Notes: This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion. The outcome in Column (1) is the number of minutes they spent on the Statistics task. The outcome in Column (2) is the number of minutes spent on the Problem Solving and Prediction task. And the outcome in Column (3) is the number of minutes spent on the Coding task. Consultants were randomly assigned two of the three tasks, and given 90 minutes maximum to complete each.

### Table B7 (p. 25) — Effects of AI treatment to post experiment data science knowledge without use of AI

Cells found on the page: 26/26 (table_cells).

|  | Data science or coding question (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.001 | 0.025 | 0.049∗ | −0.004 | −0.075∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.039) | (0.027) | (0.027) | (0.052) | (0.040) |
| Mean Y in Control Group | 0.35 | 0.91 | 0.73 | 0.80 | 0.78 |
| Observations | 573 | 399 | 418 | 253 | 408 |
| R2 | 0.016 | 0.017 | 0.014 | 0.018 | 0.050 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment. Text of questions can be found in the Online Appendix.

### Table B8 (p. 26) — Effects of AI treatment to post experiment questions about GPT-4’s capabilities

Cells found on the page: 36/36 (table_cells).

|  | “Can GPT-4 answer [this question] correctly?” (1) | (2) | (3) | (4) | (5) | (6) | (7) |
|---|---|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 1.424 | 6.070∗∗ | 5.574∗∗ | 6.293∗∗∗ | 0.287 | 9.653∗∗∗ | 5.370∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (2.001) | (2.352) | (2.427) | (2.286) | (2.348) | (2.480) | (2.576) |
| Mean Y in Control Group | 75.82 | 73.66 | 74.75 | 69.08 | 77.93 | 67.14 | 64.93 |
| Observations | 454 | 475 | 473 | 464 | 465 | 431 | 451 |
| R2 | 0.043 | 0.023 | 0.028 | 0.026 | 0.005 | 0.086 | 0.013 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment. For each question, the consultant gave a percentage confidence in GPT-4’s ability to answer the question correctly. The question in Columns 1 and 4, and 5 GPT-4 usually get correct. Questions 2,3,6 and7, GPT-4 almost never get correct. Text of questions can be found in the Online Appendix.

### Table B9 (p. 27) — Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’

Cells found on the page: 22/22 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| Control Assigned | -0.629*** | -0.323*** | 0.432*** |
| Control Assigned (SE) | (0.0809) | (0.0437) | (0.0345) |
| GenAI Treatment Assigned (Trt) | -0.140* | -0.123*** | 0.260*** |
| GenAI Treatment Assigned (Trt) (SE) | (0.0833) | (0.0439) | (0.0238) |
| Mean Y for Data Scientists | 0 | 0 | 0 |
| Observations | 331 | 357 | 342 |
| R2 | 0.363 | 0.185 | 0.152 |

*Notes:* Notes: This table illustrates the performance of workers in the control and treatment arms compared to data scientists’. The first outcome is the percentage of correct steps they took on the coding problem, weighted by difficulty. The second outcome is the points the worker got on the statistics question, divided by the maximum points. The third outcome is their mean absolute error of the distance from their answer to the data scientist’s answer. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are Huber White robust SEs.

### Table B10 (p. 28) — Effects of AI treatment to post experiment data science knowledge without use of AI

Cells found on the page: 51/51 (table_cells).

|  | Data science or coding question (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | −0.040 | 0.035 | −0.011 | 0.085 | 0.059 |
| GenAI Treatment Assigned (Trt) (SE) | (0.071) | (0.047) | (0.043) | (0.075) | (0.072) |
| Assigned Coding Task | −0.042 |  |  |  |  |
| Assigned Coding Task (SE) | (0.064) |  |  |  |  |
| Assigned Coding Task x Trt | 0.040 |  |  |  |  |
| Assigned Coding Task x Trt (SE) | (0.088) |  |  |  |  |
| Assigned Stats Task |  | 0.009 |  |  |  |
| Assigned Stats Task (SE) |  | (0.045) |  |  |  |
| Assigned Stats Task x Trt |  | −0.012 |  |  |  |
| Assigned Stats Task x Trt (SE) |  | (0.057) |  |  |  |
| Assigned Prediction Task |  |  | −0.012 | 0.037 | 0.142∗∗ |
| Assigned Prediction Task (SE) |  |  | (0.039) | (0.074) | (0.062) |
| Assigned Prediction Task x Trt |  |  | 0.090∗ | −0.152 | −0.207∗∗ |
| Assigned Prediction Task x Trt (SE) |  |  | (0.055) | (0.101) | (0.086) |
| Constant | 0.434∗∗∗ | 0.905∗∗∗ | 0.736∗∗∗ | 0.780∗∗∗ | 0.684∗∗∗ |
| Constant (SE) | (0.052) | (0.037) | (0.030) | (0.059) | (0.054) |
| Observations | 505 | 399 | 418 | 253 | 408 |
| R2 | 0.001 | 0.003 | 0.018 | 0.011 | 0.025 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to answer data science and coding questions, after the conclusion of the experiment. The first problem is about coding, the second is about statistics, and the final three are about machine learning and prediction. For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic. Text of questions can be found in the Online Appendix. Standard errors are huber white robust.

### Table B11 (p. 29) — Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 40/40 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.547∗∗∗ | 0.311∗∗∗ | 0.091 |
| GenAI Treatment Assigned (Trt) (SE) | (0.052) | (0.048) | (0.087) |
| Coding basics | 0.071∗ | 0.095∗∗ | 0.002 |
| Coding basics (SE) | (0.043) | (0.042) | (0.082) |
| Competent coder | 0.151∗∗∗ | 0.238∗∗∗ | −0.037 |
| Competent coder (SE) | (0.049) | (0.041) | (0.092) |
| Coding basics x Trt | −0.131 | −0.143∗∗ | 0.052 |
| Coding basics x Trt (SE) | (0.080) | (0.063) | (0.109) |
| Competent coder x Trt | −0.038 | −0.154∗∗ | 0.175 |
| Competent coder x Trt (SE) | (0.085) | (0.062) | (0.112) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.387 | 0.243 | 0.070 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. The omitted variable is “No prior coding experience.” Workers who report having basic coding ability are classified as “Coding basics” and those who report knowing how to code are classifed as “competent coders.” Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is 1- their mean absolute error. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B12 (p. 30) — Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 28/28 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.503∗∗∗ | 0.183∗∗∗ | 0.128∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.030) | (0.047) |
| Knowledge of GPT’s strengths | 0.017 | 0.003 | −0.128 |
| Knowledge of GPT’s strengths (SE) | (0.052) | (0.051) | (0.085) |
| Knowledge of GPT’s strengths x Trt | −0.062 | 0.080 | 0.195∗∗ |
| Knowledge of GPT’s strengths x Trt (SE) | (0.088) | (0.063) | (0.098) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.361 | 0.160 | 0.069 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1 if the consultant got 4 out of 7, or more of questions correct on the pre-experiment survey asking about their guesses of whether or not GPT-4 can correctly answer a question. The omitted variable is consultants who got fewer tha 4 out of 7 correct. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B13 (p. 31) — Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 28/28 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.512∗∗∗ | 0.250∗∗∗ | 0.214∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.048) | (0.038) | (0.061) |
| Overconfident | 0.026 | 0.041 | 0.088 |
| Overconfident (SE) | (0.042) | (0.037) | (0.068) |
| Overconfident x Trt | −0.046 | −0.094∗ | −0.087 |
| Overconfident x Trt (SE) | (0.072) | (0.052) | (0.083) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.361 | 0.159 | 0.063 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Overconfident” is 1 if the consultant believed that GPT-4 could correctly answer at least three of the five questions which GPT-4 could not do. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B14 (p. 32) — Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 28/28 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.468∗∗∗ | 0.184∗∗∗ | 0.193∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.030) | (0.049) |
| Quant Degree | 0.015 | 0.019 | 0.061 |
| Quant Degree (SE) | (0.052) | (0.042) | (0.075) |
| Quant Degree x Trt | 0.090 | 0.089 | −0.070 |
| Quant Degree x Trt (SE) | (0.081) | (0.057) | (0.093) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.367 | 0.167 | 0.059 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Quant Degree” is 1 if the worker reports having any formal degree in Statistics, Economics, Mathematics or Data Science. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B15 (p. 33) — Lee Bounds on Treatment Effects for Main Results

Cells found on the page: 18/18 (table_cells).

|  | Treatment effect | Lee Lower Bound | Lee Upper Bound |
|---|---|---|---|
| Statistics Task Score | 0.200*** | 0.194** | 0.201*** |
| Statistics Task Score (SE) | (0.026) | (0.043) | (0.043) |
| Prediction Task Score | 0.182*** | 0.157*** | 0.201*** |
| Prediction Task Score (SE) | (0.041) | (0.046) | (0.070) |
| Coding Task Score | 0.491*** | 0.471*** | 0.556*** |
| Coding Task Score (SE) | (0.038) | (0.052) | (0.054) |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions. The first outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The second outcome is the percentage of correct steps they take in answering the coding question. The third outcome is the score they got on the prediction problem, which is their mean absolute error multiplied by -1 for ease of interpretation. Exact definition of grading can be found in Appendix Section A. All regressions include no controls.

### Table B16 (p. 34) — Effects of AI to workers performance on coding task, relative to data scientists

Cells found on the page: 60/60 (table_cells).

|  | Coding Score (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.490∗∗∗ | 0.491∗∗∗ | 0.487∗∗∗ | 0.559∗∗∗ | 0.564∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.038) | (0.038) | (0.038) | (0.069) | (0.069) |
| Coding basics |  | 0.102 |  | 0.074 |  |
| Coding basics (SE) |  | (0.071) |  | (0.072) |  |
| Competent coder |  | 0.179∗∗ |  | 0.129 |  |
| Competent coder (SE) |  | (0.072) |  | (0.080) |  |
| Europe |  | 0.053 | 0.072∗ | 0.075∗ | 0.088∗∗ |
| Europe (SE) |  | (0.041) | (0.041) | (0.041) | (0.042) |
| Female |  | 0.027 | 0.041 | 0.052 | 0.042 |
| Female (SE) |  | (0.040) | (0.041) | (0.040) | (0.041) |
| Low tenure |  | −0.042 | −0.063 | −0.056 | −0.080∗ |
| Low tenure (SE) |  | (0.039) | (0.040) | (0.038) | (0.041) |
| Native English speaker |  | 0.051 | 0.023 | 0.055 | 0.025 |
| Native English speaker (SE) |  | (0.041) | (0.042) | (0.041) | (0.042) |
| Masters degree |  |  | −0.072 |  | −0.074 |
| Masters degree (SE) |  |  | (0.046) |  | (0.046) |
| PhD |  |  | −0.125∗ |  | −0.117 |
| PhD (SE) |  |  | (0.072) |  | (0.072) |
| Degree in quantitative field |  |  | 0.048 |  | 0.040 |
| Degree in quantitative field (SE) |  |  | (0.045) |  | (0.045) |
| STEM |  |  | 0.063 |  | 0.045 |
| STEM (SE) |  |  | (0.040) |  | (0.043) |
| Minimal experience with prediction |  |  | −0.102∗∗ |  | −0.106∗∗ |
| Minimal experience with prediction (SE) |  |  | (0.051) |  | (0.051) |
| Some experience with prediction |  |  | 0.046 |  | 0.0002 |
| Some experience with prediction (SE) |  |  | (0.050) |  | (0.056) |
| Data visualization experience |  |  | 0.034 |  | 0.023 |
| Data visualization experience (SE) |  |  | (0.049) |  | (0.049) |
| Coding basics x Trt |  |  |  | −0.162∗ | −0.160∗ |
| Coding basics x Trt (SE) |  |  |  | (0.094) | (0.095) |
| Competent coder x Trt |  |  |  | −0.042 | −0.056 |
| Competent coder x Trt (SE) |  |  |  | (0.094) | (0.094) |
| Constant | −0.629∗∗∗ | −0.668∗∗∗ | −0.653∗∗∗ | −0.781∗∗∗ | −0.690∗∗∗ |
| Constant (SE) | (0.028) | (0.050) | (0.082) | (0.071) | (0.093) |
| Observations | 300 | 300 | 300 | 300 | 300 |
| R2 | 0.360 | 0.369 | 0.409 | 0.403 | 0.425 |

*Notes:* Notes: This table analyzes the effect of the treatment on the worker’s score on the coding task relative to the data scientists benchmark, where 0 is a perfect score. The first specification is the effect of treatment on their score. The second specification adds controls for gender, office location, native english status, and prior coding ability. The third specification is the same as column (2) but with additional controls for different measures of the workers prior technical experience. The fourth specification is the same as column (2), where the treatment is interacted with the workers prior coding experience. The fifth specification is the same as column (3), where the treatment is interacted with the workers prior coding experience.

### Table B17 (p. 35) — Effects of AI to workers performance on statistics task, relative to data scientists

Cells found on the page: 60/60 (table_cells).

|  | Statistics Score (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.201∗∗∗ | 0.201∗∗∗ | 0.206∗∗∗ | 0.308∗∗∗ | 0.309∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.026) | (0.026) | (0.026) | (0.045) | (0.045) |
| Coding basics |  | 0.094∗∗ |  | 0.088∗ |  |
| Coding basics (SE) |  | (0.047) |  | (0.048) |  |
| Competent coder |  | 0.234∗∗∗ |  | 0.210∗∗∗ |  |
| Competent coder (SE) |  | (0.045) |  | (0.050) |  |
| Europe |  | 0.028 | 0.027 | 0.035 | 0.030 |
| Europe (SE) |  | (0.029) | (0.029) | (0.028) | (0.029) |
| Female |  | −0.033 | −0.010 | −0.014 | −0.011 |
| Female (SE) |  | (0.027) | (0.028) | (0.026) | (0.027) |
| Low tenure |  | 0.036 | 0.051∗ | 0.032 | 0.042 |
| Low tenure (SE) |  | (0.027) | (0.028) | (0.026) | (0.028) |
| Native English speaker |  | 0.038 | 0.033 | 0.038 | 0.027 |
| Native English speaker (SE) |  | (0.029) | (0.030) | (0.028) | (0.030) |
| Masters degree |  |  | −0.027 |  | −0.033 |
| Masters degree (SE) |  |  | (0.032) |  | (0.032) |
| PhD |  |  | 0.004 |  | −0.015 |
| PhD (SE) |  |  | (0.052) |  | (0.051) |
| Degree in quantitative field |  |  | 0.041 |  | 0.032 |
| Degree in quantitative field (SE) |  |  | (0.032) |  | (0.031) |
| STEM |  |  | 0.0003 |  | −0.024 |
| STEM (SE) |  |  | (0.028) |  | (0.029) |
| Minimal experience with prediction |  |  | 0.048 |  | 0.036 |
| Minimal experience with prediction (SE) |  |  | (0.036) |  | (0.035) |
| Some experience with prediction |  |  | 0.121∗∗∗ |  | 0.066∗ |
| Some experience with prediction (SE) |  |  | (0.034) |  | (0.037) |
| Data visualization experience |  |  | 0.044 |  | 0.020 |
| Data visualization experience (SE) |  |  | (0.035) |  | (0.035) |
| Coding basics x Trt |  |  |  | −0.137∗∗ | −0.130∗∗ |
| Coding basics x Trt (SE) |  |  |  | (0.063) | (0.063) |
| Competent coder x Trt |  |  |  | −0.147∗∗ | −0.153∗∗ |
| Competent coder x Trt (SE) |  |  |  | (0.061) | (0.062) |
| Constant | −0.323∗∗∗ | −0.362∗∗∗ | −0.461∗∗∗ | −0.491∗∗∗ | −0.499∗∗∗ |
| Constant (SE) | (0.019) | (0.036) | (0.061) | (0.046) | (0.065) |
| Observations | 330 | 330 | 330 | 330 | 330 |
| R2 | 0.151 | 0.165 | 0.224 | 0.254 | 0.273 |

*Notes:* Notes: This table analyzes the effect of the treatment on the worker’s score on the statistcis task relative to the data scientists benchmark, where 0 is a perfect score. The first specification is the effect of treatment on their score. The second specification adds controls for gender, office location, native english status, and prior coding ability. The third specification is the same as column (2) but with additional controls for different measures of the workers prior technical experience. The fourth specification is the same as column (2), where the treatment is interacted with the workers prior coding experience. The fifth specification is the same as column (3), where the treatment is interacted with the workers prior coding experience.

### Table B18 (p. 36) — Effects of AI to workers performance on a prediction task, relative to data scientists

Cells found on the page: 60/60 (table_cells).

|  | Mean Absolute Error (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.172∗∗∗ | 0.182∗∗∗ | 0.168∗∗∗ | 0.103 | 0.086 |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.041) | (0.042) | (0.078) | (0.078) |
| Coding basics |  | 0.014 |  | 0.043 |  |
| Coding basics (SE) |  | (0.073) |  | (0.076) |  |
| Competent coder |  | −0.026 |  | 0.023 |  |
| Competent coder (SE) |  | (0.080) |  | (0.096) |  |
| Europe |  | 0.020 | 0.016 | 0.025 | 0.019 |
| Europe (SE) |  | (0.046) | (0.046) | (0.046) | (0.047) |
| Female |  | 0.023 | 0.011 | 0.028 | 0.008 |
| Female (SE) |  | (0.043) | (0.044) | (0.043) | (0.044) |
| Low tenure |  | −0.008 | −0.026 | −0.011 | −0.028 |
| Low tenure (SE) |  | (0.042) | (0.044) | (0.042) | (0.044) |
| Native English speaker |  | 0.084∗ | 0.101∗∗ | 0.088∗ | 0.104∗∗ |
| Native English speaker (SE) |  | (0.047) | (0.049) | (0.047) | (0.049) |
| Masters degree |  |  | 0.088∗ |  | 0.101∗∗ |
| Masters degree (SE) |  |  | (0.050) |  | (0.050) |
| PhD |  |  | −0.084 |  | −0.076 |
| PhD (SE) |  |  | (0.089) |  | (0.089) |
| Degree in quantitative field |  |  | 0.002 |  | 0.012 |
| Degree in quantitative field (SE) |  |  | (0.048) |  | (0.049) |
| STEM |  |  | −0.016 |  | −0.046 |
| STEM (SE) |  |  | (0.045) |  | (0.048) |
| Minimal experience with prediction |  |  | −0.099∗ |  | −0.094∗ |
| Minimal experience with prediction (SE) |  |  | (0.054) |  | (0.054) |
| Some experience with prediction |  |  | −0.037 |  | −0.079 |
| Some experience with prediction (SE) |  |  | (0.057) |  | (0.065) |
| Data visualization experience |  |  | 0.050 |  | 0.030 |
| Data visualization experience (SE) |  |  | (0.052) |  | (0.053) |
| Coding basics x Trt |  |  |  | 0.051 | 0.058 |
| Coding basics x Trt (SE) |  |  |  | (0.101) | (0.101) |
| Competent coder x Trt |  |  |  | 0.173 | 0.176∗ |
| Competent coder x Trt (SE) |  |  |  | (0.107) | (0.107) |
| Constant | −0.432∗∗∗ | −0.491∗∗∗ | −0.516∗∗∗ | −0.494∗∗∗ | −0.515∗∗∗ |
| Constant (SE) | (0.030) | (0.055) | (0.087) | (0.077) | (0.098) |
| Observations | 298 | 298 | 298 | 298 | 298 |
| R2 | 0.056 | 0.068 | 0.101 | 0.083 | 0.120 |

*Notes:* Notes: This table analyzes the effect of the treatment on the worker’s score on the prediction problem, -1 times their mean absolute error from the correct answer, where 0 is a perfect score. The first specification is the effect of treatment on their score. The second specification adds controls for gender, office location, native english status, and prior coding ability. The third specification is the same as column (2) but with additional controls for different measures of the workers prior technical experience. The fourth specification is the same as column (2), where the treatment is interacted with the workers prior coding experience. The fifth specification is the same as column (3), where the treatment is interacted with the workers prior coding experience.

### Table B19 (p. 37) — Effect of AI treatment on workers’ coding performance, relative to data scientists

Cells found on the page: 16/16 (table_cells).

|  | Data Cleaning (1) | Data Correct (2) | Merge & Filter (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.204∗∗∗ | 0.440∗∗∗ | 0.738∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.032) | (0.059) | (0.061) |
| Mean Y in Control Group | -0.26 | -0.64 | -0.82 |
| Observations | 300 | 300 | 300 |
| R2 | 0.129 | 0.172 | 0.343 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants performance on the coding task. The y-axis is the worker’s binary grade on each set of actions in python, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is whether or not the worker correctly cleaned the data. The second outcome is whether or not they correctly handle nulls and duplicates. The third outcome is whether or not they correctly merge and then filter a dataset. The sample includes all experimental participants who submitted something for grading on the prediction task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### Table B20 (p. 39) — Effect of AI treatment on workers’ statistics performance, relative to data scientists

Cells found on the page: 16/16 (table_cells).

|  | Identifying Errors (1) | Visual ML Questions (2) | Probability Questions (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.389∗∗∗ | 0.187∗∗∗ | 0.068∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.080) | (0.029) | (0.032) |
| Mean Y in Control Group | -0.42 | -0.38 | -0.22 |
| Observations | 333 | 329 | 329 |
| R2 | 0.108 | 0.127 | 0.035 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants grades on each step of the statistics task. Each outcome is the worker’s grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is the workers’ score on a problem where they must identify errors in statistical reasoning. The second outcome is their score on questions where they look at data plotted and decide what types of classifier to use on it. The third outcome is their score on probability questions. The sample includes all experimental participants who submitted something for grading on the statistics task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### Table B21 (p. 39) — Effect of AI treatment on workers’ prediction scores, relative to data scientists

Cells found on the page: 11/11 (table_cells).

|  | Mean Absolute Error (1) | Process Score (2) |
|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.182∗∗∗ | 0.127∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.045) |
| Mean Y in Control Group | -0.43 | -0.38 |
| Observations | 298 | 281 |
| R2 | 0.068 | 0.036 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants performance on the prediction task. Each outcome is the worker’s grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. The second outcome is the percentage of “correct” steps they took. The sample includes all experimental participants who submitted something for grading on the prediction task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### Fig. 1 (p. 8) — Fig. 1 Effect of AI treatment on workers’ ability to solve data science problems

This plot reports the effect of the treatment on the workers’ performance across the 3 tasks. The x-axis is the mean score for each treatment group on each set of problems, where 0 is the average for data scientists.

| label | value |
|---|---|
| x-axis tick | -1.00 |
| x-axis tick | -0.75 |
| x-axis tick | -0.50 |
| x-axis tick | -0.25 |
| x-axis tick | 0.00 |

Numbers found on the page: 5/5.

### Fig. 2 (p. 9) — Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience

This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding. The x-axis is the mean score for each treatment group on each set of problems, where 0 is the benchmark set by the data scientists and -1 means that the worker received no points on the task.

| label | value |
|---|---|
| x-axis tick | -1.0 |
| x-axis tick | -0.8 |
| x-axis tick | -0.6 |
| x-axis tick | -0.4 |
| x-axis tick | -0.2 |
| x-axis tick | 0.0 |
| x-axis tick | 0.2 |

Numbers found on the page: 7/7.

### Fig. 3 (p. 10) — Fig. 3 Effects of AI treatment on post-experiment data science knowledge without the use of GenAI

This analysis looks at the effect of treatment on workers’ ability to correctly answer data science questions after the conclusion of the experiment. The x-axis is the mean probability of getting the correct answer for each treatment group.

| label | value |
|---|---|
| x-axis tick | 0.00 |
| x-axis tick | 0.25 |
| x-axis tick | 0.50 |
| x-axis tick | 0.75 |
| x-axis tick | 1.00 |

Numbers found on the page: 5/5.

### Fig. 4 (p. 11) — Fig. 4 Effect of AI treatment on workers’ predictions about the capabilities of ChatGPT

This analysis looks at the effect of treatment on workers’ confidence in AI’s capabilities. The x-axis is the difference in workers’ confidence out of 100 that ChatGPT can answer the question correctly.

| label | value |
|---|---|
| x-axis tick | 0 |
| x-axis tick | 25 |
| x-axis tick | 50 |
| x-axis tick | 75 |
| x-axis tick | 100 |

Numbers found on the page: 5/5.

### Fig. A1 (p. 15) — Fig. A1 Overview of the experimental design

The registration survey is in Appendix Section ??. The pre-experiment survey and training information can be found in Appendix Section ??. The text of all three tasks can be found in Appendix Section A.2. The postexperiment survey can be found in Appendix Section ??.

### Fig. A2 (p. 19) — Fig. A2 Outcome description and selection for the main analysis

This figure illustrates the different outcomes for each task, those selected for our main analysis and the reasoning behind the selection.

### Fig. B3 (p. 38) — Fig. B3 Effect of AI treatment on workers’ coding performance relative to that of data scientists

This plot reports the effect of the treatment on workers’ performance on the coding task. The y-axis is the worker’s binary grade on each set of actions in Python, where 0 is a perfect score and -1 is the lowest possible score.

| label | value |
|---|---|
| x-axis tick | -0.8 |
| x-axis tick | -0.4 |
| x-axis tick | 0.0 |

Numbers found on the page: 3/3.

### Fig. B4 (p. 40) — Fig. B4 Effect of AI treatment on workers’ statistical performance relative to that of data scientists

This plot reports the effect of the treatment on workers’ grades on each step of the statistics task. The y-axis is the workers’ grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score.

| label | value |
|---|---|
| x-axis tick | -0.8 |
| x-axis tick | -0.4 |
| x-axis tick | 0.0 |

Numbers found on the page: 3/3.

### Fig. B5 (p. 41) — Fig. B5 Effect of AI treatment on workers’ prediction performance relative to that of data scientists

This plot reports the effect of the treatment on workers’ performance on the prediction task. The y-axis is the worker’s grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score.

| label | value |
|---|---|
| x-axis tick | -1.00 |
| x-axis tick | -0.75 |
| x-axis tick | -0.50 |
| x-axis tick | -0.25 |
| x-axis tick | 0.00 |
| x-axis tick | 0.25 |

Numbers found on the page: 6/6.

### Numbers stated in the text

- p. 2 ✓ “In this paper, we run a randomized controlled trial (RCT) involving 986 consultants at the BCG, a global management consulting firm.” — Total number of consultants involved in the study.
- p. 2 ✓ “Each participant is randomly assigned two of three 90-minute tasks.” — Number and duration of tasks assigned to each participant.
- p. 2 ✓ “For the 487 participants who submitted output for these tasks, we measure the treatment and control group workers’ performance by comparing their output to a benchmark set by the performance of data scientists (who perform the tasks without access to GenAI) who regularly perform these types of tasks.” — Number of participants whose output was analyzed.
- p. 3 ✓ “On scores normalized to 0, which is the average performance of data scientists, treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” — Performance differences between treated and control workers across tasks.
- p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark for the “typical performance of a data scientist.”” — Number of data scientists forming the benchmark.
- p. 4 ✓ “The initial sample of 986 workers was split equally into treatment and control groups, of which 573 workers began the survey.” — Initial sample size and number who began the survey.
- p. 4 ✓ “Our analysis sample consisted of 487 participants who completed the two tasks.” — Final analysis sample size.
- p. 4 ✓ “A 15-20 minute tailored training to each experimental condition.” — Duration of the training session for each condition.
- p. 5 ✓ “However, more than 60% reported either having never coded before or knowing only the basics of coding.” — Proportion of workers with limited or no prior coding experience.
- p. 5 ✓ “To obtain the correct answer, a worker must take 10 correct steps, and thus, we also measured the percentage of the correct steps taken by the worker.” — Number of correct steps required in the coding task.
- p. 5 ✓ “Each task was intended to take 90 minutes to complete, and thus, to avoid fatigue, we assigned each participant two of the three tasks randomly, with the task order being randomized.” — Intended duration of each task and number assigned.
- p. 5 ✓ “This sample included 487 workers across the treatment and control groups.” — Total number of workers in the final analysis sample.
- p. 6 ✓ “On the coding task, treated workers performed 49 percentage points better than did workers in the control group.” — Treated workers' performance advantage on the coding task.
- p. 6 ✓ “In the 90 minutes allotted for the coding task, no worker in the control group achieved a perfect score, while five workers in the treatment group achieved a perfect score.” — Number of workers achieving a perfect score in coding.
- p. 7 ✓ “On average, control group workers were 63 percentage points away from the performance of data scientists, while treatment group workers were only 14 percentage points away.” — Distance of control and treatment groups from data scientist benchmark.
- p. 7 ✓ “On the statistical understanding problem, the treatment group performed only 12 percentage points lower than the benchmark, although we can reject with 95% confidence that they performed as well as the data scientists.” — Treatment group performance relative to benchmark on statistics problem.
- p. 7 ✓ “In the control group, workers’ performance was on average 32 percentage points lower than that of the data scientists.” — Control group performance relative to benchmark on statistics problem.
- p. 7 ✓ “On the prediction problem, compared with control group workers, treated workers obtain results 17 percentage points closer to those of data scientists.” — Performance improvement of treated workers on prediction problem compared to control.
- p. 7 ✓ “The control group had an average score of -0.43.” — Average score of the control group on the prediction problem.
- p. 7 ✓ “The treatment group performed better, with an average score of -0.26, but we can reject with 95% confidence that they performed as well as did the data scientists.” — Average score of the treatment group on the prediction problem.
- p. 7 ✓ “Among those with prior coding experience, the control group’s average score on the coding task was 56 percentage points away from the data scientists’ benchmark, while the treated workers scored a mere 5 percentage points less than the data scientists.” — Performance of workers with coding experience on the coding task compared to data scientists.
- p. 7 ✓ “On the statistics task, the control group’s competent coders performed 21 percentage points away from the benchmark, while the treated workers scored 5 percentage points away.” — Performance of competent coders on the statistics task compared to data scientists.
- p. 7 ✓ “On the prediction task, competent coders in the treatment group performed 27 percentage points better than did those in the control group but remained 20 percentage points away from the data scientists’ benchmark.” — Performance of competent coders on the prediction task compared to control and data scientists.
- p. 9 ✓ “Workers in both groups are optimistic about ChatGPT’s capabilities—the base rate for each question is between 65 and 78%.” — Base rate of workers' optimism regarding ChatGPT's capabilities.
- p. 9 ✓ “For all four of the questions that ChatGPT cannot answer, treated workers report a 5 to 10 percentage point greater likelihood that it can correctly answer each question.” — Increase in overconfidence among treated workers for unsolvable questions.
- p. 10 ✓ “For the 5 problems that ChatGPT cannot solve, 80% of the workers believe that ChatGPT can solve at least 3 problems.” — Proportion of workers demonstrating overconfidence in ChatGPT.

## c. The estimates mapped to the estimands

### E1 — In Coding task, Treatment versus Control on Submitted coding task, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table B4, col Coding Submitted (3), row GenAI Treatment Assigned (Trt) | OLS without controls |  | 0.78 |  |  |  |  | 369 | 0.069* | 0.069 | mean_difference | percentage points | 0.04 |  |  | * |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) 0.062” |  |

*Why E1_main is the main estimate:* Table B4 presents the main regression estimates of the treatment on submitting tasks, as referenced in the text.

### E2 — In Coding task, Treatment versus Control on Minutes on coding task, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table B6, col Mins on Coding (3), row GenAI Treatment Assigned (Trt) | OLS without controls |  | 78.48 |  |  |  |  | 303 | −8.884*** | -8.884 | mean_difference | minutes | 2.521 |  |  | *** |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) 0.026 0.043” |  |

*Why E2_main is the main estimate:* Table B6 is the primary table analyzing task duration.

### E3 — In Coding task, Treatment versus Control on Coding Task Score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table B3, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | OLS without controls |  | -0.63 |  |  |  |  | 300 | 0.490*** | 0.49 | mean_difference | score | 0.036 |  |  | *** |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) 0.490***” |  |

*Why E3_main is the main estimate:* Table B3 is the main table presenting average treatment effects on task scores.

### E4 — In Coding task, Control versus Data scientists on Coding Task Score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table B9, col Coding Task Score (1), row Control Assigned | OLS without controls |  | 0 |  |  |  |  | 331 | -0.629*** | -0.629 | mean_difference | score | 0.0809 |  |  | *** |  |  | p. 27 ✓ “Control Assigned -0.629***” |  |

*Why E4_main is the main estimate:* Table B9 compares the experimental arms directly to the data scientists benchmark.

### E5 — In Coding task, Treatment versus Data scientists on Coding Task Score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table B9, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | OLS without controls |  | 0 |  |  |  |  | 331 | -0.140* | -0.14 | mean_difference | score | 0.0833 |  |  | * |  |  | p. 27 ✓ “GenAI Treatment Assigned (Trt) -0.140*” |  |

*Why E5_main is the main estimate:* Table B9 compares the treatment arm directly to the data scientists benchmark.

### E6 — In Coding task, Treatment versus Control on Coding Task Score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table B11, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | OLS with interactions for coding ability |  | -0.63 |  |  |  |  | 300 | 0.547*** | 0.547 | mean_difference | score | 0.052 |  |  | *** |  |  | p. 29 ✓ “GenAI Treatment Assigned (Trt) 0.547***” |  |

*Why E6_main is the main estimate:* Table B11 estimates the effects based on pre-experiment coding ability; 'Never Coded' is the omitted category.

### E7 — In Coding task, Treatment versus Control on Coding Task Score, for Coding basics

*No estimate mapped.*

### E8 — In Coding task, Treatment versus Control on Coding Task Score, for Competent coder

*No estimate mapped.*

### E9 — In Coding task, Treatment versus Control on Coding Task Score, for Coding basics vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table B11, col Coding Task Score (1), row Coding basics x Trt | OLS with interactions for coding ability |  | -0.63 |  |  |  |  | 300 | −0.131 | -0.131 | interaction | score | 0.08 |  |  |  |  |  | p. 29 ✓ “Coding basics x Trt −0.131” |  |

*Why E9_main is the main estimate:* Table B11 estimates interaction effects.

### E10 — In Coding task, Treatment versus Control on Coding Task Score, for Competent coder vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table B11, col Coding Task Score (1), row Competent coder x Trt | OLS with interactions for coding ability |  | -0.63 |  |  |  |  | 300 | −0.038 | -0.038 | interaction | score | 0.085 |  |  |  |  |  | p. 29 ✓ “Competent coder x Trt −0.038” |  |

*Why E10_main is the main estimate:* Table B11 estimates interaction effects.

### E11 — In Coding task, Treatment versus Control on Coding Task Score, for Lacking knowledge of GPT's strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table B12, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | OLS with interaction for knowledge of GPT strengths |  | -0.63 |  |  |  |  | 300 | 0.503*** | 0.503 | mean_difference | score | 0.041 |  |  | *** |  |  | p. 30 ✓ “GenAI Treatment Assigned (Trt) 0.503***” |  |

*Why E11_main is the main estimate:* Table B12 estimates base effect for omitted group (lacking knowledge).

### E12 — In Coding task, Treatment versus Control on Coding Task Score, for Knowledge of GPT's strengths vs lacking

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table B12, col Coding Task Score (1), row Knowledge of GPT’s strengths x Trt | OLS with interaction for knowledge of GPT strengths |  | -0.63 |  |  |  |  | 300 | −0.062 | -0.062 | interaction | score | 0.088 |  |  |  |  |  | p. 30 ✓ “Knowledge of GPT’s strengths x Trt −0.062” |  |

*Why E12_main is the main estimate:* Table B12 estimates the interaction effect.

### E13 — In Coding task, Treatment versus Control on Coding Task Score, for Not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table B13, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | OLS with interaction for overconfidence |  | -0.63 |  |  |  |  | 300 | 0.512*** | 0.512 | mean_difference | score | 0.048 |  |  | *** |  |  | p. 31 ✓ “GenAI Treatment Assigned (Trt) 0.512***” |  |

*Why E13_main is the main estimate:* Table B13 estimates base effect for the omitted group (not overconfident).

### E14 — In Coding task, Treatment versus Control on Coding Task Score, for Overconfident vs not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table B13, col Coding Task Score (1), row Overconfident x Trt | OLS with interaction for overconfidence |  | -0.63 |  |  |  |  | 300 | −0.046 | -0.046 | interaction | score | 0.072 |  |  |  |  |  | p. 31 ✓ “Overconfident x Trt −0.046” |  |

*Why E14_main is the main estimate:* Table B13 estimates the interaction effect for overconfidence.

### E15 — In Coding task, Treatment versus Control on Coding Task Score, for No Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table B14, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | OLS with interaction for quantitative degree |  | -0.63 |  |  |  |  | 300 | 0.468*** | 0.468 | mean_difference | score | 0.041 |  |  | *** |  |  | p. 32 ✓ “GenAI Treatment Assigned (Trt) 0.468***” |  |

*Why E15_main is the main estimate:* Table B14 estimates the base effect for the omitted group (no Quant Degree).

### E16 — In Coding task, Treatment versus Control on Coding Task Score, for Quant Degree vs no Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table B14, col Coding Task Score (1), row Quant Degree x Trt | OLS with interaction for quantitative degree |  | -0.63 |  |  |  |  | 300 | 0.090 | 0.09 | interaction | score | 0.081 |  |  |  |  |  | p. 32 ✓ “Quant Degree x Trt 0.090” |  |

*Why E16_main is the main estimate:* Table B14 estimates the interaction effect for quantitative degree.

### E17 — In Coding task, Treatment versus Control on Data Cleaning, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table B19, col Data Cleaning (1), row GenAI Treatment Assigned (Trt) | OLS with controls |  | -0.26 |  |  |  |  | 300 | 0.204*** | 0.204 | mean_difference | score | 0.032 |  |  | *** |  |  | p. 37 ✓ “GenAI Treatment Assigned (Trt) 0.204***” |  |

*Why E17_main is the main estimate:* Table B19 analyzes the specific stages of coding performance.

### E18 — In Coding task, Control versus Data scientists on Data Cleaning, for Full sample

*No estimate mapped.*

### E19 — In Coding task, Treatment versus Data scientists on Data Cleaning, for Full sample

*No estimate mapped.*

### E20 — In Coding task, Treatment versus Control on Data Correct, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table B19, col Data Correct (2), row GenAI Treatment Assigned (Trt) | OLS with controls |  | -0.64 |  |  |  |  | 300 | 0.440*** | 0.44 | mean_difference | score | 0.059 |  |  | *** |  |  | p. 37 ✓ “GenAI Treatment Assigned (Trt) 0.204 ∗∗∗ 0.440” |  |

*Why E20_main is the main estimate:* Table B19 analyzes the specific stages of coding performance.

### E21 — In Coding task, Control versus Data scientists on Data Correct, for Full sample

*No estimate mapped.*

### E22 — In Coding task, Treatment versus Data scientists on Data Correct, for Full sample

*No estimate mapped.*

### E23 — In Coding task, Treatment versus Control on Merge & Filter, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table B19, col Merge & Filter (3), row GenAI Treatment Assigned (Trt) | OLS with controls |  | -0.82 |  |  |  |  | 300 | 0.738*** | 0.738 | mean_difference | score | 0.061 |  |  | *** |  |  | p. 37 ✓ “GenAI Treatment Assigned (Trt) 0” |  |

*Why E23_main is the main estimate:* Table B19 analyzes the specific stages of coding performance.

### E24 — In Coding task, Control versus Data scientists on Merge & Filter, for Full sample

*No estimate mapped.*

### E25 — In Coding task, Treatment versus Data scientists on Merge & Filter, for Full sample

*No estimate mapped.*

### E26 — In Statistics task, Treatment versus Control on Submitted statistics task, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table B4, col Stats Submitted (1), row GenAI Treatment Assigned (Trt) | OLS without controls |  | 0.85 |  |  |  |  | 369 | 0.062* | 0.062 | mean_difference | percentage points | 0.033 |  |  | * |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) 0.062*” |  |

*Why E26_main is the main estimate:* Table B4 presents the regression effect of the treatment on submitting tasks.

### E27 — In Statistics task, Treatment versus Control on Minutes on statistics task, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table B6, col Mins on Stats (1), row GenAI Treatment Assigned (Trt) | OLS without controls |  | 63.34 |  |  |  |  | 327 | 2.312 | 2.312 | mean_difference | minutes | 2.407 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) 2.312” |  |

*Why E27_main is the main estimate:* Table B6 is the primary table analyzing task duration.

### E28 — In Statistics task, Treatment versus Control on Statistics Task Score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table B3, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | OLS without controls |  | -0.32 |  |  |  |  | 330 | 0.201*** | 0.201 | mean_difference | score | 0.026 |  |  | *** |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) 0.201***” |  |

*Why E28_main is the main estimate:* Table B3 is the main table presenting average treatment effects on task scores.

### E29 — In Statistics task, Control versus Data scientists on Statistics Task Score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table B9, col Stats Task Score (2), row Control Assigned | OLS without controls |  | 0 |  |  |  |  | 357 | -0.323*** | -0.323 | mean_difference | score | 0.0437 |  |  | *** |  |  | p. 27 ✓ “Control Assigned -0.323***” |  |

*Why E29_main is the main estimate:* Table B9 compares the experimental arms directly to the benchmark.

### E30 — In Statistics task, Treatment versus Data scientists on Statistics Task Score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table B9, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | OLS without controls |  | 0 |  |  |  |  | 357 | -0.123*** | -0.123 | mean_difference | score | 0.0439 |  |  | *** |  |  | p. 27 ✓ “GenAI Treatment Assigned (Trt) -0.140* -0.123” |  |

*Why E30_main is the main estimate:* Table B9 compares the treatment arm directly to the benchmark.

### E31 — In Statistics task, Treatment versus Control on Statistics Task Score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table B11, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | OLS with interactions for coding ability |  | -0.32 |  |  |  |  | 330 | 0.311*** | 0.311 | mean_difference | score | 0.048 |  |  | *** |  |  | p. 29 ✓ “GenAI Treatment Assigned (Trt) 0.547 ∗∗∗ 0.311” |  |

*Why E31_main is the main estimate:* Table B11 estimates the base effect for the omitted category (Never Coded).

### E32 — In Statistics task, Treatment versus Control on Statistics Task Score, for Coding basics

*No estimate mapped.*

### E33 — In Statistics task, Treatment versus Control on Statistics Task Score, for Competent coder

*No estimate mapped.*

### E34 — In Statistics task, Treatment versus Control on Statistics Task Score, for Coding basics vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Table B11, col Stats Task Score (2), row Coding basics x Trt | OLS with interactions for coding ability |  | -0.32 |  |  |  |  | 330 | −0.143** | -0.143 | interaction | score | 0.063 |  |  | ** |  |  | p. 29 ✓ “Coding basics x Trt −0.131 −0.143” |  |

*Why E34_main is the main estimate:* Table B11 estimates the interaction effect.

### E35 — In Statistics task, Treatment versus Control on Statistics Task Score, for Competent coder vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Table B11, col Stats Task Score (2), row Competent coder x Trt | OLS with interactions for coding ability |  | -0.32 |  |  |  |  | 330 | −0.154** | -0.154 | interaction | score | 0.062 |  |  | ** |  |  | p. 29 ✓ “Competent coder x Trt −0.038 −0.154” |  |

*Why E35_main is the main estimate:* Table B11 estimates the interaction effect.

### E36 — In Statistics task, Treatment versus Control on Statistics Task Score, for Lacking knowledge of GPT's strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Table B12, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | OLS with interaction for knowledge of GPT strengths |  | -0.32 |  |  |  |  | 330 | 0.183*** | 0.183 | mean_difference | score | 0.03 |  |  | *** |  |  | p. 30 ✓ “GenAI Treatment Assigned (Trt) 0.503 ∗∗∗ 0.183” |  |

*Why E36_main is the main estimate:* Table B12 estimates the base effect for the omitted category (lacking knowledge).

### E37 — In Statistics task, Treatment versus Control on Statistics Task Score, for Knowledge of GPT's strengths vs lacking

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | Table B12, col Stats Task Score (2), row Knowledge of GPT’s strengths x Trt | OLS with interaction for knowledge of GPT strengths |  | -0.32 |  |  |  |  | 330 | 0.080 | 0.08 | interaction | score | 0.063 |  |  |  |  |  | p. 30 ✓ “Knowledge of GPT’s strengths x Trt −0.062 0.080” |  |

*Why E37_main is the main estimate:* Table B12 estimates the interaction effect.

### E38 — In Statistics task, Treatment versus Control on Statistics Task Score, for Not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | Table B13, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | OLS with interaction for overconfidence |  | -0.32 |  |  |  |  | 330 | 0.250*** | 0.25 | mean_difference | score | 0.038 |  |  | *** |  |  | p. 31 ✓ “GenAI Treatment Assigned (Trt) 0.512 ∗∗∗ 0.250” |  |

*Why E38_main is the main estimate:* Table B13 estimates base effect for not overconfident group.

### E39 — In Statistics task, Treatment versus Control on Statistics Task Score, for Overconfident vs not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | Table B13, col Stats Task Score (2), row Overconfident x Trt | OLS with interaction for overconfidence |  | -0.32 |  |  |  |  | 330 | −0.094* | -0.094 | interaction | score | 0.052 |  |  | * |  |  | p. 31 ✓ “Overconfident x Trt −0.046 −0.094” |  |

*Why E39_main is the main estimate:* Table B13 estimates the interaction effect.

### E40 — In Statistics task, Treatment versus Control on Statistics Task Score, for No Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | Table B14, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | OLS with interaction for quantitative degree |  | -0.32 |  |  |  |  | 330 | 0.184*** | 0.184 | mean_difference | score | 0.03 |  |  | *** |  |  | p. 32 ✓ “GenAI Treatment Assigned (Trt) 0.468 ∗∗∗ 0.184” |  |

*Why E40_main is the main estimate:* Table B14 estimates the base effect for the omitted category (no Quant Degree).

### E41 — In Statistics task, Treatment versus Control on Statistics Task Score, for Quant Degree vs no Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_main | main | Table B14, col Stats Task Score (2), row Quant Degree x Trt | OLS with interaction for quantitative degree |  | -0.32 |  |  |  |  | 330 | 0.089 | 0.089 | interaction | score | 0.057 |  |  |  |  |  | p. 32 ✓ “Quant Degree x Trt 0.089” |  |

*Why E41_main is the main estimate:* Table B14 estimates the interaction effect.

### E42 — In Statistics task, Treatment versus Control on Identifying Errors, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_main | main | Table B20, col Identifying Errors (1), row GenAI Treatment Assigned (Trt) | OLS with controls |  | -0.42 |  |  |  |  | 333 | 0.389*** | 0.389 | mean_difference | score | 0.08 |  |  | *** |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) 0.389***” |  |

*Why E42_main is the main estimate:* Table B20 analyzes the specific components of the statistics task.

### E43 — In Statistics task, Control versus Data scientists on Identifying Errors, for Full sample

*No estimate mapped.*

### E44 — In Statistics task, Treatment versus Data scientists on Identifying Errors, for Full sample

*No estimate mapped.*

### E45 — In Statistics task, Treatment versus Control on Visual ML Questions, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_main | main | Table B20, col Visual ML Questions (2), row GenAI Treatment Assigned (Trt) | OLS with controls |  | -0.38 |  |  |  |  | 329 | 0.187*** | 0.187 | mean_difference | score | 0.029 |  |  | *** |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) 0.182 ∗∗∗ 0.127” |  |

*Why E45_main is the main estimate:* Table B20 analyzes specific components of the statistics task.

### E46 — In Statistics task, Control versus Data scientists on Visual ML Questions, for Full sample

*No estimate mapped.*

### E47 — In Statistics task, Treatment versus Data scientists on Visual ML Questions, for Full sample

*No estimate mapped.*

### E48 — In Statistics task, Treatment versus Control on Probability Questions, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_main | main | Table B20, col Probability Questions (3), row GenAI Treatment Assigned (Trt) | OLS with controls |  | -0.22 |  |  |  |  | 329 | 0.068** | 0.068 | mean_difference | score | 0.032 |  |  | ** |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) 0.389 ∗∗∗ 0.187” |  |

*Why E48_main is the main estimate:* Table B20 analyzes specific components of the statistics task.

### E49 — In Statistics task, Control versus Data scientists on Probability Questions, for Full sample

*No estimate mapped.*

### E50 — In Statistics task, Treatment versus Data scientists on Probability Questions, for Full sample

*No estimate mapped.*

### E51 — In Prediction task, Treatment versus Control on Submitted prediction task, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_main | main | Table B4, col Prediction Submitted (2), row GenAI Treatment Assigned (Trt) | OLS without controls |  | 0.87 |  |  |  |  | 364 | 0.018 | 0.018 | mean_difference | percentage points | 0.035 |  |  |  |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) 0.062 ∗ 0.018” |  |

*Why E51_main is the main estimate:* Table B4 presents the regression effect of the treatment on submitting tasks.

### E52 — In Prediction task, Treatment versus Control on Minutes on prediction task, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_main | main | Table B6, col Mins on Prediction (2), row GenAI Treatment Assigned (Trt) | OLS without controls |  | 68.48 |  |  |  |  | 318 | −14.450*** | -14.45 | mean_difference | minutes | 2.946 |  |  | *** |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) 0.026 0.043 (0” |  |

*Why E52_main is the main estimate:* Table B6 is the primary table analyzing task duration.

### E53 — In Prediction task, Treatment versus Control on Prediction Task Score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_main | main | Table B3, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | OLS without controls |  | -0.43 |  |  |  |  | 298 | 0.172*** | 0.172 | mean_difference | score | 0.042 |  |  | *** |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) 0.172***” |  |

*Why E53_main is the main estimate:* Table B3 is the main table presenting average treatment effects on task scores.

### E54 — In Prediction task, Control versus Data scientists on Prediction Task Score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_main | main | Table B9, col Prediction Task Score (3), row Control Assigned | OLS without controls |  | 0 |  |  |  |  | 342 | 0.432*** | 0.432 | mean_difference | score | 0.0345 |  |  | *** |  |  | p. 27 ✓ “Control Assigned 0.432***” |  |

*Why E54_main is the main estimate:* Table B9 compares the experimental arms directly to the benchmark.

### E55 — In Prediction task, Treatment versus Data scientists on Prediction Task Score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_main | main | Table B9, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | OLS without controls |  | 0 |  |  |  |  | 342 | 0.260*** | 0.26 | mean_difference | score | 0.0238 |  |  | *** |  |  | p. 27 ✓ “GenAI Treatment Assigned (Trt) -0.140* -0.123*** 0” |  |

*Why E55_main is the main estimate:* Table B9 compares the treatment arm directly to the benchmark.

### E56 — In Prediction task, Treatment versus Control on Prediction Task Score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_main | main | Table B11, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | OLS with interactions for coding ability |  | -0.43 |  |  |  |  | 298 | 0.091 | 0.091 | mean_difference | score | 0.087 |  |  |  |  |  | p. 29 ✓ “GenAI Treatment Assigned (Trt) 0.547 ∗∗∗ 0.311” |  |

*Why E56_main is the main estimate:* Table B11 estimates the base effect for the omitted category (Never Coded).

### E57 — In Prediction task, Treatment versus Control on Prediction Task Score, for Coding basics

*No estimate mapped.*

### E58 — In Prediction task, Treatment versus Control on Prediction Task Score, for Competent coder

*No estimate mapped.*

### E59 — In Prediction task, Treatment versus Control on Prediction Task Score, for Coding basics vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_main | main | Table B11, col Prediction Task Score (3), row Coding basics x Trt | OLS with interactions for coding ability |  | -0.43 |  |  |  |  | 298 | 0.052 | 0.052 | interaction | score | 0.109 |  |  |  |  |  | p. 29 ✓ “Coding basics x Trt −0.131 −0” |  |

*Why E59_main is the main estimate:* Table B11 estimates the interaction effect.

### E60 — In Prediction task, Treatment versus Control on Prediction Task Score, for Competent coder vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_main | main | Table B11, col Prediction Task Score (3), row Competent coder x Trt | OLS with interactions for coding ability |  | -0.43 |  |  |  |  | 298 | 0.175 | 0.175 | interaction | score | 0.112 |  |  |  |  |  | p. 29 ✓ “Competent coder x Trt −0.038 −0.154” |  |

*Why E60_main is the main estimate:* Table B11 estimates the interaction effect.

### E61 — In Prediction task, Treatment versus Control on Prediction Task Score, for Lacking knowledge of GPT's strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_main | main | Table B12, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | OLS with interaction for knowledge of GPT strengths |  | -0.43 |  |  |  |  | 298 | 0.128*** | 0.128 | mean_difference | score | 0.047 |  |  | *** |  |  | p. 30 ✓ “GenAI Treatment Assigned (Trt) 0.503 ∗∗∗ 0.183” |  |

*Why E61_main is the main estimate:* Table B12 estimates the base effect for the omitted category (lacking knowledge).

### E62 — In Prediction task, Treatment versus Control on Prediction Task Score, for Knowledge of GPT's strengths vs lacking

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_main | main | Table B12, col Prediction Task Score (3), row Knowledge of GPT’s strengths x Trt | OLS with interaction for knowledge of GPT strengths |  | -0.43 |  |  |  |  | 298 | 0.195** | 0.195 | interaction | score | 0.098 |  |  | ** |  |  | p. 30 ✓ “Knowledge of GPT’s strengths x Trt −0” |  |

*Why E62_main is the main estimate:* Table B12 estimates the interaction effect.

### E63 — In Prediction task, Treatment versus Control on Prediction Task Score, for Not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_main | main | Table B13, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | OLS with interaction for overconfidence |  | -0.43 |  |  |  |  | 298 | 0.214*** | 0.214 | mean_difference | score | 0.061 |  |  | *** |  |  | p. 31 ✓ “GenAI Treatment Assigned (Trt) 0.512” |  |

*Why E63_main is the main estimate:* Table B13 estimates the base effect for the not overconfident group.

### E64 — In Prediction task, Treatment versus Control on Prediction Task Score, for Overconfident vs not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_main | main | Table B13, col Prediction Task Score (3), row Overconfident x Trt | OLS with interaction for overconfidence |  | -0.43 |  |  |  |  | 298 | −0.087 | -0.087 | interaction | score | 0.083 |  |  |  |  |  | p. 31 ✓ “Overconfident x Trt −0.046” |  |

*Why E64_main is the main estimate:* Table B13 estimates the interaction effect.

### E65 — In Prediction task, Treatment versus Control on Prediction Task Score, for No Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_main | main | Table B14, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | OLS with interaction for quantitative degree |  | -0.43 |  |  |  |  | 298 | 0.193*** | 0.193 | mean_difference | score | 0.049 |  |  | *** |  |  | p. 32 ✓ “GenAI Treatment Assigned (Trt) 0.468 ∗∗∗ 0.184” |  |

*Why E65_main is the main estimate:* Table B14 estimates the base effect for the omitted category (no Quant Degree).

### E66 — In Prediction task, Treatment versus Control on Prediction Task Score, for Quant Degree vs no Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_main | main | Table B14, col Prediction Task Score (3), row Quant Degree x Trt | OLS with interaction for quantitative degree |  | -0.43 |  |  |  |  | 298 | −0.070 | -0.07 | interaction | score | 0.093 |  |  |  |  |  | p. 32 ✓ “Quant Degree x Trt −0.070” |  |

*Why E66_main is the main estimate:* Table B14 estimates the interaction effect.

### E67 — In Prediction task, Treatment versus Control on Process Score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_main | main | Table B21, col Process Score (2), row GenAI Treatment Assigned (Trt) | OLS with controls |  | -0.38 |  |  |  |  | 281 | 0.127*** | 0.127 | mean_difference | score | 0.045 |  |  | *** |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) 0.182 ∗∗∗ 0.127” |  |

*Why E67_main is the main estimate:* Table B21 analyzes specific components of the prediction task.

### E68 — In Prediction task, Control versus Data scientists on Process Score, for Full sample

*No estimate mapped.*

### E69 — In Prediction task, Treatment versus Data scientists on Process Score, for Full sample

*No estimate mapped.*

### E70 — In First assigned task, Treatment versus Control on Submitted first assigned task, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_main | main | Table B5, col Task 1 Submitted (1), row GenAI Treatment Assigned (Trt) | OLS without controls |  | 0.88 |  |  |  |  | 573 | 0.026 | 0.026 | mean_difference | percentage points | 0.026 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) 0.026” |  |

*Why E70_main is the main estimate:* Table B5 provides the regression effect on submitting the first task.

### E71 — In Second assigned task, Treatment versus Control on Submitted second assigned task, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_main | main | Table B5, col Task 2 Submitted (2), row GenAI Treatment Assigned (Trt) | OLS without controls |  | 0.83 |  |  |  |  | 573 | 0.043 | 0.043 | mean_difference | percentage points | 0.03 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) 0.026 0.043” |  |

*Why E71_main is the main estimate:* Table B5 provides the regression effect on submitting the second task.

### Estimands without a number

- E7: Figure 2 prints the subgroup means but no numerical estimates are provided.
- E8: Figure 2 prints the subgroup means but no numerical estimates are provided.
- E18: Figure B3 plots the performance relative to data scientists but prints no numerical estimates.
- E19: Figure B3 plots the performance relative to data scientists but prints no numerical estimates.
- E21: Figure B3 plots the performance relative to data scientists but prints no numerical estimates.
- E22: Figure B3 plots the performance relative to data scientists but prints no numerical estimates.
- E24: Figure B3 plots the performance relative to data scientists but prints no numerical estimates.
- E25: Figure B3 plots the performance relative to data scientists but prints no numerical estimates.
- E32: Figure 2 prints the subgroup means but no numerical estimates are provided.
- E33: Figure 2 prints the subgroup means but no numerical estimates are provided.
- E43: Figure B4 plots the performance relative to data scientists but prints no numerical estimates.
- E44: Figure B4 plots the performance relative to data scientists but prints no numerical estimates.
- E46: Figure B4 plots the performance relative to data scientists but prints no numerical estimates.
- E47: Figure B4 plots the performance relative to data scientists but prints no numerical estimates.
- E49: Figure B4 plots the performance relative to data scientists but prints no numerical estimates.
- E50: Figure B4 plots the performance relative to data scientists but prints no numerical estimates.
- E57: Figure 2 prints the subgroup means but no numerical estimates are provided.
- E58: Figure 2 prints the subgroup means but no numerical estimates are provided.
- E68: Figure B5 plots the performance relative to data scientists but prints no numerical estimates.
- E69: Figure B5 plots the performance relative to data scientists but prints no numerical estimates.

### Effect estimates in the exhibits that belong to no estimand

- Table B7, All columns: Effect of AI treatment on post-experiment data science knowledge.
- Table B8, All columns: Effect of AI treatment on post-experiment questions about GPT-4’s capabilities.
- Table B10, All columns: Heterogeneous effects of AI on post-experiment data science knowledge.
- Fig. 3, All estimates: Effect of AI on post-experiment data science knowledge without AI.
- Fig. 4, All estimates: Effect of AI on predictions about ChatGPT capabilities.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 3 |
| period_end_year | 2024 (p. 4 ✓) |
| period_end_month | 4 |
| sample_size | 487 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 12 ✓) |
| study_notes | "The study compares non-technical workers (consultants) with and without GenAI to a benchmark group of data scientists without GenAI across randomly assigned data science tasks." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Coding task" |
| task_label | "programming" (p. 16 ✓) |
| soc_major_group | "15" (p. 16 ✓) |
| task_structure | "closed" (p. 18 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on using Stack Overflow and other resources commonly used by data scientists" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT (GPT-4)" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Data scientists" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "completed the tasks used in the experiment without using AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Statistics task" |
| task_label | "data_analysis" (p. 16 ✓) |
| soc_major_group | "15" (p. 16 ✓) |
| task_structure | "closed" (p. 18 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on using Stack Overflow and other resources commonly used by data scientists" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT (GPT-4)" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Data scientists" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "completed the tasks used in the experiment without using AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Prediction task" |
| task_label | "data_analysis" (p. 17 ✓) |
| soc_major_group | "15" (p. 17 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on using Stack Overflow and other resources commonly used by data scientists" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT (GPT-4)" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Data scientists" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "completed the tasks used in the experiment without using AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "First assigned task" |
| task_label | "data_analysis" (p. 5 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "T4 represents the first randomly assigned task per participant (aggregating across the three possible data science tasks)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on using Stack Overflow and other resources commonly used by data scientists" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT (GPT-4)" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Second assigned task" |
| task_label | "data_analysis" (p. 5 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "T5 represents the second randomly assigned task per participant." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on using Stack Overflow and other resources commonly used by data scientists" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT (GPT-4)" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

5 task(s), 13 arm(s), 99 result row(s) (48 reference-arm rows, 99 marked main). Quotes found: 336/336.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Submitted coding task | Full sample |  | reference | ✓ |  | 0.78 |  |  |  |  | Table B4, col Coding Submitted (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Submitted coding task | Full sample |  | main | ✓ |  |  |  | 0.069* | 0.04 | * | Table B4, col Coding Submitted (3), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Minutes on coding task | Full sample |  | reference | ✓ |  | 78.48 |  |  |  |  | Table B6, col Mins on Coding (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Minutes on coding task | Full sample |  | main | ✓ |  |  |  | −8.884*** | 2.521 | *** | Table B6, col Mins on Coding (3), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Coding Task Score | Full sample |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B3, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | Full sample |  | main | ✓ |  |  |  | 0.490*** | 0.036 | *** | Table B3, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | C2 |  | Coding Task Score | Full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col Coding Task Score (1), row Control Assigned |
| T1 | C | C2 | Coding Task Score | Full sample |  | main | ✓ |  |  |  | -0.629*** | 0.0809 | *** | Table B9, col Coding Task Score (1), row Control Assigned |
| T1 | T1 | C2 | Coding Task Score | Full sample |  | main | ✓ |  |  |  | -0.140* | 0.0833 | * | Table B9, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Coding Task Score | Never coded |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B11, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | Never coded |  | main | ✓ |  |  |  | 0.547*** | 0.052 | *** | Table B11, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Coding Task Score | Coding basics vs Never coded |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B11, col Coding Task Score (1), row Coding basics x Trt |
| T1 | T1 | C | Coding Task Score | Coding basics vs Never coded |  | main | ✓ |  |  |  | −0.131 | 0.08 |  | Table B11, col Coding Task Score (1), row Coding basics x Trt |
| T1 | C |  | Coding Task Score | Competent coder vs Never coded |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B11, col Coding Task Score (1), row Competent coder x Trt |
| T1 | T1 | C | Coding Task Score | Competent coder vs Never coded |  | main | ✓ |  |  |  | −0.038 | 0.085 |  | Table B11, col Coding Task Score (1), row Competent coder x Trt |
| T1 | C |  | Coding Task Score | Lacking knowledge of GPT's strengths |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B12, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | Lacking knowledge of GPT's strengths |  | main | ✓ |  |  |  | 0.503*** | 0.041 | *** | Table B12, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Coding Task Score | Knowledge of GPT's strengths vs lacking |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B12, col Coding Task Score (1), row Knowledge of GPT’s strengths x Trt |
| T1 | T1 | C | Coding Task Score | Knowledge of GPT's strengths vs lacking |  | main | ✓ |  |  |  | −0.062 | 0.088 |  | Table B12, col Coding Task Score (1), row Knowledge of GPT’s strengths x Trt |
| T1 | C |  | Coding Task Score | Not overconfident |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B13, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | Not overconfident |  | main | ✓ |  |  |  | 0.512*** | 0.048 | *** | Table B13, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Coding Task Score | Overconfident vs not overconfident |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B13, col Coding Task Score (1), row Overconfident x Trt |
| T1 | T1 | C | Coding Task Score | Overconfident vs not overconfident |  | main | ✓ |  |  |  | −0.046 | 0.072 |  | Table B13, col Coding Task Score (1), row Overconfident x Trt |
| T1 | C |  | Coding Task Score | No Quant Degree |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B14, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | No Quant Degree |  | main | ✓ |  |  |  | 0.468*** | 0.041 | *** | Table B14, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Coding Task Score | Quant Degree vs no Quant Degree |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B14, col Coding Task Score (1), row Quant Degree x Trt |
| T1 | T1 | C | Coding Task Score | Quant Degree vs no Quant Degree |  | main | ✓ |  |  |  | 0.090 | 0.081 |  | Table B14, col Coding Task Score (1), row Quant Degree x Trt |
| T1 | C |  | Data Cleaning | Full sample |  | reference | ✓ |  | -0.26 |  |  |  |  | Table B19, col Data Cleaning (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Data Cleaning | Full sample |  | main | ✓ |  |  |  | 0.204*** | 0.032 | *** | Table B19, col Data Cleaning (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Data Correct | Full sample |  | reference | ✓ |  | -0.64 |  |  |  |  | Table B19, col Data Correct (2), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Data Correct | Full sample |  | main | ✓ |  |  |  | 0.440*** | 0.059 | *** | Table B19, col Data Correct (2), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Merge & Filter | Full sample |  | reference | ✓ |  | -0.82 |  |  |  |  | Table B19, col Merge & Filter (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Merge & Filter | Full sample |  | main | ✓ |  |  |  | 0.738*** | 0.061 | *** | Table B19, col Merge & Filter (3), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Submitted statistics task | Full sample |  | reference | ✓ |  | 0.85 |  |  |  |  | Table B4, col Stats Submitted (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Submitted statistics task | Full sample |  | main | ✓ |  |  |  | 0.062* | 0.033 | * | Table B4, col Stats Submitted (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Minutes on statistics task | Full sample |  | reference | ✓ |  | 63.34 |  |  |  |  | Table B6, col Mins on Stats (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Minutes on statistics task | Full sample |  | main | ✓ |  |  |  | 2.312 | 2.407 |  | Table B6, col Mins on Stats (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Statistics Task Score | Full sample |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B3, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | Full sample |  | main | ✓ |  |  |  | 0.201*** | 0.026 | *** | Table B3, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | C2 |  | Statistics Task Score | Full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col Stats Task Score (2), row Control Assigned |
| T2 | C | C2 | Statistics Task Score | Full sample |  | main | ✓ |  |  |  | -0.323*** | 0.0437 | *** | Table B9, col Stats Task Score (2), row Control Assigned |
| T2 | T1 | C2 | Statistics Task Score | Full sample |  | main | ✓ |  |  |  | -0.123*** | 0.0439 | *** | Table B9, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Statistics Task Score | Never coded |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B11, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | Never coded |  | main | ✓ |  |  |  | 0.311*** | 0.048 | *** | Table B11, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Statistics Task Score | Coding basics vs Never coded |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B11, col Stats Task Score (2), row Coding basics x Trt |
| T2 | T1 | C | Statistics Task Score | Coding basics vs Never coded |  | main | ✓ |  |  |  | −0.143** | 0.063 | ** | Table B11, col Stats Task Score (2), row Coding basics x Trt |
| T2 | C |  | Statistics Task Score | Competent coder vs Never coded |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B11, col Stats Task Score (2), row Competent coder x Trt |
| T2 | T1 | C | Statistics Task Score | Competent coder vs Never coded |  | main | ✓ |  |  |  | −0.154** | 0.062 | ** | Table B11, col Stats Task Score (2), row Competent coder x Trt |
| T2 | C |  | Statistics Task Score | Lacking knowledge of GPT's strengths |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B12, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | Lacking knowledge of GPT's strengths |  | main | ✓ |  |  |  | 0.183*** | 0.03 | *** | Table B12, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Statistics Task Score | Knowledge of GPT's strengths vs lacking |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B12, col Stats Task Score (2), row Knowledge of GPT’s strengths x Trt |
| T2 | T1 | C | Statistics Task Score | Knowledge of GPT's strengths vs lacking |  | main | ✓ |  |  |  | 0.080 | 0.063 |  | Table B12, col Stats Task Score (2), row Knowledge of GPT’s strengths x Trt |
| T2 | C |  | Statistics Task Score | Not overconfident |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B13, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | Not overconfident |  | main | ✓ |  |  |  | 0.250*** | 0.038 | *** | Table B13, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Statistics Task Score | Overconfident vs not overconfident |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B13, col Stats Task Score (2), row Overconfident x Trt |
| T2 | T1 | C | Statistics Task Score | Overconfident vs not overconfident |  | main | ✓ |  |  |  | −0.094* | 0.052 | * | Table B13, col Stats Task Score (2), row Overconfident x Trt |
| T2 | C |  | Statistics Task Score | No Quant Degree |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B14, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | No Quant Degree |  | main | ✓ |  |  |  | 0.184*** | 0.03 | *** | Table B14, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Statistics Task Score | Quant Degree vs no Quant Degree |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B14, col Stats Task Score (2), row Quant Degree x Trt |
| T2 | T1 | C | Statistics Task Score | Quant Degree vs no Quant Degree |  | main | ✓ |  |  |  | 0.089 | 0.057 |  | Table B14, col Stats Task Score (2), row Quant Degree x Trt |
| T2 | C |  | Identifying Errors | Full sample |  | reference | ✓ |  | -0.42 |  |  |  |  | Table B20, col Identifying Errors (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Identifying Errors | Full sample |  | main | ✓ |  |  |  | 0.389*** | 0.08 | *** | Table B20, col Identifying Errors (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Visual ML Questions | Full sample |  | reference | ✓ |  | -0.38 |  |  |  |  | Table B20, col Visual ML Questions (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Visual ML Questions | Full sample |  | main | ✓ |  |  |  | 0.187*** | 0.029 | *** | Table B20, col Visual ML Questions (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Probability Questions | Full sample |  | reference | ✓ |  | -0.22 |  |  |  |  | Table B20, col Probability Questions (3), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Probability Questions | Full sample |  | main | ✓ |  |  |  | 0.068** | 0.032 | ** | Table B20, col Probability Questions (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Submitted prediction task | Full sample |  | reference | ✓ |  | 0.87 |  |  |  |  | Table B4, col Prediction Submitted (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Submitted prediction task | Full sample |  | main | ✓ |  |  |  | 0.018 | 0.035 |  | Table B4, col Prediction Submitted (2), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Minutes on prediction task | Full sample |  | reference | ✓ |  | 68.48 |  |  |  |  | Table B6, col Mins on Prediction (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Minutes on prediction task | Full sample |  | main | ✓ |  |  |  | −14.450*** | 2.946 | *** | Table B6, col Mins on Prediction (2), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Prediction Task Score | Full sample |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B3, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | Full sample |  | main | ✓ |  |  |  | 0.172*** | 0.042 | *** | Table B3, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C2 |  | Prediction Task Score | Full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col Prediction Task Score (3), row Control Assigned |
| T3 | C | C2 | Prediction Task Score | Full sample |  | main | ✓ |  |  |  | 0.432*** | 0.0345 | *** | Table B9, col Prediction Task Score (3), row Control Assigned |
| T3 | T1 | C2 | Prediction Task Score | Full sample |  | main | ✓ |  |  |  | 0.260*** | 0.0238 | *** | Table B9, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Prediction Task Score | Never coded |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B11, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | Never coded |  | main | ✓ |  |  |  | 0.091 | 0.087 |  | Table B11, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Prediction Task Score | Coding basics vs Never coded |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B11, col Prediction Task Score (3), row Coding basics x Trt |
| T3 | T1 | C | Prediction Task Score | Coding basics vs Never coded |  | main | ✓ |  |  |  | 0.052 | 0.109 |  | Table B11, col Prediction Task Score (3), row Coding basics x Trt |
| T3 | C |  | Prediction Task Score | Competent coder vs Never coded |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B11, col Prediction Task Score (3), row Competent coder x Trt |
| T3 | T1 | C | Prediction Task Score | Competent coder vs Never coded |  | main | ✓ |  |  |  | 0.175 | 0.112 |  | Table B11, col Prediction Task Score (3), row Competent coder x Trt |
| T3 | C |  | Prediction Task Score | Lacking knowledge of GPT's strengths |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B12, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | Lacking knowledge of GPT's strengths |  | main | ✓ |  |  |  | 0.128*** | 0.047 | *** | Table B12, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Prediction Task Score | Knowledge of GPT's strengths vs lacking |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B12, col Prediction Task Score (3), row Knowledge of GPT’s strengths x Trt |
| T3 | T1 | C | Prediction Task Score | Knowledge of GPT's strengths vs lacking |  | main | ✓ |  |  |  | 0.195** | 0.098 | ** | Table B12, col Prediction Task Score (3), row Knowledge of GPT’s strengths x Trt |
| T3 | C |  | Prediction Task Score | Not overconfident |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B13, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | Not overconfident |  | main | ✓ |  |  |  | 0.214*** | 0.061 | *** | Table B13, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Prediction Task Score | Overconfident vs not overconfident |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B13, col Prediction Task Score (3), row Overconfident x Trt |
| T3 | T1 | C | Prediction Task Score | Overconfident vs not overconfident |  | main | ✓ |  |  |  | −0.087 | 0.083 |  | Table B13, col Prediction Task Score (3), row Overconfident x Trt |
| T3 | C |  | Prediction Task Score | No Quant Degree |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B14, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | No Quant Degree |  | main | ✓ |  |  |  | 0.193*** | 0.049 | *** | Table B14, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Prediction Task Score | Quant Degree vs no Quant Degree |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B14, col Prediction Task Score (3), row Quant Degree x Trt |
| T3 | T1 | C | Prediction Task Score | Quant Degree vs no Quant Degree |  | main | ✓ |  |  |  | −0.070 | 0.093 |  | Table B14, col Prediction Task Score (3), row Quant Degree x Trt |
| T3 | C |  | Process Score | Full sample |  | reference | ✓ |  | -0.38 |  |  |  |  | Table B21, col Process Score (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Process Score | Full sample |  | main | ✓ |  |  |  | 0.127*** | 0.045 | *** | Table B21, col Process Score (2), row GenAI Treatment Assigned (Trt) |
| T4 | C |  | Submitted first assigned task | Full sample |  | reference | ✓ |  | 0.88 |  |  |  |  | Table B5, col Task 1 Submitted (1), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | Submitted first assigned task | Full sample |  | main | ✓ |  |  |  | 0.026 | 0.026 |  | Table B5, col Task 1 Submitted (1), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Submitted second assigned task | Full sample |  | reference | ✓ |  | 0.83 |  |  |  |  | Table B5, col Task 2 Submitted (2), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Submitted second assigned task | Full sample |  | main | ✓ |  |  |  | 0.043 | 0.03 |  | Table B5, col Task 2 Submitted (2), row GenAI Treatment Assigned (Trt) |

### Checks: 65 failing, 187 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.78 does not appear in its quote
- **fail** `tasks[0].results[1].effect:effect_value` number_not_in_quote: effect_value = 0.069 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 78.48 does not appear in its quote
- **fail** `tasks[0].results[3].effect:effect_value` number_not_in_quote: effect_value = -8.884 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = -0.26 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = -0.64 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = -0.82 does not appear in its quote
- **fail** `tasks[0].results[32].effect:effect_value` number_not_in_quote: effect_value = 0.738 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.85 does not appear in its quote
- **fail** `tasks[1].results[2].stats:mean` number_not_in_quote: mean = 63.34 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[9].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[11].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[13].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[15].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[17].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[19].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[21].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[23].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[25].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[27].stats:mean` number_not_in_quote: mean = -0.42 does not appear in its quote
- **fail** `tasks[1].results[29].stats:mean` number_not_in_quote: mean = -0.38 does not appear in its quote
- **fail** `tasks[1].results[30].effect:effect_value` number_not_in_quote: effect_value = 0.187 does not appear in its quote
- **fail** `tasks[1].results[31].stats:mean` number_not_in_quote: mean = -0.22 does not appear in its quote
- **fail** `tasks[1].results[32].effect:effect_value` number_not_in_quote: effect_value = 0.068 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 0.87 does not appear in its quote
- **fail** `tasks[2].results[2].stats:mean` number_not_in_quote: mean = 68.48 does not appear in its quote
- **fail** `tasks[2].results[3].effect:effect_value` number_not_in_quote: effect_value = -14.45 does not appear in its quote
- **fail** `tasks[2].results[4].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[8].effect:effect_value` number_not_in_quote: effect_value = 0.26 does not appear in its quote
- **fail** `tasks[2].results[9].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[10].effect:effect_value` number_not_in_quote: effect_value = 0.091 does not appear in its quote
- **fail** `tasks[2].results[11].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[12].effect:effect_value` number_not_in_quote: effect_value = 0.052 does not appear in its quote
- **fail** `tasks[2].results[13].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[14].effect:effect_value` number_not_in_quote: effect_value = 0.175 does not appear in its quote
- **fail** `tasks[2].results[15].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[16].effect:effect_value` number_not_in_quote: effect_value = 0.128 does not appear in its quote
- **fail** `tasks[2].results[17].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[18].effect:effect_value` number_not_in_quote: effect_value = 0.195 does not appear in its quote
- **fail** `tasks[2].results[19].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[20].effect:effect_value` number_not_in_quote: effect_value = 0.214 does not appear in its quote
- **fail** `tasks[2].results[21].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[22].effect:effect_value` number_not_in_quote: effect_value = -0.087 does not appear in its quote
- **fail** `tasks[2].results[23].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[24].effect:effect_value` number_not_in_quote: effect_value = 0.193 does not appear in its quote
- **fail** `tasks[2].results[25].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[27].stats:mean` number_not_in_quote: mean = -0.38 does not appear in its quote
- **fail** `tasks[3].results[0].stats:mean` number_not_in_quote: mean = 0.88 does not appear in its quote
- **fail** `tasks[4].results[0].stats:mean` number_not_in_quote: mean = 0.83 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[2].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[3].arms` n_arm_exceeds_sample: sum of n_arm 986 exceeds sample_size 487
- **fail** `tasks[4].arms` n_arm_exceeds_sample: sum of n_arm 986 exceeds sample_size 487
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 369 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 303 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 2.521 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 331 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0809 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 331 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.0833 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.048 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.072 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.059 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.061 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 369 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 327 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 2.407 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 357 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.0437 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 357 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = 0.0439 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:se` number_on_page_not_in_quote: se = 0.048 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- …
