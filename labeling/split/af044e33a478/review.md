# Split extraction, a trial — AI Can Help Workers Gain New Technical Capabilities Without Gaining Knowledge (af044e33a478)

Four passes run 2026-11-17 04:57 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 133,813 input and 139,987 output tokens, about $1.95. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Coding task | Workers were required to write and submit Python code to clean and answer questions about two datasets. A post-experiment knowledge test and forecasting of AI capabilities were also administered but are excluded from outcomes. | Consultants at a global management consulting firm (BCG) | p. 4 ✓ “The first task was a coding task testing workers’ ability to write code in Python. Workers were required to write and submit Python code to clean and answer questions about two datasets.” |
| T2 | Statistical understanding task | Workers were guided through a series of potential GenAI outputs to create a model that predicted whether a couple would take out a mortgage based on historical data. A post-experiment test was also administered. | Consultants at a global management consulting firm (BCG) | p. 5 ✓ “The second task measured statistical understanding, the ability to fact-check GenAI’s statistical analysis recommendations, and the ability to interpret the output of machine learning models.” |
| T3 | Prediction task | A prediction task, which required workers to create a predictive model using historical data on international football games to develop an investment strategy. A post-experiment test was also administered. | Consultants at a global management consulting firm (BCG) | p. 5 ✓ “The third task was a prediction task, which required workers to create a predictive model using historical data on international football games to develop an investment strategy.” |
| T4 | Experiment participation and general task completion | Overall flow of participants completing the registration survey, beginning the experiment, and completing their randomly assigned first and second tasks. | Consultants at a global management consulting firm (BCG) | p. 4 ✓ “The initial sample of 986 workers was split equally into treatment and control groups, of which 573 workers began the survey.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4 | yes | placebo_tool | Control | training on leveraging Google and commonly used websites such as Stack Overflow and Khan Academy | nontechnical knowledge workers (consultants) | 493 | p. 6 ✓ “Total workers allocated 983 493 493” | p. 4 ✓ “the control group received training on leveraging Google and commonly used websites such as Stack Overflow and Khan Academy.” |
| T1 | T1, T2, T3, T4 |  |  | Treatment | access to and training in ChatGPT, specifically GPT-4 | nontechnical knowledge workers (consultants) | 493 | p. 6 ✓ “Total workers allocated 983 493 493” | p. 4 ✓ “The treatment group received training on ChatGPT prompting for technical problems... Treated workers have access to ChatGPT’s latest model, GPT-4” |
| C2 | T1, T2, T3 | yes | expert_benchmark | Data Scientists | completed the tasks used in the experiment without using AI | BCG data scientists | 44 | p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark” | p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark for the “typical performance of a data scientist.”” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_1 | Completed coding task | probability | up | performance | completion_share | productivity_time | worker | Whether the worker submitted an answer for the coding task. | p. 23 ✓ “Table B4 Effects of AI to whether or not they submit any answer on each task” |
| out_2 | Mins on Coding | minutes | down | performance | duration | productivity_time | worker | Time taken by the worker to complete the coding task. | p. 24 ✓ “Table B6 Effects of AI on number of minutes to complete each task” |
| out_3 | Coding Task Score | percentage of correct steps relative to data scientists | up | performance | rating | productivity_quality | output | Graded against a 10-step rubric verified by data scientists, assessing percentage of correct steps taken. | p. 8 ✓ “The first outcome is the percentage of correct steps they take in answering the coding question.” |
| out_4 | Data Cleaning Score | binary grade | up | performance | rating | productivity_quality | output | Whether or not the worker correctly cleaned the data. | p. 37 ✓ “The first outcome is whether or not the worker correctly cleaned the data.” |
| out_5 | Data Correct Score | binary grade | up | performance | rating | productivity_quality | output | Whether or not they correctly handle nulls and duplicates. | p. 37 ✓ “The second outcome is whether or not they correctly handle nulls and duplicates.” |
| out_6 | Merge & Filter Score | binary grade | up | performance | rating | productivity_quality | output | Whether or not they correctly merge and then filter a dataset. | p. 37 ✓ “The third outcome is whether or not they correctly merge and then filter a dataset.” |
| out_7 | Completed statistics task | probability | up | performance | completion_share | productivity_time | worker | Whether the worker submitted an answer for the statistics task. | p. 23 ✓ “Table B4 Effects of AI to whether or not they submit any answer on each task” |
| out_8 | Mins on Stats | minutes | down | performance | duration | productivity_time | worker | Time taken by the worker to complete the statistics task. | p. 24 ✓ “Table B6 Effects of AI on number of minutes to complete each task” |
| out_9 | Stats Task Score | points divided by total possible points | up | performance | rating | productivity_quality | output | Sum of the worker's scores on each statistics question, divided by total possible points. | p. 8 ✓ “The second outcome is the sum of the workers’ scores on each statistics question, divided by the total number of possible points.” |
| out_10 | Identifying Errors score | score | up | performance | rating | productivity_quality | output | Workers' score on a problem where they must identify errors in statistical reasoning. | p. 39 ✓ “The first outcome is the workers’ score on a problem where they must identify errors in statistical reasoning.” |
| out_11 | Visual ML Questions score | score | up | performance | rating | productivity_quality | output | Score on questions where they look at data plotted and decide what types of classifier to use on it. | p. 39 ✓ “The second outcome is their score on questions where they look at data plotted and decide what types of classifier to use on it.” |
| out_12 | Probability Questions score | score | up | performance | rating | productivity_quality | output | Score on probability questions. | p. 39 ✓ “The third outcome is their score on probability questions.” |
| out_13 | Completed prediction task | probability | up | performance | completion_share | productivity_time | worker | Whether the worker submitted an answer for the prediction task. | p. 23 ✓ “Table B4 Effects of AI to whether or not they submit any answer on each task” |
| out_14 | Mins on Prediction | minutes | down | performance | duration | productivity_time | worker | Time taken by the worker to complete the prediction task. | p. 24 ✓ “Table B6 Effects of AI on number of minutes to complete each task” |
| out_15 | Prediction Task Score | mean absolute error multiplied by -1 | up | performance | rating | productivity_quality | output | Minimum absolute error between worker's output vector and data scientists' benchmarks, multiplied by -1. | p. 23 ✓ “The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error from the correct answer.” |
| out_16 | Process Score | percentage of correct steps | up | performance | rating | productivity_quality | output | Percentage of correct steps taken by the worker on the prediction task. | p. 39 ✓ “The second outcome is the percentage of “correct” steps they took.” |
| out_17 | Began survey | probability | up | behaviour |  | productivity_time | worker | Whether the allocated worker began the survey. | p. 6 ✓ “The complete allocated sample is described in the first line, with each following line defined cumulatively.” |
| out_18 | Completed first task | probability | up | performance | completion_share | productivity_time | worker | Whether the worker completed their first assigned task. | p. 24 ✓ “Table B5 Effects of AI to whether or not they get submit any answer on each task” |
| out_19 | Completed second task | probability | up | performance | completion_share | productivity_time | worker | Whether the worker completed their second assigned task. | p. 24 ✓ “Table B5 Effects of AI to whether or not they get submit any answer on each task” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T1 | T1 vs C | out_1 | full sample |  | ai_vs_no_ai |  | Table 1, Table B4 | In Coding task, Treatment versus Control on Completed coding task, for full sample | p. 6 ✓ “Table 1 Building the experimental sample” |
| est_2 | T1 | T1 vs C | out_2 | full sample |  | ai_vs_no_ai |  | Table B6 | In Coding task, Treatment versus Control on Mins on Coding, for full sample | p. 24 ✓ “Table B6 Effects of AI on number of minutes to complete each task” |
| est_3 | T1 | T1 vs C | out_3 | full sample |  | ai_vs_no_ai |  | Table B3, Table B15, Table B16, Figure 1 | In Coding task, Treatment versus Control on Coding Task Score, for full sample | p. 23 ✓ “Table B3 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_4 | T1 | T1 vs C2 | out_3 | full sample |  | vs_benchmark |  | Table B9, Figure 1 | In Coding task, Treatment versus Data Scientists on Coding Task Score, for full sample | p. 27 ✓ “Table B9 Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| est_5 | T1 | C vs C2 | out_3 | full sample |  | vs_benchmark |  | Table B9, Figure 1 | In Coding task, Control versus Data Scientists on Coding Task Score, for full sample | p. 27 ✓ “Table B9 Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| est_6 | T1 | T1 vs C | out_3 | Never coded |  | ai_vs_no_ai |  | Figure 2 | In Coding task, Treatment versus Control on Coding Task Score, for Never coded | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_7 | T1 | T1 vs C2 | out_3 | Never coded |  | vs_benchmark |  | Figure 2 | In Coding task, Treatment versus Data Scientists on Coding Task Score, for Never coded | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_8 | T1 | C vs C2 | out_3 | Never coded |  | vs_benchmark |  | Figure 2 | In Coding task, Control versus Data Scientists on Coding Task Score, for Never coded | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_9 | T1 | T1 vs C | out_3 | Basic coding |  | ai_vs_no_ai |  | Figure 2 | In Coding task, Treatment versus Control on Coding Task Score, for Basic coding | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_10 | T1 | T1 vs C2 | out_3 | Basic coding |  | vs_benchmark |  | Figure 2 | In Coding task, Treatment versus Data Scientists on Coding Task Score, for Basic coding | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_11 | T1 | C vs C2 | out_3 | Basic coding |  | vs_benchmark |  | Figure 2 | In Coding task, Control versus Data Scientists on Coding Task Score, for Basic coding | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_12 | T1 | T1 vs C | out_3 | Competent coder |  | ai_vs_no_ai |  | Figure 2 | In Coding task, Treatment versus Control on Coding Task Score, for Competent coder | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_13 | T1 | T1 vs C2 | out_3 | Competent coder |  | vs_benchmark |  | Figure 2 | In Coding task, Treatment versus Data Scientists on Coding Task Score, for Competent coder | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_14 | T1 | C vs C2 | out_3 | Competent coder |  | vs_benchmark |  | Figure 2 | In Coding task, Control versus Data Scientists on Coding Task Score, for Competent coder | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_15 | T1 | T1 vs C | out_3 | Basic coding vs Never coded |  | interaction |  | Table B11, Table B16 | In Coding task, Treatment versus Control on Coding Task Score, for Basic coding vs Never coded | p. 29 ✓ “Table B11 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_16 | T1 | T1 vs C | out_3 | Competent coder vs Never coded |  | interaction |  | Table B11, Table B16 | In Coding task, Treatment versus Control on Coding Task Score, for Competent coder vs Never coded | p. 29 ✓ “Table B11 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_17 | T1 | T1 vs C | out_3 | Knowledge of GPT’s strengths vs lacking |  | interaction |  | Table B12 | In Coding task, Treatment versus Control on Coding Task Score, for Knowledge of GPT’s strengths vs lacking | p. 30 ✓ “Table B12 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_18 | T1 | T1 vs C | out_3 | Overconfident vs not overconfident |  | interaction |  | Table B13 | In Coding task, Treatment versus Control on Coding Task Score, for Overconfident vs not overconfident | p. 31 ✓ “Table B13 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_19 | T1 | T1 vs C | out_3 | Quant Degree vs non-Quant Degree |  | interaction |  | Table B14 | In Coding task, Treatment versus Control on Coding Task Score, for Quant Degree vs non-Quant Degree | p. 32 ✓ “Table B14 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_20 | T1 | T1 vs C | out_4 | full sample |  | ai_vs_no_ai |  | Table B19, Figure B3 | In Coding task, Treatment versus Control on Data Cleaning Score, for full sample | p. 37 ✓ “Table B19 Effect of AI treatment on workers’ coding performance, relative to data scientists” |
| est_21 | T1 | T1 vs C2 | out_4 | full sample |  | vs_benchmark |  | Figure B3 | In Coding task, Treatment versus Data Scientists on Data Cleaning Score, for full sample | p. 38 ✓ “Fig. B3 Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| est_22 | T1 | C vs C2 | out_4 | full sample |  | vs_benchmark |  | Figure B3 | In Coding task, Control versus Data Scientists on Data Cleaning Score, for full sample | p. 38 ✓ “Fig. B3 Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| est_23 | T1 | T1 vs C | out_5 | full sample |  | ai_vs_no_ai |  | Table B19, Figure B3 | In Coding task, Treatment versus Control on Data Correct Score, for full sample | p. 37 ✓ “Table B19 Effect of AI treatment on workers’ coding performance, relative to data scientists” |
| est_24 | T1 | T1 vs C2 | out_5 | full sample |  | vs_benchmark |  | Figure B3 | In Coding task, Treatment versus Data Scientists on Data Correct Score, for full sample | p. 38 ✓ “Fig. B3 Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| est_25 | T1 | C vs C2 | out_5 | full sample |  | vs_benchmark |  | Figure B3 | In Coding task, Control versus Data Scientists on Data Correct Score, for full sample | p. 38 ✓ “Fig. B3 Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| est_26 | T1 | T1 vs C | out_6 | full sample |  | ai_vs_no_ai |  | Table B19, Figure B3 | In Coding task, Treatment versus Control on Merge & Filter Score, for full sample | p. 37 ✓ “Table B19 Effect of AI treatment on workers’ coding performance, relative to data scientists” |
| est_27 | T1 | T1 vs C2 | out_6 | full sample |  | vs_benchmark |  | Figure B3 | In Coding task, Treatment versus Data Scientists on Merge & Filter Score, for full sample | p. 38 ✓ “Fig. B3 Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| est_28 | T1 | C vs C2 | out_6 | full sample |  | vs_benchmark |  | Figure B3 | In Coding task, Control versus Data Scientists on Merge & Filter Score, for full sample | p. 38 ✓ “Fig. B3 Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| est_29 | T2 | T1 vs C | out_7 | full sample |  | ai_vs_no_ai |  | Table 1, Table B4 | In Statistical understanding task, Treatment versus Control on Completed statistics task, for full sample | p. 6 ✓ “Table 1 Building the experimental sample” |
| est_30 | T2 | T1 vs C | out_8 | full sample |  | ai_vs_no_ai |  | Table B6 | In Statistical understanding task, Treatment versus Control on Mins on Stats, for full sample | p. 24 ✓ “Table B6 Effects of AI on number of minutes to complete each task” |
| est_31 | T2 | T1 vs C | out_9 | full sample |  | ai_vs_no_ai |  | Table B3, Table B15, Table B17, Figure 1 | In Statistical understanding task, Treatment versus Control on Stats Task Score, for full sample | p. 23 ✓ “Table B3 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_32 | T2 | T1 vs C2 | out_9 | full sample |  | vs_benchmark |  | Table B9, Figure 1 | In Statistical understanding task, Treatment versus Data Scientists on Stats Task Score, for full sample | p. 27 ✓ “Table B9 Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| est_33 | T2 | C vs C2 | out_9 | full sample |  | vs_benchmark |  | Table B9, Figure 1 | In Statistical understanding task, Control versus Data Scientists on Stats Task Score, for full sample | p. 27 ✓ “Table B9 Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| est_34 | T2 | T1 vs C | out_9 | Never coded |  | ai_vs_no_ai |  | Figure 2 | In Statistical understanding task, Treatment versus Control on Stats Task Score, for Never coded | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_35 | T2 | T1 vs C2 | out_9 | Never coded |  | vs_benchmark |  | Figure 2 | In Statistical understanding task, Treatment versus Data Scientists on Stats Task Score, for Never coded | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_36 | T2 | C vs C2 | out_9 | Never coded |  | vs_benchmark |  | Figure 2 | In Statistical understanding task, Control versus Data Scientists on Stats Task Score, for Never coded | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_37 | T2 | T1 vs C | out_9 | Basic coding |  | ai_vs_no_ai |  | Figure 2 | In Statistical understanding task, Treatment versus Control on Stats Task Score, for Basic coding | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_38 | T2 | T1 vs C2 | out_9 | Basic coding |  | vs_benchmark |  | Figure 2 | In Statistical understanding task, Treatment versus Data Scientists on Stats Task Score, for Basic coding | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_39 | T2 | C vs C2 | out_9 | Basic coding |  | vs_benchmark |  | Figure 2 | In Statistical understanding task, Control versus Data Scientists on Stats Task Score, for Basic coding | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_40 | T2 | T1 vs C | out_9 | Competent coder |  | ai_vs_no_ai |  | Figure 2 | In Statistical understanding task, Treatment versus Control on Stats Task Score, for Competent coder | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_41 | T2 | T1 vs C2 | out_9 | Competent coder |  | vs_benchmark |  | Figure 2 | In Statistical understanding task, Treatment versus Data Scientists on Stats Task Score, for Competent coder | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_42 | T2 | C vs C2 | out_9 | Competent coder |  | vs_benchmark |  | Figure 2 | In Statistical understanding task, Control versus Data Scientists on Stats Task Score, for Competent coder | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_43 | T2 | T1 vs C | out_9 | Basic coding vs Never coded |  | interaction |  | Table B11, Table B17 | In Statistical understanding task, Treatment versus Control on Stats Task Score, for Basic coding vs Never coded | p. 29 ✓ “Table B11 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_44 | T2 | T1 vs C | out_9 | Competent coder vs Never coded |  | interaction |  | Table B11, Table B17 | In Statistical understanding task, Treatment versus Control on Stats Task Score, for Competent coder vs Never coded | p. 29 ✓ “Table B11 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_45 | T2 | T1 vs C | out_9 | Knowledge of GPT’s strengths vs lacking |  | interaction |  | Table B12 | In Statistical understanding task, Treatment versus Control on Stats Task Score, for Knowledge of GPT’s strengths vs lacking | p. 30 ✓ “Table B12 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_46 | T2 | T1 vs C | out_9 | Overconfident vs not overconfident |  | interaction |  | Table B13 | In Statistical understanding task, Treatment versus Control on Stats Task Score, for Overconfident vs not overconfident | p. 31 ✓ “Table B13 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_47 | T2 | T1 vs C | out_9 | Quant Degree vs non-Quant Degree |  | interaction |  | Table B14 | In Statistical understanding task, Treatment versus Control on Stats Task Score, for Quant Degree vs non-Quant Degree | p. 32 ✓ “Table B14 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_48 | T2 | T1 vs C | out_10 | full sample |  | ai_vs_no_ai |  | Table B20, Figure B4 | In Statistical understanding task, Treatment versus Control on Identifying Errors score, for full sample | p. 39 ✓ “Table B20 Effect of AI treatment on workers’ statistics performance, relative to data scientists” |
| est_49 | T2 | T1 vs C2 | out_10 | full sample |  | vs_benchmark |  | Figure B4 | In Statistical understanding task, Treatment versus Data Scientists on Identifying Errors score, for full sample | p. 40 ✓ “Fig. B4 Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| est_50 | T2 | C vs C2 | out_10 | full sample |  | vs_benchmark |  | Figure B4 | In Statistical understanding task, Control versus Data Scientists on Identifying Errors score, for full sample | p. 40 ✓ “Fig. B4 Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| est_51 | T2 | T1 vs C | out_11 | full sample |  | ai_vs_no_ai |  | Table B20, Figure B4 | In Statistical understanding task, Treatment versus Control on Visual ML Questions score, for full sample | p. 39 ✓ “Table B20 Effect of AI treatment on workers’ statistics performance, relative to data scientists” |
| est_52 | T2 | T1 vs C2 | out_11 | full sample |  | vs_benchmark |  | Figure B4 | In Statistical understanding task, Treatment versus Data Scientists on Visual ML Questions score, for full sample | p. 40 ✓ “Fig. B4 Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| est_53 | T2 | C vs C2 | out_11 | full sample |  | vs_benchmark |  | Figure B4 | In Statistical understanding task, Control versus Data Scientists on Visual ML Questions score, for full sample | p. 40 ✓ “Fig. B4 Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| est_54 | T2 | T1 vs C | out_12 | full sample |  | ai_vs_no_ai |  | Table B20, Figure B4 | In Statistical understanding task, Treatment versus Control on Probability Questions score, for full sample | p. 39 ✓ “Table B20 Effect of AI treatment on workers’ statistics performance, relative to data scientists” |
| est_55 | T2 | T1 vs C2 | out_12 | full sample |  | vs_benchmark |  | Figure B4 | In Statistical understanding task, Treatment versus Data Scientists on Probability Questions score, for full sample | p. 40 ✓ “Fig. B4 Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| est_56 | T2 | C vs C2 | out_12 | full sample |  | vs_benchmark |  | Figure B4 | In Statistical understanding task, Control versus Data Scientists on Probability Questions score, for full sample | p. 40 ✓ “Fig. B4 Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| est_57 | T3 | T1 vs C | out_13 | full sample |  | ai_vs_no_ai |  | Table 1, Table B4 | In Prediction task, Treatment versus Control on Completed prediction task, for full sample | p. 6 ✓ “Table 1 Building the experimental sample” |
| est_58 | T3 | T1 vs C | out_14 | full sample |  | ai_vs_no_ai |  | Table B6 | In Prediction task, Treatment versus Control on Mins on Prediction, for full sample | p. 24 ✓ “Table B6 Effects of AI on number of minutes to complete each task” |
| est_59 | T3 | T1 vs C | out_15 | full sample |  | ai_vs_no_ai |  | Table B3, Table B15, Table B18, Figure 1, Table B21 | In Prediction task, Treatment versus Control on Prediction Task Score, for full sample | p. 23 ✓ “Table B3 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_60 | T3 | T1 vs C2 | out_15 | full sample |  | vs_benchmark |  | Table B9, Figure 1, Figure B5 | In Prediction task, Treatment versus Data Scientists on Prediction Task Score, for full sample | p. 27 ✓ “Table B9 Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| est_61 | T3 | C vs C2 | out_15 | full sample |  | vs_benchmark |  | Table B9, Figure 1, Figure B5 | In Prediction task, Control versus Data Scientists on Prediction Task Score, for full sample | p. 27 ✓ “Table B9 Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| est_62 | T3 | T1 vs C | out_15 | Never coded |  | ai_vs_no_ai |  | Figure 2 | In Prediction task, Treatment versus Control on Prediction Task Score, for Never coded | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_63 | T3 | T1 vs C2 | out_15 | Never coded |  | vs_benchmark |  | Figure 2 | In Prediction task, Treatment versus Data Scientists on Prediction Task Score, for Never coded | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_64 | T3 | C vs C2 | out_15 | Never coded |  | vs_benchmark |  | Figure 2 | In Prediction task, Control versus Data Scientists on Prediction Task Score, for Never coded | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_65 | T3 | T1 vs C | out_15 | Basic coding |  | ai_vs_no_ai |  | Figure 2 | In Prediction task, Treatment versus Control on Prediction Task Score, for Basic coding | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_66 | T3 | T1 vs C2 | out_15 | Basic coding |  | vs_benchmark |  | Figure 2 | In Prediction task, Treatment versus Data Scientists on Prediction Task Score, for Basic coding | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_67 | T3 | C vs C2 | out_15 | Basic coding |  | vs_benchmark |  | Figure 2 | In Prediction task, Control versus Data Scientists on Prediction Task Score, for Basic coding | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_68 | T3 | T1 vs C | out_15 | Competent coder |  | ai_vs_no_ai |  | Figure 2 | In Prediction task, Treatment versus Control on Prediction Task Score, for Competent coder | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_69 | T3 | T1 vs C2 | out_15 | Competent coder |  | vs_benchmark |  | Figure 2 | In Prediction task, Treatment versus Data Scientists on Prediction Task Score, for Competent coder | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_70 | T3 | C vs C2 | out_15 | Competent coder |  | vs_benchmark |  | Figure 2 | In Prediction task, Control versus Data Scientists on Prediction Task Score, for Competent coder | p. 9 ✓ “Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| est_71 | T3 | T1 vs C | out_15 | Basic coding vs Never coded |  | interaction |  | Table B11, Table B18 | In Prediction task, Treatment versus Control on Prediction Task Score, for Basic coding vs Never coded | p. 29 ✓ “Table B11 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_72 | T3 | T1 vs C | out_15 | Competent coder vs Never coded |  | interaction |  | Table B11, Table B18 | In Prediction task, Treatment versus Control on Prediction Task Score, for Competent coder vs Never coded | p. 29 ✓ “Table B11 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_73 | T3 | T1 vs C | out_15 | Knowledge of GPT’s strengths vs lacking |  | interaction |  | Table B12 | In Prediction task, Treatment versus Control on Prediction Task Score, for Knowledge of GPT’s strengths vs lacking | p. 30 ✓ “Table B12 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_74 | T3 | T1 vs C | out_15 | Overconfident vs not overconfident |  | interaction |  | Table B13 | In Prediction task, Treatment versus Control on Prediction Task Score, for Overconfident vs not overconfident | p. 31 ✓ “Table B13 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_75 | T3 | T1 vs C | out_15 | Quant Degree vs non-Quant Degree |  | interaction |  | Table B14 | In Prediction task, Treatment versus Control on Prediction Task Score, for Quant Degree vs non-Quant Degree | p. 32 ✓ “Table B14 Effects of AI to workers performance on data science tasks, relative to data scientists” |
| est_76 | T3 | T1 vs C | out_16 | full sample |  | ai_vs_no_ai |  | Table B21, Figure B5 | In Prediction task, Treatment versus Control on Process Score, for full sample | p. 39 ✓ “Table B21 Effect of AI treatment on workers’ prediction scores, relative to data scientists” |
| est_77 | T3 | T1 vs C2 | out_16 | full sample |  | vs_benchmark |  | Figure B5 | In Prediction task, Treatment versus Data Scientists on Process Score, for full sample | p. 41 ✓ “Fig. B5 Effect of AI treatment on workers’ prediction performance relative to that of data scientists” |
| est_78 | T3 | C vs C2 | out_16 | full sample |  | vs_benchmark |  | Figure B5 | In Prediction task, Control versus Data Scientists on Process Score, for full sample | p. 41 ✓ “Fig. B5 Effect of AI treatment on workers’ prediction performance relative to that of data scientists” |
| est_79 | T4 | T1 vs C | out_17 | full sample |  | ai_vs_no_ai |  | Table 1, Table B1 | In Experiment participation and general task completion, Treatment versus Control on Began survey, for full sample | p. 6 ✓ “Table 1 Building the experimental sample” |
| est_80 | T4 | T1 vs C | out_18 | full sample |  | ai_vs_no_ai |  | Table 1, Table B1, Table B5 | In Experiment participation and general task completion, Treatment versus Control on Completed first task, for full sample | p. 24 ✓ “Table B5 Effects of AI to whether or not they get submit any answer on each task” |
| est_81 | T4 | T1 vs C | out_19 | full sample |  | ai_vs_no_ai |  | Table 1, Table B1, Table B5 | In Experiment participation and general task completion, Treatment versus Control on Completed second task, for full sample | p. 24 ✓ “Table B5 Effects of AI to whether or not they get submit any answer on each task” |

## b. The exhibits as printed

### Table 1 (p. 6) — Table 1 Building the experimental sample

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
|  |  |  |  |  |
|---|---|---|---|---|
| ,→ completed coding task | 300 | 167 | 133 | 0.01 |
| ,→ completed statistics task | 329 | 175 | 154 | 0.10 |
| ,→ completed predictions task | 298 | 162 | 136 | 0.04 |

*Notes:* Notes: This table reports the means and standard errors of various pretreatment covariates for the treatment and control groups. The first panel describes the flow of the sample from the allocation to the sample we use for our main experimental analysis. The complete allocated sample is described in the first line, with each following line defined cumulatively. Each worker was assigned two tasks, and the following lines compare the number of workers who submitted any work for each of the tasks. Those who completed both tasks made up the main experimental sample. The second panel provides the sample size for each treatment group and each task and shows treatment effects on whether or not workers completed each task.

### Table B1 (p. 21) — Table B1 Comparison of worker covariates by treatment assignment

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
|  | Treatment mean: ¯XT RT | Control mean: ¯XCT L | P-value |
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

### Table B2 (p. 22) — Table B2 Comparing those who submit something for both tasks (primary analysis sample) to attritors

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

### Table B3 (p. 23) — Table B3 Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 16/16 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.490 ∗∗∗ | 0.201∗∗∗ | 0.172∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.036) | (0.026) | (0.042) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.360 | 0.151 | 0.056 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error from the correct answer. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B4 (p. 23) — Table B4 Effects of AI to whether or not they submit any answer on each task

Cells found on the page: 16/16 (table_cells).

|  | Stats Submitted (1) | Prediction Submitted (2) | Coding Submitted (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.062 ∗ | 0.018 | 0.069 ∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.033) | (0.035) | (0.040) |
| Mean Y in Control Group | 0.85 | 0.87 | 0.78 |
| Observations | 369 | 364 | 369 |
| R2 | 0.024 | 0.006 | 0.015 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants submitting any answer to each question. Text of problems can be found in Appendix Section A.

### Table B5 (p. 24) — Table B5 Effects of AI to whether or not they get submit any answer on each task

Cells found on the page: 11/11 (table_cells).

|  | Task 1 Submitted (1) | Task 2 Submitted (2) |
|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.026 | 0.043 |
| GenAI Treatment Assigned (Trt) (SE) | (0.026) | (0.030) |
| Mean Y in Control Group | 0.88 | 0.83 |
| Observations | 573 | 573 |
| R2 | 0.014 | 0.016 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants submitting any answer to each question. Text of problems can be found in Appendix Section A.

### Table B6 (p. 24) — Table B6 Effects of AI on number of minutes to complete each task

Cells found on the page: 16/16 (table_cells).

|  | Mins on Stats (1) | Mins on Prediction (2) | Mins on Coding (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 2.312 | −14.450∗∗∗ | −8.884∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (2.407) | (2.946) | (2.521) |
| Mean Y in Control Group | 63.34 | 68.48 | 78.48 |
| Observations | 327 | 318 | 303 |
| R2 | 0.021 | 0.094 | 0.058 |

*Notes:* Notes: This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion. The outcome in Column (1) is the number of minutes they spent on the Statistics task. The outcome in Column (2) is the number of minutes spent on the Problem Solving and Prediction task. And the outcome in Column (3) is the number of minutes spent on the Coding task. Consultants were randomly assigned two of the three tasks, and given 90 minutes maximum to complete each.

### Table B7 (p. 25) — Table B7 Effects of AI treatment to post experiment data science knowledge without use of AI

Cells found on the page: 26/26 (table_cells).

|  | Data science or coding question (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.001 | 0.025 | 0.049 ∗ | −0.004 | −0.075∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.039) | (0.027) | (0.027) | (0.052) | (0.040) |
| Mean Y in Control Group | 0.35 | 0.91 | 0.73 | 0.80 | 0.78 |
| Observations | 573 | 399 | 418 | 253 | 408 |
| R2 | 0.016 | 0.017 | 0.014 | 0.018 | 0.050 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment. Text of questions can be found in the Online Appendix.

### Table B8 (p. 26) — Table B8 Effects of AI treatment to post experiment questions about GPT-4’s capabilities

Cells found on the page: 36/36 (table_cells).

|  | “Can GPT-4 answer [this question] correctly?” (1) | (2) | (3) | (4) | (5) | (6) | (7) |
|---|---|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 1.424 | 6.070 ∗∗ | 5.574∗∗ | 6.293∗∗∗ | 0.287 | 9.653 ∗∗∗ | 5.370∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (2.001) | (2.352) | (2.427) | (2.286) | (2.348) | (2.480) | (2.576) |
| Mean Y in Control Group | 75.82 | 73.66 | 74.75 | 69.08 | 77.93 | 67.14 | 64.93 |
| Observations | 454 | 475 | 473 | 464 | 465 | 431 | 451 |
| R2 | 0.043 | 0.023 | 0.028 | 0.026 | 0.005 | 0.086 | 0.013 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment. For each question, the consultant gave a percentage confidence in GPT-4’s ability to answer the question correctly. The question in Columns 1 and 4, and 5 GPT-4 usually get correct. Questions 2,3,6 and7, GPT-4 almost never get correct. Text of questions can be found in the Online Appendix.

### Table B9 (p. 27) — Table B9 Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’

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

### Table B10 (p. 28) — Table B10 Effects of AI treatment to post experiment data science knowledge without use of AI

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
| Assigned Prediction Task |  |  | −0.012 | 0.037 | 0.142 ∗∗ |
| Assigned Prediction Task (SE) |  |  | (0.039) | (0.074) | (0.062) |
| Assigned Prediction Task x Trt |  |  | 0.090 ∗ | −0.152 | −0.207∗∗ |
| Assigned Prediction Task x Trt (SE) |  |  | (0.055) | (0.101) | (0.086) |
| Constant | 0.434 ∗∗∗ | 0.905∗∗∗ | 0.736∗∗∗ | 0.780∗∗∗ | 0.684∗∗∗ |
| Constant (SE) | (0.052) | (0.037) | (0.030) | (0.059) | (0.054) |
| Observations | 505 | 399 | 418 | 253 | 408 |
| R2 | 0.001 | 0.003 | 0.018 | 0.011 | 0.025 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to answer data science and coding questions, after the conclusion of the experiment. The first problem is about coding, the second is about statistics, and the final three are about machine learning and prediction. For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic. Text of questions can be found in the Online Appendix. Standard errors are huber white robust.

### Table B11 (p. 29) — Table B11 Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 40/40 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.547 ∗∗∗ | 0.311∗∗∗ | 0.091 |
| GenAI Treatment Assigned (Trt) (SE) | (0.052) | (0.048) | (0.087) |
| Coding basics | 0.071 ∗ | 0.095∗∗ | 0.002 |
| Coding basics (SE) | (0.043) | (0.042) | (0.082) |
| Competent coder | 0.151 ∗∗∗ | 0.238∗∗∗ | −0.037 |
| Competent coder (SE) | (0.049) | (0.041) | (0.092) |
| Coding basics x Trt | −0.131 | −0.143∗∗ | 0.052 |
| Coding basics x Trt (SE) | (0.080) | (0.063) | (0.109) |
| Competent coder x Trt | −0.038 | −0.154∗∗ | 0.175 |
| Competent coder x Trt (SE) | (0.085) | (0.062) | (0.112) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.387 | 0.243 | 0.070 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. The omitted variable is “No prior coding experience.” Workers who report having basic coding ability are classified as “Coding basics” and those who report knowing how to code are classifed as “competent coders.” Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is 1- their mean absolute error. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B12 (p. 30) — Table B12 Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 28/28 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.503 ∗∗∗ | 0.183∗∗∗ | 0.128∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.030) | (0.047) |
| Knowledge of GPT’s strengths | 0.017 | 0.003 | −0.128 |
| Knowledge of GPT’s strengths (SE) | (0.052) | (0.051) | (0.085) |
| Knowledge of GPT’s strengths x Trt | −0.062 | 0.080 | 0.195 ∗∗ |
| Knowledge of GPT’s strengths x Trt (SE) | (0.088) | (0.063) | (0.098) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.361 | 0.160 | 0.069 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1 if the consultant got 4 out of 7, or more of questions correct on the pre-experiment survey asking about their guesses of whether or not GPT-4 can correctly answer a question. The omitted variable is consultants who got fewer tha 4 out of 7 correct. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B13 (p. 31) — Table B13 Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 28/28 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.512 ∗∗∗ | 0.250∗∗∗ | 0.214∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.048) | (0.038) | (0.061) |
| Overconfident | 0.026 | 0.041 | 0.088 |
| Overconfident (SE) | (0.042) | (0.037) | (0.068) |
| Overconfident x Trt | −0.046 | −0.094∗ | −0.087 |
| Overconfident x Trt (SE) | (0.072) | (0.052) | (0.083) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.361 | 0.159 | 0.063 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Overconfident” is 1 if the consultant believed that GPT-4 could correctly answer at least three of the five questions which GPT-4 could not do. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B14 (p. 32) — Table B14 Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 28/28 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.468 ∗∗∗ | 0.184∗∗∗ | 0.193∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.030) | (0.049) |
| Quant Degree | 0.015 | 0.019 | 0.061 |
| Quant Degree (SE) | (0.052) | (0.042) | (0.075) |
| Quant Degree x Trt | 0.090 | 0.089 | −0.070 |
| Quant Degree x Trt (SE) | (0.081) | (0.057) | (0.093) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.367 | 0.167 | 0.059 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Quant Degree” is 1 if the worker reports having any formal degree in Statistics, Economics, Mathematics or Data Science. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B15 (p. 33) — Table B15 Lee Bounds on Treatment Effects for Main Results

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

### Table B16 (p. 34) — Table B16 Effects of AI to workers performance on coding task, relative to data scientists

Cells found on the page: 60/60 (table_cells).

|  | Coding Score (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.490 ∗∗∗ | 0.491∗∗∗ | 0.487∗∗∗ | 0.559∗∗∗ | 0.564∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.038) | (0.038) | (0.038) | (0.069) | (0.069) |
| Coding basics |  | 0.102 | 0.074 |  |  |
| Coding basics (SE) |  | (0.071) | (0.072) |  |  |
| Competent coder |  | 0.179 ∗∗ | 0.129 |  |  |
| Competent coder (SE) |  | (0.072) | (0.080) |  |  |
| Europe |  | 0.053 | 0.072 ∗ | 0.075∗ | 0.088∗∗ |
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

### Table B17 (p. 35) — Table B17 Effects of AI to workers performance on statistics task, relative to data scientists

Cells found on the page: 60/60 (table_cells).

|  | Statistics Score (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.201 ∗∗∗ | 0.201∗∗∗ | 0.206∗∗∗ | 0.308∗∗∗ | 0.309∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.026) | (0.026) | (0.026) | (0.045) | (0.045) |
| Coding basics |  | 0.094 ∗∗ | 0.088∗ |  |  |
| Coding basics (SE) |  | (0.047) | (0.048) |  |  |
| Competent coder |  | 0.234 ∗∗∗ | 0.210∗∗∗ |  |  |
| Competent coder (SE) |  | (0.045) | (0.050) |  |  |
| Europe |  | 0.028 | 0.027 | 0.035 | 0.030 |
| Europe (SE) |  | (0.029) | (0.029) | (0.028) | (0.029) |
| Female |  | −0.033 | −0.010 | −0.014 | −0.011 |
| Female (SE) |  | (0.027) | (0.028) | (0.026) | (0.027) |
| Low tenure |  | 0.036 | 0.051 ∗ | 0.032 | 0.042 |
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
| Some experience with prediction |  |  | 0.121 ∗∗∗ |  | 0.066∗ |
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

### Table B18 (p. 36) — Table B18 Effects of AI to workers performance on a prediction task, relative to data scientists

Cells found on the page: 60/60 (table_cells).

|  | Mean Absolute Error (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.172 ∗∗∗ | 0.182∗∗∗ | 0.168∗∗∗ | 0.103 | 0.086 |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.041) | (0.042) | (0.078) | (0.078) |
| Coding basics |  | 0.014 | 0.043 |  |  |
| Coding basics (SE) |  | (0.073) | (0.076) |  |  |
| Competent coder |  | −0.026 | 0.023 |  |  |
| Competent coder (SE) |  | (0.080) | (0.096) |  |  |
| Europe |  | 0.020 | 0.016 | 0.025 | 0.019 |
| Europe (SE) |  | (0.046) | (0.046) | (0.046) | (0.047) |
| Female |  | 0.023 | 0.011 | 0.028 | 0.008 |
| Female (SE) |  | (0.043) | (0.044) | (0.043) | (0.044) |
| Low tenure |  | −0.008 | −0.026 | −0.011 | −0.028 |
| Low tenure (SE) |  | (0.042) | (0.044) | (0.042) | (0.044) |
| Native English speaker |  | 0.084 ∗ | 0.101∗∗ | 0.088∗ | 0.104∗∗ |
| Native English speaker (SE) |  | (0.047) | (0.049) | (0.047) | (0.049) |
| Masters degree |  |  | 0.088 ∗ |  | 0.101∗∗ |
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
| Competent coder x Trt |  |  |  | 0.173 | 0.176 ∗ |
| Competent coder x Trt (SE) |  |  |  | (0.107) | (0.107) |
| Constant | −0.432∗∗∗ | −0.491∗∗∗ | −0.516∗∗∗ | −0.494∗∗∗ | −0.515∗∗∗ |
| Constant (SE) | (0.030) | (0.055) | (0.087) | (0.077) | (0.098) |
| Observations | 298 | 298 | 298 | 298 | 298 |
| R2 | 0.056 | 0.068 | 0.101 | 0.083 | 0.120 |

*Notes:* Notes: This table analyzes the effect of the treatment on the worker’s score on the prediction problem, -1 times their mean absolute error from the correct answer, where 0 is a perfect score. The first specification is the effect of treatment on their score. The second specification adds controls for gender, office location, native english status, and prior coding ability. The third specification is the same as column (2) but with additional controls for different measures of the workers prior technical experience. The fourth specification is the same as column (2), where the treatment is interacted with the workers prior coding experience. The fifth specification is the same as column (3), where the treatment is interacted with the workers prior coding experience.

### Table B19 (p. 37) — Table B19 Effect of AI treatment on workers’ coding performance, relative to data scientists

Cells found on the page: 16/16 (table_cells).

|  | Data Cleaning (1) | Data Correct (2) | Merge & Filter (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.204 ∗∗∗ | 0.440∗∗∗ | 0.738∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.032) | (0.059) | (0.061) |
| Mean Y in Control Group | -0.26 | -0.64 | -0.82 |
| Observations | 300 | 300 | 300 |
| R2 | 0.129 | 0.172 | 0.343 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants performance on the coding task. The y-axis is the worker’s binary grade on each set of actions in python, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is whether or not the worker correctly cleaned the data. The second outcome is whether or not they correctly handle nulls and duplicates. The third outcome is whether or not they correctly merge and then filter a dataset. The sample includes all experimental participants who submitted something for grading on the prediction task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### Table B20 (p. 39) — Table B20 Effect of AI treatment on workers’ statistics performance, relative to data scientists

Cells found on the page: 16/16 (table_cells).

|  | Identifying Errors (1) | Visual ML Questions (2) | Probability Questions (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.389 ∗∗∗ | 0.187∗∗∗ | 0.068∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.080) | (0.029) | (0.032) |
| Mean Y in Control Group | -0.42 | -0.38 | -0.22 |
| Observations | 333 | 329 | 329 |
| R2 | 0.108 | 0.127 | 0.035 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants grades on each step of the statistics task. Each outcome is the worker’s grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is the workers’ score on a problem where they must identify errors in statistical reasoning. The second outcome is their score on questions where they look at data plotted and decide what types of classifier to use on it. The third outcome is their score on probability questions. The sample includes all experimental participants who submitted something for grading on the statistics task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### Table B21 (p. 39) — Table B21 Effect of AI treatment on workers’ prediction scores, relative to data scientists

Cells found on the page: 11/11 (table_cells).

|  | Mean Absolute Error (1) | Process Score (2) |
|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.182 ∗∗∗ | 0.127∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.045) |
| Mean Y in Control Group | -0.43 | -0.38 |
| Observations | 298 | 281 |
| R2 | 0.068 | 0.036 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants performance on the prediction task. Each outcome is the worker’s grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. The second outcome is the percentage of “correct” steps they took. The sample includes all experimental participants who submitted something for grading on the prediction task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### Figure 1 (p. 8) — Fig. 1 Effect of AI treatment on workers’ ability to solve data science problems

Effect of AI treatment on workers' performance across the 3 tasks.

| label | value |
|---|---|
| x-axis | -1.00 |
| x-axis | -0.75 |
| x-axis | -0.50 |
| x-axis | -0.25 |
| x-axis | 0.00 |

Numbers found on the page: 5/5.

### Figure 2 (p. 9) — Fig. 2 Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience

Effect of treatment on scores on each data science task according to prior coding experience.

| label | value |
|---|---|
| x-axis | -1.0 |
| x-axis | -0.8 |
| x-axis | -0.6 |
| x-axis | -0.4 |
| x-axis | -0.2 |
| x-axis | 0.0 |
| x-axis | 0.2 |

Numbers found on the page: 7/7.

### Figure 3 (p. 10) — Fig. 3 Effects of AI treatment on post-experiment data science knowledge without the use of GenAI

Effect of treatment on workers' ability to correctly answer data science questions after the experiment.

| label | value |
|---|---|
| x-axis | 0.00 |
| x-axis | 0.25 |
| x-axis | 0.50 |
| x-axis | 0.75 |
| x-axis | 1.00 |
| question text | 3 |

Numbers found on the page: 6/6.

### Figure 4 (p. 11) — Fig. 4 Effect of AI treatment on workers’ predictions about the capabilities of ChatGPT

Effect of treatment on workers' confidence in AI's capabilities.

| label | value |
|---|---|
| x-axis | 0 |
| x-axis | 25 |
| x-axis | 50 |
| x-axis | 75 |
| x-axis | 100 |
| prompt text | 7 |
| prompt text | 4 |
| prompt text | 6 |
| prompt text | 5 |
| prompt text | 3 |
| prompt text | 10 |
| prompt text | 2 |
| prompt text | 1 |
| prompt text | 90 |

Numbers found on the page: 14/14.

### Figure A1 (p. 15) — Fig. A1 Overview of the experimental design

Overview of the experimental design (flow diagram without data numbers).

### Figure A2 (p. 19) — Fig. A2 Outcome description and selection for the main analysis

Illustration of the different outcomes for each task and reasoning for selection.

| label | value |
|---|---|
| Correctness score | 0 |
| Correctness score | 1 |
| Correctness score | 5 |
| Process score | 10 |
| Statistical knowledge | 5 |

Numbers found on the page: 5/5.

### Figure B3 (p. 38) — Fig. B3 Effect of AI treatment on workers’ coding performance relative to that of data scientists

Effect of treatment on coding task performance relative to data scientists.

| label | value |
|---|---|
| x-axis | -0.8 |
| x-axis | -0.4 |
| x-axis | 0.0 |

Numbers found on the page: 3/3.

### Figure B4 (p. 40) — Fig. B4 Effect of AI treatment on workers’ statistical performance relative to that of data scientists

Effect of treatment on statistics task performance relative to data scientists.

| label | value |
|---|---|
| x-axis | -0.8 |
| x-axis | -0.4 |
| x-axis | 0.0 |

Numbers found on the page: 3/3.

### Figure B5 (p. 41) — Fig. B5 Effect of AI treatment on workers’ prediction performance relative to that of data scientists

Effect of treatment on prediction task performance relative to data scientists.

| label | value |
|---|---|
| x-axis | -1.00 |
| x-axis | -0.75 |
| x-axis | -0.50 |
| x-axis | -0.25 |
| x-axis | 0.00 |
| x-axis | 0.25 |

Numbers found on the page: 6/6.

### Numbers stated in the text

- p. 2 ✓ “In this paper, we run a randomized controlled trial (RCT) involving 986 consultants at the BCG, a global management consulting firm.” — Sample size
- p. 2 ✓ “For the 487 participants who submitted output for these tasks, we measure the treatment and control group workers’ performance by comparing their output to a benchmark set by the performance of data scientists (who perform the tasks without access to GenAI) who regularly perform these types of tasks.” — Analysis sample size
- p. 3 ✓ “On scores normalized to 0, which is the average performance of data scientists, treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” — Treatment effects on scores
- p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark for the “typical performance of a data scientist.”” — Benchmark sample size
- p. 4 ✓ “The initial sample of 986 workers was split equally into treatment and control groups, of which 573 workers began the survey.” — Initial sample and attrition
- p. 4 ✓ “Our analysis sample consisted of 487 participants who completed the two tasks.” — Final analysis sample
- p. 5 ✓ “However, more than 60% reported either having never coded before or knowing only the basics of coding.” — Sample coding background
- p. 5 ✓ “Each task was intended to take 90 minutes to complete, and thus, to avoid fatigue, we assigned each participant two of the three tasks randomly, with the task order being randomized.” — Task time and assignment
- p. 5 ✓ “This sample included 487 workers across the treatment and control groups.” — Analysis sample size
- p. 5 ✓ “To obtain the correct answer, a worker must take 10 correct steps, and thus, we also measured the percentage of the correct steps taken by the worker.” — Coding task steps
- p. 6 ✓ “On the coding task, treated workers performed 49 percentage points better than did workers in the control group.” — Coding task effect
- p. 6 ✓ “In the 90 minutes allotted for the coding task, no worker in the control group achieved a perfect score, while five workers in the treatment group achieved a perfect score.” — Perfect scores in coding
- p. 7 ✓ “On average, control group workers were 63 percentage points away from the performance of data scientists, while treatment group workers were only 14 percentage points away.” — Distance to benchmark
- p. 7 ✓ “On the statistical understanding problem, the treatment group performed only 12 percentage points lower than the benchmark, although we can reject with 95% confidence that they performed as well as the data scientists.” — Statistics task effect
- p. 7 ✓ “In the control group, workers’ performance was on average 32 percentage points lower than that of the data scientists.” — Control group statistics performance
- p. 7 ✓ “On the prediction problem, compared with control group workers, treated workers obtain results 17 percentage points closer to those of data scientists.” — Prediction task effect
- p. 7 ✓ “The control group had an average score of -0.43. The treatment group performed better, with an average score of -0.26, but we can reject with 95% confidence that they performed as well as did the data scientists.” — Prediction task scores
- p. 7 ✓ “Among those with prior coding experience, the control group’s average score on the coding task was 56 percentage points away from the data scientists’ benchmark, while the treated workers scored a mere 5 percentage points less than the data scientists.” — Effect by coding experience
- p. 7 ✓ “On the statistics task, the control group’s competent coders performed 21 percentage points away from the benchmark, while the treated workers scored 5 percentage points away.” — Statistics effect for competent coders
- p. 7 ✓ “On the prediction task, competent coders in the treatment group performed 27 percentage points better than did those in the control group but remained 20 percentage points away from the data scientists’ benchmark.” — Prediction effect for competent coders
- p. 8 ✓ “In the postexperiment survey, workers are asked five questions on topics related to their tasks.” — Postexperiment survey questions
- p. 9 ✓ “Before and after the experiment, we pose seven questions (or prompts) and ask the workers to report their opinions on the likelihood of ChatGPT correctly answering the questions [19].” — Overconfidence survey questions
- p. 9 ✓ “ChatGPT is unable to answer 5 of the questions given before the experiment and 4 of the questions given after the experiment.” — Capabilities of ChatGPT
- p. 9 ✓ “Workers in both groups are optimistic about ChatGPT’s capabilities—the base rate for each question is between 65 and 78%.” — Baseline confidence in ChatGPT
- p. 9 ✓ “For all four of the questions that ChatGPT cannot answer, treated workers report a 5 to 10 percentage point greater likelihood that it can correctly answer each question.” — Treatment effect on overconfidence
- p. 10 ✓ “For the 5 problems that ChatGPT cannot solve, 80% of the workers believe that ChatGPT can solve at least 3 problems.” — Overconfidence baseline
- p. 10 ✓ “Therefore, we label workers as overconfident if they believe that ChatGPT can solve at least 4 of the 5 problems that it cannot solve.” — Definition of overconfident workers
- p. 16 ✓ “We divide the task into ten distinct steps, as described in the coding task rubric (Online Appendix Section A).” — Coding task rubric steps
- p. 16 ✓ “For phase analysis, we combine steps 1-3 as the “data cleaning” phase, steps 4-5 as the “data correction” phase and steps 6-10 as the “data merging and filtering” phase.” — Coding task phases
- p. 18 ✓ “The complexity weightings are determined by asking several lead data scientists with more than 5 years of experience to rank the complexity of each question and average it across their answers.” — Expert grading complexity weighting

## c. The estimates mapped to the estimands

### est_1 — In Coding task, Treatment versus Control on Completed coding task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1 | main | Table B4, col (3), row GenAI Treatment Assigned (Trt) | No controls |  | 0.78 |  |  |  |  | 369 | 0.069 ∗ | 0.069 | mean_difference | percentage points | 0.04 |  |  | ∗ |  |  | p. 23 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.062 ∗ \| 0.018 \| 0.069 ∗ \|” |  |
| est_1_2 | supporting | Table 1, panel Effect of treatment on submitting each task, col Total (N), row completed coding task | Raw difference | 133 |  |  | 167 |  |  | 300 |  |  | mean_difference | probability |  |  | 0.01 |  |  |  | p. 6 ✓ “\| ,→ completed coding task \| 300 \| 167 \| 133 \| 0.01 \|” |  |

*Why est_1_1 is the main estimate:* This table is presented as the primary regression model for completion rates.

### est_2 — In Coding task, Treatment versus Control on Mins on Coding, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_1 | main | Table B6, col (3), row GenAI Treatment Assigned (Trt) | No controls |  | 78.48 |  |  |  |  | 303 | −8.884∗∗∗ | -8.884 | mean_difference | minutes | 2.521 |  |  | ∗∗∗ |  |  | p. 24 ✓ “\| GenAI Treatment Assigned (Trt) \| 2.312 \| −14.450∗∗∗ \| −8.884∗∗∗ \|” |  |

*Why est_2_1 is the main estimate:* Only estimate for this estimand.

### est_3 — In Coding task, Treatment versus Control on Coding Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_1 | main | Table B3, col (1), row GenAI Treatment Assigned (Trt) | No controls |  | -0.63 |  |  |  |  | 300 | 0.490 ∗∗∗ | 0.49 | mean_difference | score | 0.036 |  |  | ∗∗∗ |  |  | p. 23 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.201∗∗∗ \| 0.172∗∗∗ \|” | p. 6 ✓ “On the coding task, treated workers performed 49 percentage points better than did workers in the control group.” |
| est_3_2 | robustness | Table B15, col Lee Lower Bound, row Coding Task Score | Lee lower bound |  |  |  |  |  |  |  | 0.471*** | 0.471 | mean_difference | score | 0.052 |  |  | *** |  |  | p. 33 ✓ “\| Coding Task Score \| 0.491*** \| 0.471*** \| 0.556*** \|” |  |
| est_3_3 | robustness | Table B15, col Lee Upper Bound, row Coding Task Score | Lee upper bound |  |  |  |  |  |  |  | 0.556*** | 0.556 | mean_difference | score | 0.054 |  |  | *** |  |  | p. 33 ✓ “\| Coding Task Score \| 0.491*** \| 0.471*** \| 0.556*** \|” |  |

*Why est_3_1 is the main estimate:* Main estimate referenced explicitly in the text.

### est_4 — In Coding task, Treatment versus Data Scientists on Coding Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_1 | main | Table B9, col (1), row GenAI Treatment Assigned (Trt) | No controls |  | 0 |  |  |  |  | 331 | -0.140* | -0.14 | mean_difference | score | 0.0833 |  |  | * |  |  | p. 27 ✓ “\| GenAI Treatment Assigned (Trt) \| -0.140* \| -0.123*** \| 0.260*** \|” | p. 7 ✓ “while treatment group workers were only 14 percentage points away.” |

*Why est_4_1 is the main estimate:* Only table estimating effects vs data scientists.

### est_5 — In Coding task, Control versus Data Scientists on Coding Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1 | main | Table B9, col (1), row Control Assigned | No controls |  | 0 |  |  |  |  | 331 | -0.629*** | -0.629 | mean_difference | score | 0.0809 |  |  | *** |  |  | p. 27 ✓ “\| Control Assigned \| -0.629*** \| -0.323*** \| 0.432*** \|” | p. 7 ✓ “On average, control group workers were 63 percentage points away from the performance of data scientists” |

*Why est_5_1 is the main estimate:* Only table estimating effects vs data scientists.

### est_6 — In Coding task, Treatment versus Control on Coding Task Score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1 | main | Table B11, col (1), row GenAI Treatment Assigned (Trt) | No controls with subgroups |  | -0.63 |  |  |  |  | 300 | 0.547 ∗∗∗ | 0.547 | mean_difference | score | 0.052 |  |  | ∗∗∗ |  |  | p. 29 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.547 ∗∗∗ \| 0.311∗∗∗ \| 0.091 \|” |  |

*Why est_6_1 is the main estimate:* Main effect in the table where Never coded is the omitted category.

### est_7 — In Coding task, Treatment versus Data Scientists on Coding Task Score, for Never coded

*No estimate mapped.*

### est_8 — In Coding task, Control versus Data Scientists on Coding Task Score, for Never coded

*No estimate mapped.*

### est_9 — In Coding task, Treatment versus Control on Coding Task Score, for Basic coding

*No estimate mapped.*

### est_10 — In Coding task, Treatment versus Data Scientists on Coding Task Score, for Basic coding

*No estimate mapped.*

### est_11 — In Coding task, Control versus Data Scientists on Coding Task Score, for Basic coding

*No estimate mapped.*

### est_12 — In Coding task, Treatment versus Control on Coding Task Score, for Competent coder

*No estimate mapped.*

### est_13 — In Coding task, Treatment versus Data Scientists on Coding Task Score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_1 | main | text | Raw difference |  |  |  |  |  |  |  | 5 percentage points less | -0.05 | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “while the treated workers scored a mere 5 percentage points less than the data scientists.” |  |

*Why est_13_1 is the main estimate:* Reported in text only.

### est_14 — In Coding task, Control versus Data Scientists on Coding Task Score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_1 | main | text | Raw difference |  |  |  |  |  |  |  | 56 percentage points away | -0.56 | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “Among those with prior coding experience, the control group’s average score on the coding task was 56 percentage points away from the data scientists’ benchmark” |  |

*Why est_14_1 is the main estimate:* Reported in text only.

### est_15 — In Coding task, Treatment versus Control on Coding Task Score, for Basic coding vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_1 | main | Table B11, col (1), row Coding basics x Trt | Interaction term |  |  |  |  |  |  | 300 | −0.131 | -0.131 | interaction | score | 0.08 |  |  |  |  |  | p. 29 ✓ “\| Coding basics x Trt \| −0.131 \| −0.143∗∗ \| 0.052 \|” |  |

*Why est_15_1 is the main estimate:* Main interaction table.

### est_16 — In Coding task, Treatment versus Control on Coding Task Score, for Competent coder vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_1 | main | Table B11, col (1), row Competent coder x Trt | Interaction term |  |  |  |  |  |  | 300 | −0.038 | -0.038 | interaction | score | 0.085 |  |  |  |  |  | p. 29 ✓ “\| Competent coder x Trt \| −0.038 \| −0.154∗∗ \| 0.175 \|” |  |

*Why est_16_1 is the main estimate:* Main interaction table.

### est_17 — In Coding task, Treatment versus Control on Coding Task Score, for Knowledge of GPT’s strengths vs lacking

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_1 | main | Table B12, col (1), row Knowledge of GPT’s strengths x Trt | Interaction term |  |  |  |  |  |  | 300 | −0.062 | -0.062 | interaction | score | 0.088 |  |  |  |  |  | p. 30 ✓ “\| Knowledge of GPT’s strengths x Trt \| −0.062 \| 0.080 \| 0.195 ∗∗ \|” |  |

*Why est_17_1 is the main estimate:* Only estimate for this interaction.

### est_18 — In Coding task, Treatment versus Control on Coding Task Score, for Overconfident vs not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_1 | main | Table B13, col (1), row Overconfident x Trt | Interaction term |  |  |  |  |  |  | 300 | −0.046 | -0.046 | interaction | score | 0.072 |  |  |  |  |  | p. 31 ✓ “\| Overconfident x Trt \| −0.046 \| −0.094∗ \| −0.087 \|” |  |

*Why est_18_1 is the main estimate:* Only estimate for this interaction.

### est_19 — In Coding task, Treatment versus Control on Coding Task Score, for Quant Degree vs non-Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19_1 | main | Table B14, col (1), row Quant Degree x Trt | Interaction term |  |  |  |  |  |  | 300 | 0.090 | 0.09 | interaction | score | 0.081 |  |  |  |  |  | p. 32 ✓ “\| Quant Degree x Trt \| 0.090 \| 0.089 \| −0.070 \|” |  |

*Why est_19_1 is the main estimate:* Only estimate for this interaction.

### est_20 — In Coding task, Treatment versus Control on Data Cleaning Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20_1 | main | Table B19, col (1), row GenAI Treatment Assigned (Trt) | With controls |  | -0.26 |  |  |  |  | 300 | 0.204 ∗∗∗ | 0.204 | mean_difference | score | 0.032 |  |  | ∗∗∗ |  |  | p. 37 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.204 ∗∗∗ \| 0.440∗∗∗ \| 0.738∗∗∗ \|” |  |

*Why est_20_1 is the main estimate:* Only estimated in this table.

### est_21 — In Coding task, Treatment versus Data Scientists on Data Cleaning Score, for full sample

*No estimate mapped.*

### est_22 — In Coding task, Control versus Data Scientists on Data Cleaning Score, for full sample

*No estimate mapped.*

### est_23 — In Coding task, Treatment versus Control on Data Correct Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23_1 | main | Table B19, col (2), row GenAI Treatment Assigned (Trt) | With controls |  | -0.64 |  |  |  |  | 300 | 0.440∗∗∗ | 0.44 | mean_difference | score | 0.059 |  |  | ∗∗∗ |  |  | p. 37 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.204 ∗∗∗ \| 0.440∗∗∗ \| 0.738∗∗∗ \|” |  |

*Why est_23_1 is the main estimate:* Only estimated in this table.

### est_24 — In Coding task, Treatment versus Data Scientists on Data Correct Score, for full sample

*No estimate mapped.*

### est_25 — In Coding task, Control versus Data Scientists on Data Correct Score, for full sample

*No estimate mapped.*

### est_26 — In Coding task, Treatment versus Control on Merge & Filter Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26_1 | main | Table B19, col (3), row GenAI Treatment Assigned (Trt) | With controls |  | -0.82 |  |  |  |  | 300 | 0.738∗∗∗ | 0.738 | mean_difference | score | 0.061 |  |  | ∗∗∗ |  |  | p. 37 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.204 ∗∗∗ \| 0.440∗∗∗ \| 0.738∗∗∗ \|” |  |

*Why est_26_1 is the main estimate:* Only estimated in this table.

### est_27 — In Coding task, Treatment versus Data Scientists on Merge & Filter Score, for full sample

*No estimate mapped.*

### est_28 — In Coding task, Control versus Data Scientists on Merge & Filter Score, for full sample

*No estimate mapped.*

### est_29 — In Statistical understanding task, Treatment versus Control on Completed statistics task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29_1 | main | Table B4, col (1), row GenAI Treatment Assigned (Trt) | No controls |  | 0.85 |  |  |  |  | 369 | 0.062 ∗ | 0.062 | mean_difference | percentage points | 0.033 |  |  | ∗ |  |  | p. 23 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.062 ∗ \| 0.018 \| 0.069 ∗ \|” |  |
| est_29_2 | supporting | Table 1, panel Effect of treatment on submitting each task, col Total (N), row completed statistics task | Raw difference | 154 |  |  | 175 |  |  | 329 |  |  | mean_difference | probability |  |  | 0.1 |  |  |  | p. 6 ✓ “\| ,→ completed statistics task \| 329 \| 175 \| 154 \| 0.10 \|” |  |

*Why est_29_1 is the main estimate:* Main table for completion analysis.

### est_30 — In Statistical understanding task, Treatment versus Control on Mins on Stats, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30_1 | main | Table B6, col (1), row GenAI Treatment Assigned (Trt) | No controls |  | 63.34 |  |  |  |  | 327 | 2.312 | 2.312 | mean_difference | minutes | 2.407 |  |  |  |  |  | p. 24 ✓ “\| GenAI Treatment Assigned (Trt) \| 2.312 \| −14.450∗∗∗ \| −8.884∗∗∗ \|” |  |

*Why est_30_1 is the main estimate:* Only estimate for this estimand.

### est_31 — In Statistical understanding task, Treatment versus Control on Stats Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31_1 | main | Table B3, col (2), row GenAI Treatment Assigned (Trt) | No controls |  | -0.32 |  |  |  |  | 330 | 0.201∗∗∗ | 0.201 | mean_difference | score | 0.026 |  |  | ∗∗∗ |  |  | p. 23 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.201∗∗∗ \| 0.172∗∗∗ \|” | p. 3 ✓ “treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” |

*Why est_31_1 is the main estimate:* Main table referenced in the text.

### est_32 — In Statistical understanding task, Treatment versus Data Scientists on Stats Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32_1 | main | Table B9, col (2), row GenAI Treatment Assigned (Trt) | No controls |  | 0 |  |  |  |  | 357 | -0.123*** | -0.123 | mean_difference | score | 0.0439 |  |  | *** |  |  | p. 27 ✓ “\| GenAI Treatment Assigned (Trt) \| -0.140* \| -0.123*** \| 0.260*** \|” | p. 7 ✓ “On the statistical understanding problem, the treatment group performed only 12 percentage points lower than the benchmark” |

*Why est_32_1 is the main estimate:* Only table comparing to data scientists.

### est_33 — In Statistical understanding task, Control versus Data Scientists on Stats Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33_1 | main | Table B9, col (2), row Control Assigned | No controls |  | 0 |  |  |  |  | 357 | -0.323*** | -0.323 | mean_difference | score | 0.0437 |  |  | *** |  |  | p. 27 ✓ “\| Control Assigned \| -0.629*** \| -0.323*** \| 0.432*** \|” | p. 7 ✓ “In the control group, workers’ performance was on average 32 percentage points lower than that of the data scientists.” |

*Why est_33_1 is the main estimate:* Only table comparing to data scientists.

### est_34 — In Statistical understanding task, Treatment versus Control on Stats Task Score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34_1 | main | Table B11, col (2), row GenAI Treatment Assigned (Trt) | No controls with subgroups |  | -0.32 |  |  |  |  | 330 | 0.311∗∗∗ | 0.311 | mean_difference | score | 0.048 |  |  | ∗∗∗ |  |  | p. 29 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.547 ∗∗∗ \| 0.311∗∗∗ \| 0.091 \|” |  |

*Why est_34_1 is the main estimate:* Main effect when Never coded is the omitted group.

### est_35 — In Statistical understanding task, Treatment versus Data Scientists on Stats Task Score, for Never coded

*No estimate mapped.*

### est_36 — In Statistical understanding task, Control versus Data Scientists on Stats Task Score, for Never coded

*No estimate mapped.*

### est_37 — In Statistical understanding task, Treatment versus Control on Stats Task Score, for Basic coding

*No estimate mapped.*

### est_38 — In Statistical understanding task, Treatment versus Data Scientists on Stats Task Score, for Basic coding

*No estimate mapped.*

### est_39 — In Statistical understanding task, Control versus Data Scientists on Stats Task Score, for Basic coding

*No estimate mapped.*

### est_40 — In Statistical understanding task, Treatment versus Control on Stats Task Score, for Competent coder

*No estimate mapped.*

### est_41 — In Statistical understanding task, Treatment versus Data Scientists on Stats Task Score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41_1 | main | text | Raw difference |  |  |  |  |  |  |  | 5 percentage points away | -0.05 | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “while the treated workers scored 5 percentage points away.” |  |

*Why est_41_1 is the main estimate:* Reported in text only.

### est_42 — In Statistical understanding task, Control versus Data Scientists on Stats Task Score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42_1 | main | text | Raw difference |  |  |  |  |  |  |  | 21 percentage points away | -0.21 | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “On the statistics task, the control group’s competent coders performed 21 percentage points away from the benchmark” |  |

*Why est_42_1 is the main estimate:* Reported in text only.

### est_43 — In Statistical understanding task, Treatment versus Control on Stats Task Score, for Basic coding vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43_1 | main | Table B11, col (2), row Coding basics x Trt | Interaction term |  |  |  |  |  |  | 330 | −0.143∗∗ | -0.143 | interaction | score | 0.063 |  |  | ∗∗ |  |  | p. 29 ✓ “\| Coding basics x Trt \| −0.131 \| −0.143∗∗ \| 0.052 \|” |  |

*Why est_43_1 is the main estimate:* Main interaction table.

### est_44 — In Statistical understanding task, Treatment versus Control on Stats Task Score, for Competent coder vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44_1 | main | Table B11, col (2), row Competent coder x Trt | Interaction term |  |  |  |  |  |  | 330 | −0.154∗∗ | -0.154 | interaction | score | 0.062 |  |  | ∗∗ |  |  | p. 29 ✓ “\| Competent coder x Trt \| −0.038 \| −0.154∗∗ \| 0.175 \|” |  |

*Why est_44_1 is the main estimate:* Main interaction table.

### est_45 — In Statistical understanding task, Treatment versus Control on Stats Task Score, for Knowledge of GPT’s strengths vs lacking

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45_1 | main | Table B12, col (2), row Knowledge of GPT’s strengths x Trt | Interaction term |  |  |  |  |  |  | 330 | 0.080 | 0.08 | interaction | score | 0.063 |  |  |  |  |  | p. 30 ✓ “\| Knowledge of GPT’s strengths x Trt \| −0.062 \| 0.080 \| 0.195 ∗∗ \|” |  |

*Why est_45_1 is the main estimate:* Only estimate for this interaction.

### est_46 — In Statistical understanding task, Treatment versus Control on Stats Task Score, for Overconfident vs not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46_1 | main | Table B13, col (2), row Overconfident x Trt | Interaction term |  |  |  |  |  |  | 330 | −0.094∗ | -0.094 | interaction | score | 0.052 |  |  | ∗ |  |  | p. 31 ✓ “\| Overconfident x Trt \| −0.046 \| −0.094∗ \| −0.087 \|” |  |

*Why est_46_1 is the main estimate:* Only estimate for this interaction.

### est_47 — In Statistical understanding task, Treatment versus Control on Stats Task Score, for Quant Degree vs non-Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47_1 | main | Table B14, col (2), row Quant Degree x Trt | Interaction term |  |  |  |  |  |  | 330 | 0.089 | 0.089 | interaction | score | 0.057 |  |  |  |  |  | p. 32 ✓ “\| Quant Degree x Trt \| 0.090 \| 0.089 \| −0.070 \|” |  |

*Why est_47_1 is the main estimate:* Only estimate for this interaction.

### est_48 — In Statistical understanding task, Treatment versus Control on Identifying Errors score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48_1 | main | Table B20, col (1), row GenAI Treatment Assigned (Trt) | With controls |  | -0.42 |  |  |  |  | 333 | 0.389 ∗∗∗ | 0.389 | mean_difference | score | 0.08 |  |  | ∗∗∗ |  |  | p. 39 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.389 ∗∗∗ \| 0.187∗∗∗ \| 0.068∗∗ \|” |  |

*Why est_48_1 is the main estimate:* Only estimated in this table.

### est_49 — In Statistical understanding task, Treatment versus Data Scientists on Identifying Errors score, for full sample

*No estimate mapped.*

### est_50 — In Statistical understanding task, Control versus Data Scientists on Identifying Errors score, for full sample

*No estimate mapped.*

### est_51 — In Statistical understanding task, Treatment versus Control on Visual ML Questions score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51_1 | main | Table B20, col (2), row GenAI Treatment Assigned (Trt) | With controls |  | -0.38 |  |  |  |  | 329 | 0.187∗∗∗ | 0.187 | mean_difference | score | 0.029 |  |  | ∗∗∗ |  |  | p. 39 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.389 ∗∗∗ \| 0.187∗∗∗ \| 0.068∗∗ \|” |  |

*Why est_51_1 is the main estimate:* Only estimated in this table.

### est_52 — In Statistical understanding task, Treatment versus Data Scientists on Visual ML Questions score, for full sample

*No estimate mapped.*

### est_53 — In Statistical understanding task, Control versus Data Scientists on Visual ML Questions score, for full sample

*No estimate mapped.*

### est_54 — In Statistical understanding task, Treatment versus Control on Probability Questions score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54_1 | main | Table B20, col (3), row GenAI Treatment Assigned (Trt) | With controls |  | -0.22 |  |  |  |  | 329 | 0.068∗∗ | 0.068 | mean_difference | score | 0.032 |  |  | ∗∗ |  |  | p. 39 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.389 ∗∗∗ \| 0.187∗∗∗ \| 0.068∗∗ \|” |  |

*Why est_54_1 is the main estimate:* Only estimated in this table.

### est_55 — In Statistical understanding task, Treatment versus Data Scientists on Probability Questions score, for full sample

*No estimate mapped.*

### est_56 — In Statistical understanding task, Control versus Data Scientists on Probability Questions score, for full sample

*No estimate mapped.*

### est_57 — In Prediction task, Treatment versus Control on Completed prediction task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_57_1 | main | Table B4, col (2), row GenAI Treatment Assigned (Trt) | No controls |  | 0.87 |  |  |  |  | 364 | 0.018 | 0.018 | mean_difference | percentage points | 0.035 |  |  |  |  |  | p. 23 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.062 ∗ \| 0.018 \| 0.069 ∗ \|” |  |
| est_57_2 | supporting | Table 1, panel Effect of treatment on submitting each task, col Total (N), row completed predictions task | Raw difference | 136 |  |  | 162 |  |  | 298 |  |  | mean_difference | probability |  |  | 0.04 |  |  |  | p. 6 ✓ “\| ,→ completed predictions task \| 298 \| 162 \| 136 \| 0.04 \|” |  |

*Why est_57_1 is the main estimate:* Main table for completion analysis.

### est_58 — In Prediction task, Treatment versus Control on Mins on Prediction, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_58_1 | main | Table B6, col (2), row GenAI Treatment Assigned (Trt) | No controls |  | 68.48 |  |  |  |  | 318 | −14.450∗∗∗ | -14.45 | mean_difference | minutes | 2.946 |  |  | ∗∗∗ |  |  | p. 24 ✓ “\| GenAI Treatment Assigned (Trt) \| 2.312 \| −14.450∗∗∗ \| −8.884∗∗∗ \|” |  |

*Why est_58_1 is the main estimate:* Only estimate for this estimand.

### est_59 — In Prediction task, Treatment versus Control on Prediction Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_59_1 | main | Table B3, col (3), row GenAI Treatment Assigned (Trt) | No controls |  | -0.43 |  |  |  |  | 298 | 0.172∗∗∗ | 0.172 | mean_difference | score | 0.042 |  |  | ∗∗∗ |  |  | p. 23 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.201∗∗∗ \| 0.172∗∗∗ \|” | p. 3 ✓ “treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” |

*Why est_59_1 is the main estimate:* Main table referenced in the text.

### est_60 — In Prediction task, Treatment versus Data Scientists on Prediction Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_60_1 | main | Table B9, col (3), row GenAI Treatment Assigned (Trt) | No controls |  | 0 |  |  |  |  | 342 | 0.260*** | 0.26 | mean_difference | score | 0.0238 |  |  | *** |  |  | p. 27 ✓ “\| GenAI Treatment Assigned (Trt) \| -0.140* \| -0.123*** \| 0.260*** \|” | p. 7 ✓ “The treatment group performed better, with an average score of -0.26, but we can reject with 95% confidence that they performed as well as did the data scientists.” |

*Why est_60_1 is the main estimate:* Only table comparing to data scientists.

### est_61 — In Prediction task, Control versus Data Scientists on Prediction Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_61_1 | main | Table B9, col (3), row Control Assigned | No controls |  | 0 |  |  |  |  | 342 | 0.432*** | 0.432 | mean_difference | score | 0.0345 |  |  | *** |  |  | p. 27 ✓ “\| Control Assigned \| -0.629*** \| -0.323*** \| 0.432*** \|” | p. 7 ✓ “The control group had an average score of -0.43.” |

*Why est_61_1 is the main estimate:* Only table comparing to data scientists.

### est_62 — In Prediction task, Treatment versus Control on Prediction Task Score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_62_1 | main | Table B11, col (3), row GenAI Treatment Assigned (Trt) | No controls with subgroups |  | -0.43 |  |  |  |  | 298 | 0.091 | 0.091 | mean_difference | score | 0.087 |  |  |  |  |  | p. 29 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.547 ∗∗∗ \| 0.311∗∗∗ \| 0.091 \|” |  |

*Why est_62_1 is the main estimate:* Main effect when Never coded is the omitted group.

### est_63 — In Prediction task, Treatment versus Data Scientists on Prediction Task Score, for Never coded

*No estimate mapped.*

### est_64 — In Prediction task, Control versus Data Scientists on Prediction Task Score, for Never coded

*No estimate mapped.*

### est_65 — In Prediction task, Treatment versus Control on Prediction Task Score, for Basic coding

*No estimate mapped.*

### est_66 — In Prediction task, Treatment versus Data Scientists on Prediction Task Score, for Basic coding

*No estimate mapped.*

### est_67 — In Prediction task, Control versus Data Scientists on Prediction Task Score, for Basic coding

*No estimate mapped.*

### est_68 — In Prediction task, Treatment versus Control on Prediction Task Score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_68_1 | main | text | Raw difference |  |  |  |  |  |  |  | 27 percentage points better | 0.27 | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “On the prediction task, competent coders in the treatment group performed 27 percentage points better than did those in the control group” |  |

*Why est_68_1 is the main estimate:* Reported in text only.

### est_69 — In Prediction task, Treatment versus Data Scientists on Prediction Task Score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_69_1 | main | text | Raw difference |  |  |  |  |  |  |  | 20 percentage points away | -0.2 | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “but remained 20 percentage points away from the data scientists’ benchmark.” |  |

*Why est_69_1 is the main estimate:* Reported in text only.

### est_70 — In Prediction task, Control versus Data Scientists on Prediction Task Score, for Competent coder

*No estimate mapped.*

### est_71 — In Prediction task, Treatment versus Control on Prediction Task Score, for Basic coding vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_71_1 | main | Table B11, col (3), row Coding basics x Trt | Interaction term |  |  |  |  |  |  | 298 | 0.052 | 0.052 | interaction | score | 0.109 |  |  |  |  |  | p. 29 ✓ “\| Coding basics x Trt \| −0.131 \| −0.143∗∗ \| 0.052 \|” |  |

*Why est_71_1 is the main estimate:* Main interaction table.

### est_72 — In Prediction task, Treatment versus Control on Prediction Task Score, for Competent coder vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_72_1 | main | Table B11, col (3), row Competent coder x Trt | Interaction term |  |  |  |  |  |  | 298 | 0.175 | 0.175 | interaction | score | 0.112 |  |  |  |  |  | p. 29 ✓ “\| Competent coder x Trt \| −0.038 \| −0.154∗∗ \| 0.175 \|” |  |

*Why est_72_1 is the main estimate:* Main interaction table.

### est_73 — In Prediction task, Treatment versus Control on Prediction Task Score, for Knowledge of GPT’s strengths vs lacking

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_73_1 | main | Table B12, col (3), row Knowledge of GPT’s strengths x Trt | Interaction term |  |  |  |  |  |  | 298 | 0.195 ∗∗ | 0.195 | interaction | score | 0.098 |  |  | ∗∗ |  |  | p. 30 ✓ “\| Knowledge of GPT’s strengths x Trt \| −0.062 \| 0.080 \| 0.195 ∗∗ \|” |  |

*Why est_73_1 is the main estimate:* Only estimate for this interaction.

### est_74 — In Prediction task, Treatment versus Control on Prediction Task Score, for Overconfident vs not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_74_1 | main | Table B13, col (3), row Overconfident x Trt | Interaction term |  |  |  |  |  |  | 298 | −0.087 | -0.087 | interaction | score | 0.083 |  |  |  |  |  | p. 31 ✓ “\| Overconfident x Trt \| −0.046 \| −0.094∗ \| −0.087 \|” |  |

*Why est_74_1 is the main estimate:* Only estimate for this interaction.

### est_75 — In Prediction task, Treatment versus Control on Prediction Task Score, for Quant Degree vs non-Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_75_1 | main | Table B14, col (3), row Quant Degree x Trt | Interaction term |  |  |  |  |  |  | 298 | −0.070 | -0.07 | interaction | score | 0.093 |  |  |  |  |  | p. 32 ✓ “\| Quant Degree x Trt \| 0.090 \| 0.089 \| −0.070 \|” |  |

*Why est_75_1 is the main estimate:* Only estimate for this interaction.

### est_76 — In Prediction task, Treatment versus Control on Process Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_76_1 | main | Table B21, col (2), row GenAI Treatment Assigned (Trt) | With controls |  | -0.38 |  |  |  |  | 281 | 0.127∗∗∗ | 0.127 | mean_difference | score | 0.045 |  |  | ∗∗∗ |  |  | p. 39 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.182 ∗∗∗ \| 0.127∗∗∗ \|” |  |

*Why est_76_1 is the main estimate:* Only estimated in this table.

### est_77 — In Prediction task, Treatment versus Data Scientists on Process Score, for full sample

*No estimate mapped.*

### est_78 — In Prediction task, Control versus Data Scientists on Process Score, for full sample

*No estimate mapped.*

### est_79 — In Experiment participation and general task completion, Treatment versus Control on Began survey, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_79_1 | main | Table 1, panel Flow from initial allocation into analysis sample, col Total (N), row began survey | Raw difference | 275 |  |  | 298 |  |  | 573 |  |  | mean_difference | probability |  |  | 0.33 |  |  |  | p. 6 ✓ “\| ,→ began survey \| 573 \| 298 \| 275 \| 0.33 \|” |  |

*Why est_79_1 is the main estimate:* Main table for experiment flow.

### est_80 — In Experiment participation and general task completion, Treatment versus Control on Completed first task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_80_1 | main | Table B5, col (1), row GenAI Treatment Assigned (Trt) | No controls |  | 0.88 |  |  |  |  | 573 | 0.026 | 0.026 | mean_difference | probability | 0.026 |  |  |  |  |  | p. 24 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.026 \| 0.043 \|” |  |
| est_80_2 | supporting | Table 1, panel Flow from initial allocation into analysis sample, col Total (N), row completed first task | Raw difference | 241 |  |  | 270 |  |  | 511 |  |  | mean_difference | probability |  |  | 0.19 |  |  |  | p. 6 ✓ “\| ,→ completed first task \| 511 \| 270 \| 241 \| 0.19 \|” |  |

*Why est_80_1 is the main estimate:* Regression model.

### est_81 — In Experiment participation and general task completion, Treatment versus Control on Completed second task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_81_1 | main | Table B5, col (2), row GenAI Treatment Assigned (Trt) | No controls |  | 0.83 |  |  |  |  | 573 | 0.043 | 0.043 | mean_difference | probability | 0.03 |  |  |  |  |  | p. 24 ✓ “\| GenAI Treatment Assigned (Trt) \| 0.026 \| 0.043 \|” |  |
| est_81_2 | supporting | Table 1, panel Flow from initial allocation into analysis sample, col Total (N), row completed second task | Raw difference | 227 |  |  | 260 |  |  | 487 |  |  | mean_difference | probability |  |  | 0.13 |  |  |  | p. 6 ✓ “\| ,→ completed second task \| 487 \| 260 \| 227 \| 0.13 \|” |  |

*Why est_81_1 is the main estimate:* Regression model.

### Estimands without a number

- est_7: Figure 2 plots the result but does not provide numbers.
- est_8: Figure 2 plots the result but does not provide numbers.
- est_9: Figure 2 plots the result but does not provide numbers.
- est_10: Figure 2 plots the result but does not provide numbers.
- est_11: Figure 2 plots the result but does not provide numbers.
- est_12: Figure 2 plots the result but does not provide numbers.
- est_21: Figure B3 plots the result but does not provide numbers.
- est_22: Figure B3 plots the result but does not provide numbers.
- est_24: Figure B3 plots the result but does not provide numbers.
- est_25: Figure B3 plots the result but does not provide numbers.
- est_27: Figure B3 plots the result but does not provide numbers.
- est_28: Figure B3 plots the result but does not provide numbers.
- est_35: Figure 2 plots the result but does not provide numbers.
- est_36: Figure 2 plots the result but does not provide numbers.
- est_37: Figure 2 plots the result but does not provide numbers.
- est_38: Figure 2 plots the result but does not provide numbers.
- est_39: Figure 2 plots the result but does not provide numbers.
- est_40: Figure 2 plots the result but does not provide numbers.
- est_49: Figure B4 plots the result but does not provide numbers.
- est_50: Figure B4 plots the result but does not provide numbers.
- est_52: Figure B4 plots the result but does not provide numbers.
- est_53: Figure B4 plots the result but does not provide numbers.
- est_55: Figure B4 plots the result but does not provide numbers.
- est_56: Figure B4 plots the result but does not provide numbers.
- est_63: Figure 2 plots the result but does not provide numbers.
- est_64: Figure 2 plots the result but does not provide numbers.
- est_65: Figure 2 plots the result but does not provide numbers.
- est_66: Figure 2 plots the result but does not provide numbers.
- est_67: Figure 2 plots the result but does not provide numbers.
- est_70: Figure 2 plots the result but does not provide numbers.
- est_77: Figure B5 plots the result but does not provide numbers.
- est_78: Figure B5 plots the result but does not provide numbers.

### Effect estimates in the exhibits that belong to no estimand

- Table B7, columns (1) to (5): Treatment effect on post-experiment data science knowledge without use of AI, which is an outcome not listed in pass a.
- Table B8, columns (1) to (7): Treatment effect on confidence in GPT-4's capability to answer specific questions, which is an outcome not listed in pass a.
- Table B10, columns (1) to (5): Treatment effect on post-experiment data science knowledge without use of AI interacted with task assignment, which is an outcome not listed in pass a.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 3 |
| period_end_year | 2024 (p. 4 ✓) |
| period_end_month | 4 |
| sample_size | 487 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study runs an RCT on global management consultants performing data science tasks (coding, statistical understanding, prediction) comparing workers given access to GPT-4 to a control group, and benchmarking performance against data scientists." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Coding task" |
| task_label | "programming" (p. 4 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | "Participants write Python code to clean and merge datasets." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow and Khan Academy" (p. 4 ✓) |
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
| control_type | null (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT, specifically GPT-4" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Data Scientists" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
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
| task_name | "Statistical understanding task" |
| task_label | "data_analysis" (p. 5 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants interpret statistical outputs and debug models based on potential AI recommendations." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow and Khan Academy" (p. 4 ✓) |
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
| control_type | null (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT, specifically GPT-4" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Data Scientists" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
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
| task_label | "forecasting" (p. 5 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants build a predictive model for football games." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow and Khan Academy" (p. 4 ✓) |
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
| control_type | null (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT, specifically GPT-4" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Data Scientists" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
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
| task_name | "Experiment participation and general task completion" |
| task_label | "other" [proposed: experiment completion] (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Measures overall participation and dropout across the experiment." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow and Khan Academy" (p. 4 ✓) |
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
| control_type | null (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT, specifically GPT-4" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

4 task(s), 11 arm(s), 100 result row(s) (44 reference-arm rows, 93 marked main). Quotes found: 313/313.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Completed coding task | full sample |  | reference | ✓ |  | 0.78 |  |  |  |  | Table B4, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Completed coding task | full sample |  | main | ✓ |  |  |  | 0.069 ∗ | 0.04 | ∗ | Table B4, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Completed coding task | full sample |  | supporting |  | 167 |  |  |  |  | 0.01 | Table 1, panel Effect of treatment on submitting each task, col Total (N), row completed coding task |
| T1 | C |  | Mins on Coding | full sample |  | reference | ✓ |  | 78.48 |  |  |  |  | Table B6, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Mins on Coding | full sample |  | main | ✓ |  |  |  | −8.884∗∗∗ | 2.521 | ∗∗∗ | Table B6, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Coding Task Score | full sample |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B3, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | full sample |  | main | ✓ |  |  |  | 0.490 ∗∗∗ | 0.036 | ∗∗∗ | Table B3, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | full sample |  | robustness |  |  |  |  | 0.471*** | 0.052 | *** | Table B15, col Lee Lower Bound, row Coding Task Score |
| T1 | T1 | C | Coding Task Score | full sample |  | robustness |  |  |  |  | 0.556*** | 0.054 | *** | Table B15, col Lee Upper Bound, row Coding Task Score |
| T1 | C2 |  | Coding Task Score | full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C2 | Coding Task Score | full sample |  | main | ✓ |  |  |  | -0.140* | 0.0833 | * | Table B9, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | C | C2 | Coding Task Score | full sample |  | main | ✓ |  |  |  | -0.629*** | 0.0809 | *** | Table B9, col (1), row Control Assigned |
| T1 | C |  | Coding Task Score | Never coded |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B11, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | Never coded |  | main | ✓ |  |  |  | 0.547 ∗∗∗ | 0.052 | ∗∗∗ | Table B11, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | C2 |  | Coding Task Score | Competent coder |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Coding Task Score | Competent coder |  | main | ✓ |  |  |  | 5 percentage points less |  |  | text |
| T1 | C | C2 | Coding Task Score | Competent coder |  | main | ✓ |  |  |  | 56 percentage points away |  |  | text |
| T1 | C |  | Coding Task Score | Basic coding vs Never coded |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (1), row Coding basics x Trt |
| T1 | T1 | C | Coding Task Score | Basic coding vs Never coded |  | main | ✓ |  |  |  | −0.131 | 0.08 |  | Table B11, col (1), row Coding basics x Trt |
| T1 | C |  | Coding Task Score | Competent coder vs Never coded |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (1), row Competent coder x Trt |
| T1 | T1 | C | Coding Task Score | Competent coder vs Never coded |  | main | ✓ |  |  |  | −0.038 | 0.085 |  | Table B11, col (1), row Competent coder x Trt |
| T1 | C |  | Coding Task Score | Knowledge of GPT’s strengths vs lacking |  | reference | ✓ |  |  |  |  |  |  | Table B12, col (1), row Knowledge of GPT’s strengths x Trt |
| T1 | T1 | C | Coding Task Score | Knowledge of GPT’s strengths vs lacking |  | main | ✓ |  |  |  | −0.062 | 0.088 |  | Table B12, col (1), row Knowledge of GPT’s strengths x Trt |
| T1 | C |  | Coding Task Score | Overconfident vs not overconfident |  | reference | ✓ |  |  |  |  |  |  | Table B13, col (1), row Overconfident x Trt |
| T1 | T1 | C | Coding Task Score | Overconfident vs not overconfident |  | main | ✓ |  |  |  | −0.046 | 0.072 |  | Table B13, col (1), row Overconfident x Trt |
| T1 | C |  | Coding Task Score | Quant Degree vs non-Quant Degree |  | reference | ✓ |  |  |  |  |  |  | Table B14, col (1), row Quant Degree x Trt |
| T1 | T1 | C | Coding Task Score | Quant Degree vs non-Quant Degree |  | main | ✓ |  |  |  | 0.090 | 0.081 |  | Table B14, col (1), row Quant Degree x Trt |
| T1 | C |  | Data Cleaning Score | full sample |  | reference | ✓ |  | -0.26 |  |  |  |  | Table B19, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Data Cleaning Score | full sample |  | main | ✓ |  |  |  | 0.204 ∗∗∗ | 0.032 | ∗∗∗ | Table B19, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Data Correct Score | full sample |  | reference | ✓ |  | -0.64 |  |  |  |  | Table B19, col (2), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Data Correct Score | full sample |  | main | ✓ |  |  |  | 0.440∗∗∗ | 0.059 | ∗∗∗ | Table B19, col (2), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Merge & Filter Score | full sample |  | reference | ✓ |  | -0.82 |  |  |  |  | Table B19, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Merge & Filter Score | full sample |  | main | ✓ |  |  |  | 0.738∗∗∗ | 0.061 | ∗∗∗ | Table B19, col (3), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Completed statistics task | full sample |  | reference | ✓ |  | 0.85 |  |  |  |  | Table B4, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Completed statistics task | full sample |  | main | ✓ |  |  |  | 0.062 ∗ | 0.033 | ∗ | Table B4, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Completed statistics task | full sample |  | supporting |  | 175 |  |  |  |  | 0.1 | Table 1, panel Effect of treatment on submitting each task, col Total (N), row completed statistics task |
| T2 | C |  | Mins on Stats | full sample |  | reference | ✓ |  | 63.34 |  |  |  |  | Table B6, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Mins on Stats | full sample |  | main | ✓ |  |  |  | 2.312 | 2.407 |  | Table B6, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Stats Task Score | full sample |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B3, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Stats Task Score | full sample |  | main | ✓ |  |  |  | 0.201∗∗∗ | 0.026 | ∗∗∗ | Table B3, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | C2 |  | Stats Task Score | full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C2 | Stats Task Score | full sample |  | main | ✓ |  |  |  | -0.123*** | 0.0439 | *** | Table B9, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | C | C2 | Stats Task Score | full sample |  | main | ✓ |  |  |  | -0.323*** | 0.0437 | *** | Table B9, col (2), row Control Assigned |
| T2 | C |  | Stats Task Score | Never coded |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B11, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Stats Task Score | Never coded |  | main | ✓ |  |  |  | 0.311∗∗∗ | 0.048 | ∗∗∗ | Table B11, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | C2 |  | Stats Task Score | Competent coder |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C2 | Stats Task Score | Competent coder |  | main | ✓ |  |  |  | 5 percentage points away |  |  | text |
| T2 | C | C2 | Stats Task Score | Competent coder |  | main | ✓ |  |  |  | 21 percentage points away |  |  | text |
| T2 | C |  | Stats Task Score | Basic coding vs Never coded |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (2), row Coding basics x Trt |
| T2 | T1 | C | Stats Task Score | Basic coding vs Never coded |  | main | ✓ |  |  |  | −0.143∗∗ | 0.063 | ∗∗ | Table B11, col (2), row Coding basics x Trt |
| T2 | C |  | Stats Task Score | Competent coder vs Never coded |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (2), row Competent coder x Trt |
| T2 | T1 | C | Stats Task Score | Competent coder vs Never coded |  | main | ✓ |  |  |  | −0.154∗∗ | 0.062 | ∗∗ | Table B11, col (2), row Competent coder x Trt |
| T2 | C |  | Stats Task Score | Knowledge of GPT’s strengths vs lacking |  | reference | ✓ |  |  |  |  |  |  | Table B12, col (2), row Knowledge of GPT’s strengths x Trt |
| T2 | T1 | C | Stats Task Score | Knowledge of GPT’s strengths vs lacking |  | main | ✓ |  |  |  | 0.080 | 0.063 |  | Table B12, col (2), row Knowledge of GPT’s strengths x Trt |
| T2 | C |  | Stats Task Score | Overconfident vs not overconfident |  | reference | ✓ |  |  |  |  |  |  | Table B13, col (2), row Overconfident x Trt |
| T2 | T1 | C | Stats Task Score | Overconfident vs not overconfident |  | main | ✓ |  |  |  | −0.094∗ | 0.052 | ∗ | Table B13, col (2), row Overconfident x Trt |
| T2 | C |  | Stats Task Score | Quant Degree vs non-Quant Degree |  | reference | ✓ |  |  |  |  |  |  | Table B14, col (2), row Quant Degree x Trt |
| T2 | T1 | C | Stats Task Score | Quant Degree vs non-Quant Degree |  | main | ✓ |  |  |  | 0.089 | 0.057 |  | Table B14, col (2), row Quant Degree x Trt |
| T2 | C |  | Identifying Errors score | full sample |  | reference | ✓ |  | -0.42 |  |  |  |  | Table B20, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Identifying Errors score | full sample |  | main | ✓ |  |  |  | 0.389 ∗∗∗ | 0.08 | ∗∗∗ | Table B20, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Visual ML Questions score | full sample |  | reference | ✓ |  | -0.38 |  |  |  |  | Table B20, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Visual ML Questions score | full sample |  | main | ✓ |  |  |  | 0.187∗∗∗ | 0.029 | ∗∗∗ | Table B20, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Probability Questions score | full sample |  | reference | ✓ |  | -0.22 |  |  |  |  | Table B20, col (3), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Probability Questions score | full sample |  | main | ✓ |  |  |  | 0.068∗∗ | 0.032 | ∗∗ | Table B20, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Completed prediction task | full sample |  | reference | ✓ |  | 0.87 |  |  |  |  | Table B4, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Completed prediction task | full sample |  | main | ✓ |  |  |  | 0.018 | 0.035 |  | Table B4, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Completed prediction task | full sample |  | supporting |  | 162 |  |  |  |  | 0.04 | Table 1, panel Effect of treatment on submitting each task, col Total (N), row completed predictions task |
| T3 | C |  | Mins on Prediction | full sample |  | reference | ✓ |  | 68.48 |  |  |  |  | Table B6, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Mins on Prediction | full sample |  | main | ✓ |  |  |  | −14.450∗∗∗ | 2.946 | ∗∗∗ | Table B6, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Prediction Task Score | full sample |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B3, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | full sample |  | main | ✓ |  |  |  | 0.172∗∗∗ | 0.042 | ∗∗∗ | Table B3, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | C2 |  | Prediction Task Score | full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C2 | Prediction Task Score | full sample |  | main | ✓ |  |  |  | 0.260*** | 0.0238 | *** | Table B9, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | C | C2 | Prediction Task Score | full sample |  | main | ✓ |  |  |  | 0.432*** | 0.0345 | *** | Table B9, col (3), row Control Assigned |
| T3 | C |  | Prediction Task Score | Never coded |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B11, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | Never coded |  | main | ✓ |  |  |  | 0.091 | 0.087 |  | Table B11, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Prediction Task Score | Competent coder |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C | Prediction Task Score | Competent coder |  | main | ✓ |  |  |  | 27 percentage points better |  |  | text |
| T3 | C2 |  | Prediction Task Score | Competent coder |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C2 | Prediction Task Score | Competent coder |  | main | ✓ |  |  |  | 20 percentage points away |  |  | text |
| T3 | C |  | Prediction Task Score | Basic coding vs Never coded |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (3), row Coding basics x Trt |
| T3 | T1 | C | Prediction Task Score | Basic coding vs Never coded |  | main | ✓ |  |  |  | 0.052 | 0.109 |  | Table B11, col (3), row Coding basics x Trt |
| T3 | C |  | Prediction Task Score | Competent coder vs Never coded |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (3), row Competent coder x Trt |
| T3 | T1 | C | Prediction Task Score | Competent coder vs Never coded |  | main | ✓ |  |  |  | 0.175 | 0.112 |  | Table B11, col (3), row Competent coder x Trt |
| T3 | C |  | Prediction Task Score | Knowledge of GPT’s strengths vs lacking |  | reference | ✓ |  |  |  |  |  |  | Table B12, col (3), row Knowledge of GPT’s strengths x Trt |
| T3 | T1 | C | Prediction Task Score | Knowledge of GPT’s strengths vs lacking |  | main | ✓ |  |  |  | 0.195 ∗∗ | 0.098 | ∗∗ | Table B12, col (3), row Knowledge of GPT’s strengths x Trt |
| T3 | C |  | Prediction Task Score | Overconfident vs not overconfident |  | reference | ✓ |  |  |  |  |  |  | Table B13, col (3), row Overconfident x Trt |
| T3 | T1 | C | Prediction Task Score | Overconfident vs not overconfident |  | main | ✓ |  |  |  | −0.087 | 0.083 |  | Table B13, col (3), row Overconfident x Trt |
| T3 | C |  | Prediction Task Score | Quant Degree vs non-Quant Degree |  | reference | ✓ |  |  |  |  |  |  | Table B14, col (3), row Quant Degree x Trt |
| T3 | T1 | C | Prediction Task Score | Quant Degree vs non-Quant Degree |  | main | ✓ |  |  |  | −0.070 | 0.093 |  | Table B14, col (3), row Quant Degree x Trt |
| T3 | C |  | Process Score | full sample |  | reference | ✓ |  | -0.38 |  |  |  |  | Table B21, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Process Score | full sample |  | main | ✓ |  |  |  | 0.127∗∗∗ | 0.045 | ∗∗∗ | Table B21, col (2), row GenAI Treatment Assigned (Trt) |
| T4 | C |  | Began survey | full sample |  | reference | ✓ | 275 |  |  |  |  |  | Table 1, panel Flow from initial allocation into analysis sample, col Total (N), row began survey |
| T4 | T1 | C | Began survey | full sample |  | main | ✓ | 298 |  |  |  |  | 0.33 | Table 1, panel Flow from initial allocation into analysis sample, col Total (N), row began survey |
| T4 | C |  | Completed first task | full sample |  | reference | ✓ |  | 0.88 |  |  |  |  | Table B5, col (1), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | Completed first task | full sample |  | main | ✓ |  |  |  | 0.026 | 0.026 |  | Table B5, col (1), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | Completed first task | full sample |  | supporting |  | 270 |  |  |  |  | 0.19 | Table 1, panel Flow from initial allocation into analysis sample, col Total (N), row completed first task |
| T4 | C |  | Completed second task | full sample |  | reference | ✓ |  | 0.83 |  |  |  |  | Table B5, col (2), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | Completed second task | full sample |  | main | ✓ |  |  |  | 0.043 | 0.03 |  | Table B5, col (2), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | Completed second task | full sample |  | supporting |  | 260 |  |  |  |  | 0.13 | Table 1, panel Flow from initial allocation into analysis sample, col Total (N), row completed second task |

### Checks: 25 failing, 134 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.78 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 78.48 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = -0.26 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = -0.64 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = -0.82 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.85 does not appear in its quote
- **fail** `tasks[1].results[3].stats:mean` number_not_in_quote: mean = 63.34 does not appear in its quote
- **fail** `tasks[1].results[5].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[10].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[25].stats:mean` number_not_in_quote: mean = -0.42 does not appear in its quote
- **fail** `tasks[1].results[27].stats:mean` number_not_in_quote: mean = -0.38 does not appear in its quote
- **fail** `tasks[1].results[29].stats:mean` number_not_in_quote: mean = -0.22 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 0.87 does not appear in its quote
- **fail** `tasks[2].results[3].stats:mean` number_not_in_quote: mean = 68.48 does not appear in its quote
- **fail** `tasks[2].results[5].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[10].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[26].stats:mean` number_not_in_quote: mean = -0.38 does not appear in its quote
- **fail** `tasks[3].results[2].stats:mean` number_not_in_quote: mean = 0.88 does not appear in its quote
- **fail** `tasks[3].results[5].stats:mean` number_not_in_quote: mean = 0.83 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[2].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[3].arms` n_arm_exceeds_sample: sum of n_arm 986 exceeds sample_size 487
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 369 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 303 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 2.521 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 331 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.0833 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 331 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.0809 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.072 is on the cited page but not in the quote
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
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 327 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:se` number_on_page_not_in_quote: se = 2.407 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 357 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = 0.0439 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 357 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = 0.0437 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:se` number_on_page_not_in_quote: se = 0.048 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:se` number_on_page_not_in_quote: se = 0.057 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 333 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[1].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[28].effect:se` number_on_page_not_in_quote: se = 0.029 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 364 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:se` number_on_page_not_in_quote: se = 0.035 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (5 in r2); arms 3 of 3; outcomes 18 of 19
- estimands: 61 in both runs, 20 only here, 10 only in r2
- estimates: 27 stable, 15 with a differing field, 14 without a counterpart in r2, 0 extra in r2 (1 matched by their cell under another estimand)
- design cells equal: study 14/14, tasks 12/16, arms 88/88
- design cells over 0 runs and the primary: 114 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[18]`: estimate est_15_1: run r2 gives mean_ref=-0.63
- `tasks[0].results[20]`: estimate est_16_1: run r2 gives mean_ref=-0.63
- `tasks[0].results[22]`: estimate est_17_1: run r2 gives mean_ref=-0.63
- `tasks[0].results[24]`: estimate est_18_1: run r2 gives mean_ref=-0.63
- `tasks[0].results[26]`: estimate est_19_1: run r2 gives mean_ref=-0.63
- `tasks[1].results[16]`: estimate est_43_1: run r2 gives mean_ref=-0.32
- `tasks[1].results[18]`: estimate est_44_1: run r2 gives mean_ref=-0.32
- `tasks[1].results[20]`: estimate est_45_1: run r2 gives mean_ref=-0.32
- `tasks[1].results[22]`: estimate est_46_1: run r2 gives mean_ref=-0.32
- `tasks[1].results[24]`: estimate est_47_1: run r2 gives mean_ref=-0.32
- `tasks[2].results[17]`: estimate est_71_1: run r2 gives mean_ref=-0.43
- `tasks[2].results[19]`: estimate est_72_1: run r2 gives mean_ref=-0.43
- `tasks[2].results[21]`: estimate est_73_1: run r2 gives mean_ref=-0.43
- `tasks[2].results[23]`: estimate est_74_1: run r2 gives mean_ref=-0.43
- `tasks[2].results[25]`: estimate est_75_1: run r2 gives mean_ref=-0.43
- `tasks`: 4 tasks in the primary run, 5 in run r2
- `tasks[1].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[2].task_label`: 'forecasting' by 2 of 3 readings; also data_analysis (1)
- `tasks[3].task_label`: 'other' by 2 of 3 readings; also data_analysis (1)
- `tasks[3].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 15 (1)
