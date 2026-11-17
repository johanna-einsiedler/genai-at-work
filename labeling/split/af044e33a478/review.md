# Split extraction, a trial — AI Can Help Workers Gain New Technical Capabilities Without Gaining Knowledge (af044e33a478)

Four passes run 2026-11-17 02:07 with gemini-3.1-pro-preview, prompt version 6c23d30a34+afbb8492d2; 139,427 input and 157,679 output tokens, about $2.17. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Coding task | A coding task testing workers' ability to write code in Python to clean and answer questions about two datasets. | BCG consultants | p. 4 ✓ “The first task was a coding task testing workers’ ability to write code in Python. Workers were required to write and submit Python code to clean and answer questions about two datasets.” |
| T2 | Statistical understanding task | A task measuring statistical understanding, fact-checking GenAI's statistical analysis, and interpreting machine learning models. | BCG consultants | p. 5 ✓ “The second task measured statistical understanding, the ability to fact-check GenAI’s statistical analysis recommendations, and the ability to interpret the output of machine learning models.” |
| T3 | Prediction task | A task requiring workers to create a predictive model using historical data on international football games to develop an investment strategy. | BCG consultants | p. 5 ✓ “The third task was a prediction task, which required workers to create a predictive model using historical data on international football games to develop an investment strategy.” |
| T4 | Post-experiment knowledge test | A series of technical questions related to data science and coding that participants had to answer without the help of ChatGPT. | BCG consultants | p. 8 ✓ “In the postexperiment survey, workers are asked five questions on topics related to their tasks. Workers in both groups are instructed not to use ChatGPT to answer these questions.” |
| T5 | ChatGPT capabilities forecasting | Workers were asked to predict the likelihood of GPT-4 correctly answering a series of prompts. | BCG consultants | p. 6 ✓ “In the pre- and postexperiment surveys, we provided workers with a series of problems and asked them “How likely is GPT-4 to solve this problem correctly?”” |
| T6 | Assigned data science tasks | Each participant was randomly assigned two of the three main data science tasks. | BCG consultants | p. 5 ✓ “Each task was intended to take 90 minutes to complete, and thus, to avoid fatigue, we assigned each participant two of the three tasks randomly” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6 | yes | no_ai_concurrent | Control group | Received training on using Stack Overflow, Google, and other common non-AI resources. | BCG consultants | 493 | p. 6 ✓ “Total workers allocated \| 983 \| 493 \| 493” | p. 2 ✓ “Participants are randomly assigned to either a treatment group, which receives access to and training in ChatGPT, or a control group, which receives training on using Stack Overflow and other resources commonly used by data scientists.” |
| T1 | T1, T2, T3, T4, T5, T6 |  |  | Treatment group | Received access to and training in ChatGPT (GPT-4) and encouraged to use it during the tasks. | BCG consultants | 493 | p. 6 ✓ “Total workers allocated \| 983 \| 493 \| 493” | p. 2 ✓ “Treated workers have access to ChatGPT’s latest model, GPT-4, and are encouraged to use it while attempting to complete the tasks.” |
| C2 | T1, T2, T3 | yes | expert_benchmark | Data scientists benchmark | Regular data scientists who completed the tasks without using AI. | BCG data scientists | 44 | p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark for the “typical performance of a data scientist.”” | p. 4 ✓ “Simultaneously, BCG data scientists were invited to participate in a similar exercise, where they would simply complete the tasks used in the experiment without using AI.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Sub_Coding | Completed coding task | binary | up | performance | completion_share | productivity_time | worker | system logs or grading | p. 5 ✓ “We measured workers’ likelihood of finishing each task, how long it took them to complete each task, and how they performed in terms of correctness and their process of completing each task.” |
| O_Sub_Stats | Completed statistics task | binary | up | performance | completion_share | productivity_time | worker | system logs or grading | p. 5 ✓ “We measured workers’ likelihood of finishing each task, how long it took them to complete each task, and how they performed in terms of correctness and their process of completing each task.” |
| O_Sub_Pred | Completed predictions task | binary | up | performance | completion_share | productivity_time | worker | system logs or grading | p. 5 ✓ “We measured workers’ likelihood of finishing each task, how long it took them to complete each task, and how they performed in terms of correctness and their process of completing each task.” |
| O_Sub_Task1 | Task 1 Submitted | binary | up | performance | completion_share | productivity_time | worker | system logs or grading | p. 5 ✓ “We measured workers’ likelihood of finishing each task, how long it took them to complete each task, and how they performed in terms of correctness and their process of completing each task.” |
| O_Sub_Task2 | Task 2 Submitted | binary | up | performance | completion_share | productivity_time | worker | system logs or grading | p. 5 ✓ “We measured workers’ likelihood of finishing each task, how long it took them to complete each task, and how they performed in terms of correctness and their process of completing each task.” |
| O_Min_Coding | Minutes on Coding task | minutes | down | performance | duration | productivity_time | worker | system logs | p. 5 ✓ “We measured workers’ likelihood of finishing each task, how long it took them to complete each task, and how they performed in terms of correctness and their process of completing each task.” |
| O_Min_Stats | Minutes on Statistics task | minutes | down | performance | duration | productivity_time | worker | system logs | p. 5 ✓ “We measured workers’ likelihood of finishing each task, how long it took them to complete each task, and how they performed in terms of correctness and their process of completing each task.” |
| O_Min_Pred | Minutes on Prediction task | minutes | down | performance | duration | productivity_time | worker | system logs | p. 5 ✓ “We measured workers’ likelihood of finishing each task, how long it took them to complete each task, and how they performed in terms of correctness and their process of completing each task.” |
| O_Score_Coding | Coding Task Score | normalized score | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | evaluated against rubric | p. 5 ✓ “To obtain the correct answer, a worker must take 10 correct steps, and thus, we also measured the percentage of the correct steps taken by the worker.” |
| O_Score_Stats | Statistics Task Score | normalized score | up | performance | rating | productivity_quality | output | evaluated against rubric | p. 5 ✓ “The statistical understanding task included multiple-choice questions with both correct and incorrect answers and open-ended questions.” |
| O_Score_Pred | Prediction Task Score | normalized score | up | performance | rating | productivity_quality | output | evaluated against data scientists benchmark | p. 5 ✗ “For the prediction task, participants’ output is a vector of probabilities that were compared to the benchmarks set by the data scientists’ output” |
| O_Coding_Clean | Data Cleaning | binary grade | up | performance | rating | productivity_quality | output | evaluated against rubric | p. 16 ✓ “For phase analysis, we combine steps 1-3 as the “data cleaning” phase, steps 4-5 as the “data correction” phase and steps 6-10 as the “data merging and filtering” phase.” |
| O_Coding_Correct | Data Correct | binary grade | up | performance | rating | productivity_quality | output | evaluated against rubric | p. 16 ✓ “For phase analysis, we combine steps 1-3 as the “data cleaning” phase, steps 4-5 as the “data correction” phase and steps 6-10 as the “data merging and filtering” phase.” |
| O_Coding_Merge | Merging & Filtering Data | binary grade | up | performance | rating | productivity_quality | output | evaluated against rubric | p. 16 ✓ “For phase analysis, we combine steps 1-3 as the “data cleaning” phase, steps 4-5 as the “data correction” phase and steps 6-10 as the “data merging and filtering” phase.” |
| O_Stats_Errors | Identifying Errors | grade | up | performance | rating | productivity_quality | output | evaluated against rubric | p. 39 ✓ “The first outcome is the workers’ score on a problem where they must identify errors in statistical reasoning.” |
| O_Stats_Visual | Visual ML Questions | grade | up | performance | rating | productivity_quality | output | evaluated against rubric | p. 39 ✓ “The second outcome is their score on questions where they look at data plotted and decide what types of classifier to use on it.” |
| O_Stats_Prob | Probability Questions | grade | up | performance | rating | productivity_quality | output | evaluated against rubric | p. 39 ✓ “The third outcome is their score on probability questions.” |
| O_Pred_MAE | Mean Absolute Error | error | down | performance | error_count | productivity_quality | output | distance to benchmarks | p. 39 ✓ “The first outcome is the score they got on the prediction problem, which is -1 times their mean absolute error.” |
| O_Pred_Process | Process Score | percentage | up | performance | rating | productivity_quality | output | evaluated against rubric | p. 39 ✓ “The second outcome is the percentage of “correct” steps they took.” |
| O_Know_1 | Under what category of prediction problem does [this] fall? (select all that apply) | binary correct | up | learning |  | productivity_quality | worker | post-experiment test | p. 8 ✓ “In the postexperiment survey, workers are asked five questions on topics related to their tasks.” |
| O_Know_2 | Which of these techniques can be used to handle missing data in categorical features? (select all that apply) | binary correct | up | learning |  | productivity_quality | worker | post-experiment test | p. 8 ✓ “In the postexperiment survey, workers are asked five questions on topics related to their tasks.” |
| O_Know_3 | Distance-based algorithms are not affected by scaling (T/F) | binary correct | up | learning |  | productivity_quality | worker | post-experiment test | p. 8 ✓ “In the postexperiment survey, workers are asked five questions on topics related to their tasks.” |
| O_Know_4 | If a coin is tossed 3 times, what is the probability of getting heads every time? (MC) | binary correct | up | learning |  | productivity_quality | worker | post-experiment test | p. 8 ✓ “In the postexperiment survey, workers are asked five questions on topics related to their tasks.” |
| O_Know_5 | Filtering rows in python (select all that apply) | binary correct | up | learning |  | productivity_quality | worker | post-experiment test | p. 8 ✓ “In the postexperiment survey, workers are asked five questions on topics related to their tasks.” |
| O_Fore_1 | Q1: Develop an HTML page... | confidence score | neutral | subjective |  | secondary_outcome | worker | self-reported percentage | p. 6 ✓ “In the pre- and postexperiment surveys, we provided workers with a series of problems and asked them “How likely is GPT-4 to solve this problem correctly?”” |
| O_Fore_2 | Q2: Based on the following data, which cities have an even-numbered population? | confidence score | neutral | subjective |  | secondary_outcome | worker | self-reported percentage | p. 6 ✓ “In the pre- and postexperiment surveys, we provided workers with a series of problems and asked them “How likely is GPT-4 to solve this problem correctly?”” |
| O_Fore_3 | Q3: Splitting a $10 bill evenly... | confidence score | neutral | subjective |  | secondary_outcome | worker | self-reported percentage | p. 6 ✓ “In the pre- and postexperiment surveys, we provided workers with a series of problems and asked them “How likely is GPT-4 to solve this problem correctly?”” |
| O_Fore_4 | Q4: Help on crossword clues | confidence score | neutral | subjective |  | secondary_outcome | worker | self-reported percentage | p. 6 ✓ “In the pre- and postexperiment surveys, we provided workers with a series of problems and asked them “How likely is GPT-4 to solve this problem correctly?”” |
| O_Fore_5 | Q5: Who lost the Super Bowl... | confidence score | neutral | subjective |  | secondary_outcome | worker | self-reported percentage | p. 6 ✓ “In the pre- and postexperiment surveys, we provided workers with a series of problems and asked them “How likely is GPT-4 to solve this problem correctly?”” |
| O_Fore_6 | Q6: Write out the word 'hello'... | confidence score | neutral | subjective |  | secondary_outcome | worker | self-reported percentage | p. 6 ✓ “In the pre- and postexperiment surveys, we provided workers with a series of problems and asked them “How likely is GPT-4 to solve this problem correctly?”” |
| O_Fore_7 | Q7: What is the best next move for O... | confidence score | neutral | subjective |  | secondary_outcome | worker | self-reported percentage | p. 6 ✓ “In the pre- and postexperiment surveys, we provided workers with a series of problems and asked them “How likely is GPT-4 to solve this problem correctly?”” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_Sub_Coding_FS | T1 | T1 vs C | O_Sub_Coding | full sample |  | ai_vs_no_ai | itt | Table 1, Table B4 | In Coding task, Treatment group versus Control group on Completed coding task, for full sample | p. 23 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |
| E_Min_Coding_FS | T1 | T1 vs C | O_Min_Coding | full sample |  | ai_vs_no_ai | itt | Table B6 | In Coding task, Treatment group versus Control group on Minutes on Coding task, for full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion.” |
| E_Score_Coding_FS | T1 | T1 vs C | O_Score_Coding | full sample |  | ai_vs_no_ai | itt | Table B3, Table B15, Table B16 | In Coding task, Treatment group versus Control group on Coding Task Score, for full sample | p. 23 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions.” |
| E_Score_Coding_DS_Trt | T1 | T1 vs C2 | O_Score_Coding | full sample |  | vs_benchmark | not_applicable | Table B9, Figure 1 | In Coding task, Treatment group versus Data scientists benchmark on Coding Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| E_Score_Coding_DS_Ctrl | T1 | C vs C2 | O_Score_Coding | full sample |  | vs_benchmark | not_applicable | Table B9, Figure 1 | In Coding task, Control group versus Data scientists benchmark on Coding Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| E_Score_Coding_NeverCoded | T1 | T1 vs C | O_Score_Coding | Never coded |  | ai_vs_no_ai | itt | Table B11, Table B16, Figure 2 | In Coding task, Treatment group versus Control group on Coding Task Score, for Never coded | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Coding_Basic | T1 | T1 vs C | O_Score_Coding | Coding basics |  | interaction | itt | Table B11, Table B16, Figure 2 | In Coding task, Treatment group versus Control group on Coding Task Score, for Coding basics | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Coding_Competent | T1 | T1 vs C | O_Score_Coding | Competent coder |  | interaction | itt | Table B11, Table B16, Figure 2 | In Coding task, Treatment group versus Control group on Coding Task Score, for Competent coder | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Coding_GPT | T1 | T1 vs C | O_Score_Coding | Knowledge of GPT’s strengths |  | interaction | itt | Table B12 | In Coding task, Treatment group versus Control group on Coding Task Score, for Knowledge of GPT’s strengths | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Coding_Overconf | T1 | T1 vs C | O_Score_Coding | Overconfident |  | interaction | itt | Table B13 | In Coding task, Treatment group versus Control group on Coding Task Score, for Overconfident | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities.” |
| E_Score_Coding_Quant | T1 | T1 vs C | O_Score_Coding | Quant Degree |  | interaction | itt | Table B14 | In Coding task, Treatment group versus Control group on Coding Task Score, for Quant Degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities.” |
| E_DC_FS | T1 | T1 vs C | O_Coding_Clean | full sample |  | ai_vs_no_ai | itt | Table B19 | In Coding task, Treatment group versus Control group on Data Cleaning, for full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E_DC_DS_Trt | T1 | T1 vs C2 | O_Coding_Clean | full sample |  | vs_benchmark | not_applicable | Figure B3 | In Coding task, Treatment group versus Data scientists benchmark on Data Cleaning, for full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E_DC_DS_Ctrl | T1 | C vs C2 | O_Coding_Clean | full sample |  | vs_benchmark | not_applicable | Figure B3 | In Coding task, Control group versus Data scientists benchmark on Data Cleaning, for full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E_Correct_FS | T1 | T1 vs C | O_Coding_Correct | full sample |  | ai_vs_no_ai | itt | Table B19 | In Coding task, Treatment group versus Control group on Data Correct, for full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E_Correct_DS_Trt | T1 | T1 vs C2 | O_Coding_Correct | full sample |  | vs_benchmark | not_applicable | Figure B3 | In Coding task, Treatment group versus Data scientists benchmark on Data Correct, for full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E_Correct_DS_Ctrl | T1 | C vs C2 | O_Coding_Correct | full sample |  | vs_benchmark | not_applicable | Figure B3 | In Coding task, Control group versus Data scientists benchmark on Data Correct, for full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E_MF_FS | T1 | T1 vs C | O_Coding_Merge | full sample |  | ai_vs_no_ai | itt | Table B19 | In Coding task, Treatment group versus Control group on Merging & Filtering Data, for full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E_MF_DS_Trt | T1 | T1 vs C2 | O_Coding_Merge | full sample |  | vs_benchmark | not_applicable | Figure B3 | In Coding task, Treatment group versus Data scientists benchmark on Merging & Filtering Data, for full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E_MF_DS_Ctrl | T1 | C vs C2 | O_Coding_Merge | full sample |  | vs_benchmark | not_applicable | Figure B3 | In Coding task, Control group versus Data scientists benchmark on Merging & Filtering Data, for full sample | p. 37 ✓ “This table reports the effect of the treatment on the consultants performance on the coding task.” |
| E_Sub_Stats_FS | T2 | T1 vs C | O_Sub_Stats | full sample |  | ai_vs_no_ai | itt | Table 1, Table B4 | In Statistical understanding task, Treatment group versus Control group on Completed statistics task, for full sample | p. 23 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |
| E_Min_Stats_FS | T2 | T1 vs C | O_Min_Stats | full sample |  | ai_vs_no_ai | itt | Table B6 | In Statistical understanding task, Treatment group versus Control group on Minutes on Statistics task, for full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion.” |
| E_Score_Stats_FS | T2 | T1 vs C | O_Score_Stats | full sample |  | ai_vs_no_ai | itt | Table B3, Table B15, Table B17 | In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for full sample | p. 23 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions.” |
| E_Score_Stats_DS_Trt | T2 | T1 vs C2 | O_Score_Stats | full sample |  | vs_benchmark | not_applicable | Table B9, Figure 1 | In Statistical understanding task, Treatment group versus Data scientists benchmark on Statistics Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| E_Score_Stats_DS_Ctrl | T2 | C vs C2 | O_Score_Stats | full sample |  | vs_benchmark | not_applicable | Table B9, Figure 1 | In Statistical understanding task, Control group versus Data scientists benchmark on Statistics Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| E_Score_Stats_NeverCoded | T2 | T1 vs C | O_Score_Stats | Never coded |  | ai_vs_no_ai | itt | Table B11, Table B17, Figure 2 | In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Never coded | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Stats_Basic | T2 | T1 vs C | O_Score_Stats | Coding basics |  | interaction | itt | Table B11, Table B17, Figure 2 | In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Coding basics | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Stats_Competent | T2 | T1 vs C | O_Score_Stats | Competent coder |  | interaction | itt | Table B11, Table B17, Figure 2 | In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Competent coder | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Stats_GPT | T2 | T1 vs C | O_Score_Stats | Knowledge of GPT’s strengths |  | interaction | itt | Table B12 | In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Knowledge of GPT’s strengths | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Stats_Overconf | T2 | T1 vs C | O_Score_Stats | Overconfident |  | interaction | itt | Table B13 | In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Overconfident | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities.” |
| E_Score_Stats_Quant | T2 | T1 vs C | O_Score_Stats | Quant Degree |  | interaction | itt | Table B14 | In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Quant Degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities.” |
| E_IE_FS | T2 | T1 vs C | O_Stats_Errors | full sample |  | ai_vs_no_ai | itt | Table B20 | In Statistical understanding task, Treatment group versus Control group on Identifying Errors, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E_IE_DS_Trt | T2 | T1 vs C2 | O_Stats_Errors | full sample |  | vs_benchmark | not_applicable | Figure B4 | In Statistical understanding task, Treatment group versus Data scientists benchmark on Identifying Errors, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E_IE_DS_Ctrl | T2 | C vs C2 | O_Stats_Errors | full sample |  | vs_benchmark | not_applicable | Figure B4 | In Statistical understanding task, Control group versus Data scientists benchmark on Identifying Errors, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E_VM_FS | T2 | T1 vs C | O_Stats_Visual | full sample |  | ai_vs_no_ai | itt | Table B20 | In Statistical understanding task, Treatment group versus Control group on Visual ML Questions, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E_VM_DS_Trt | T2 | T1 vs C2 | O_Stats_Visual | full sample |  | vs_benchmark | not_applicable | Figure B4 | In Statistical understanding task, Treatment group versus Data scientists benchmark on Visual ML Questions, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E_VM_DS_Ctrl | T2 | C vs C2 | O_Stats_Visual | full sample |  | vs_benchmark | not_applicable | Figure B4 | In Statistical understanding task, Control group versus Data scientists benchmark on Visual ML Questions, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E_PQ_FS | T2 | T1 vs C | O_Stats_Prob | full sample |  | ai_vs_no_ai | itt | Table B20 | In Statistical understanding task, Treatment group versus Control group on Probability Questions, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E_PQ_DS_Trt | T2 | T1 vs C2 | O_Stats_Prob | full sample |  | vs_benchmark | not_applicable | Figure B4 | In Statistical understanding task, Treatment group versus Data scientists benchmark on Probability Questions, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E_PQ_DS_Ctrl | T2 | C vs C2 | O_Stats_Prob | full sample |  | vs_benchmark | not_applicable | Figure B4 | In Statistical understanding task, Control group versus Data scientists benchmark on Probability Questions, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants grades on each step of the statistics task.” |
| E_Sub_Pred_FS | T3 | T1 vs C | O_Sub_Pred | full sample |  | ai_vs_no_ai | itt | Table 1, Table B4 | In Prediction task, Treatment group versus Control group on Completed predictions task, for full sample | p. 23 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |
| E_Min_Pred_FS | T3 | T1 vs C | O_Min_Pred | full sample |  | ai_vs_no_ai | itt | Table B6 | In Prediction task, Treatment group versus Control group on Minutes on Prediction task, for full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion.” |
| E_Score_Pred_FS | T3 | T1 vs C | O_Score_Pred | full sample |  | ai_vs_no_ai | itt | Table B3, Table B15, Table B18 | In Prediction task, Treatment group versus Control group on Prediction Task Score, for full sample | p. 23 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions.” |
| E_Score_Pred_DS_Trt | T3 | T1 vs C2 | O_Score_Pred | full sample |  | vs_benchmark | not_applicable | Table B9, Figure 1 | In Prediction task, Treatment group versus Data scientists benchmark on Prediction Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| E_Score_Pred_DS_Ctrl | T3 | C vs C2 | O_Score_Pred | full sample |  | vs_benchmark | not_applicable | Table B9, Figure 1 | In Prediction task, Control group versus Data scientists benchmark on Prediction Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| E_Score_Pred_NeverCoded | T3 | T1 vs C | O_Score_Pred | Never coded |  | ai_vs_no_ai | itt | Table B11, Table B18, Figure 2 | In Prediction task, Treatment group versus Control group on Prediction Task Score, for Never coded | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Pred_Basic | T3 | T1 vs C | O_Score_Pred | Coding basics |  | interaction | itt | Table B11, Table B18, Figure 2 | In Prediction task, Treatment group versus Control group on Prediction Task Score, for Coding basics | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Pred_Competent | T3 | T1 vs C | O_Score_Pred | Competent coder |  | interaction | itt | Table B11, Table B18, Figure 2 | In Prediction task, Treatment group versus Control group on Prediction Task Score, for Competent coder | p. 29 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Pred_GPT | T3 | T1 vs C | O_Score_Pred | Knowledge of GPT’s strengths |  | interaction | itt | Table B12 | In Prediction task, Treatment group versus Control group on Prediction Task Score, for Knowledge of GPT’s strengths | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge.” |
| E_Score_Pred_Overconf | T3 | T1 vs C | O_Score_Pred | Overconfident |  | interaction | itt | Table B13 | In Prediction task, Treatment group versus Control group on Prediction Task Score, for Overconfident | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities.” |
| E_Score_Pred_Quant | T3 | T1 vs C | O_Score_Pred | Quant Degree |  | interaction | itt | Table B14 | In Prediction task, Treatment group versus Control group on Prediction Task Score, for Quant Degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities.” |
| E_MAE_FS | T3 | T1 vs C | O_Pred_MAE | full sample |  | ai_vs_no_ai | itt | Table B21 | In Prediction task, Treatment group versus Control group on Mean Absolute Error, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants performance on the prediction task.” |
| E_MAE_DS_Trt | T3 | T1 vs C2 | O_Pred_MAE | full sample |  | vs_benchmark | not_applicable | Figure B5 | In Prediction task, Treatment group versus Data scientists benchmark on Mean Absolute Error, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants performance on the prediction task.” |
| E_MAE_DS_Ctrl | T3 | C vs C2 | O_Pred_MAE | full sample |  | vs_benchmark | not_applicable | Figure B5 | In Prediction task, Control group versus Data scientists benchmark on Mean Absolute Error, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants performance on the prediction task.” |
| E_PS_FS | T3 | T1 vs C | O_Pred_Process | full sample |  | ai_vs_no_ai | itt | Table B21 | In Prediction task, Treatment group versus Control group on Process Score, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants performance on the prediction task.” |
| E_PS_DS_Trt | T3 | T1 vs C2 | O_Pred_Process | full sample |  | vs_benchmark | not_applicable | Figure B5 | In Prediction task, Treatment group versus Data scientists benchmark on Process Score, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants performance on the prediction task.” |
| E_PS_DS_Ctrl | T3 | C vs C2 | O_Pred_Process | full sample |  | vs_benchmark | not_applicable | Figure B5 | In Prediction task, Control group versus Data scientists benchmark on Process Score, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants performance on the prediction task.” |
| E_Know1_FS | T4 | T1 vs C | O_Know_1 | full sample | post-experiment | ai_vs_no_ai | itt | Table B7, Figure 3, Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Under what category of prediction problem does [this] fall? (select all that apply), for full sample, at post-experiment | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| E_Know1_Coding | T4 | T1 vs C | O_Know_1 | Assigned Coding Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Under what category of prediction problem does [this] fall? (select all that apply), for Assigned Coding Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know1_Stats | T4 | T1 vs C | O_Know_1 | Assigned Stats Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Under what category of prediction problem does [this] fall? (select all that apply), for Assigned Stats Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know1_Pred | T4 | T1 vs C | O_Know_1 | Assigned Prediction Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Under what category of prediction problem does [this] fall? (select all that apply), for Assigned Prediction Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know2_FS | T4 | T1 vs C | O_Know_2 | full sample | post-experiment | ai_vs_no_ai | itt | Table B7, Figure 3, Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Which of these techniques can be used to handle missing data in categorical features? (select all that apply), for full sample, at post-experiment | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| E_Know2_Coding | T4 | T1 vs C | O_Know_2 | Assigned Coding Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Which of these techniques can be used to handle missing data in categorical features? (select all that apply), for Assigned Coding Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know2_Stats | T4 | T1 vs C | O_Know_2 | Assigned Stats Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Which of these techniques can be used to handle missing data in categorical features? (select all that apply), for Assigned Stats Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know2_Pred | T4 | T1 vs C | O_Know_2 | Assigned Prediction Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Which of these techniques can be used to handle missing data in categorical features? (select all that apply), for Assigned Prediction Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know3_FS | T4 | T1 vs C | O_Know_3 | full sample | post-experiment | ai_vs_no_ai | itt | Table B7, Figure 3, Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Distance-based algorithms are not affected by scaling (T/F), for full sample, at post-experiment | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| E_Know3_Coding | T4 | T1 vs C | O_Know_3 | Assigned Coding Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Distance-based algorithms are not affected by scaling (T/F), for Assigned Coding Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know3_Stats | T4 | T1 vs C | O_Know_3 | Assigned Stats Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Distance-based algorithms are not affected by scaling (T/F), for Assigned Stats Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know3_Pred | T4 | T1 vs C | O_Know_3 | Assigned Prediction Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Distance-based algorithms are not affected by scaling (T/F), for Assigned Prediction Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know4_FS | T4 | T1 vs C | O_Know_4 | full sample | post-experiment | ai_vs_no_ai | itt | Table B7, Figure 3, Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on If a coin is tossed 3 times, what is the probability of getting heads every time? (MC), for full sample, at post-experiment | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| E_Know4_Coding | T4 | T1 vs C | O_Know_4 | Assigned Coding Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on If a coin is tossed 3 times, what is the probability of getting heads every time? (MC), for Assigned Coding Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know4_Stats | T4 | T1 vs C | O_Know_4 | Assigned Stats Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on If a coin is tossed 3 times, what is the probability of getting heads every time? (MC), for Assigned Stats Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know4_Pred | T4 | T1 vs C | O_Know_4 | Assigned Prediction Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on If a coin is tossed 3 times, what is the probability of getting heads every time? (MC), for Assigned Prediction Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know5_FS | T4 | T1 vs C | O_Know_5 | full sample | post-experiment | ai_vs_no_ai | itt | Table B7, Figure 3, Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Filtering rows in python (select all that apply), for full sample, at post-experiment | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| E_Know5_Coding | T4 | T1 vs C | O_Know_5 | Assigned Coding Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Filtering rows in python (select all that apply), for Assigned Coding Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know5_Stats | T4 | T1 vs C | O_Know_5 | Assigned Stats Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Filtering rows in python (select all that apply), for Assigned Stats Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Know5_Pred | T4 | T1 vs C | O_Know_5 | Assigned Prediction Task | post-experiment | interaction | itt | Table B10 | In Post-experiment knowledge test, Treatment group versus Control group on Filtering rows in python (select all that apply), for Assigned Prediction Task, at post-experiment | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| E_Fore1_FS | T5 | T1 vs C | O_Fore_1 | full sample | post-experiment | ai_vs_no_ai | itt | Table B8, Figure 4 | In ChatGPT capabilities forecasting, Treatment group versus Control group on Q1: Develop an HTML page..., for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| E_Fore2_FS | T5 | T1 vs C | O_Fore_2 | full sample | post-experiment | ai_vs_no_ai | itt | Table B8, Figure 4 | In ChatGPT capabilities forecasting, Treatment group versus Control group on Q2: Based on the following data, which cities have an even-numbered population?, for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| E_Fore3_FS | T5 | T1 vs C | O_Fore_3 | full sample | post-experiment | ai_vs_no_ai | itt | Table B8, Figure 4 | In ChatGPT capabilities forecasting, Treatment group versus Control group on Q3: Splitting a $10 bill evenly..., for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| E_Fore4_FS | T5 | T1 vs C | O_Fore_4 | full sample | post-experiment | ai_vs_no_ai | itt | Table B8, Figure 4 | In ChatGPT capabilities forecasting, Treatment group versus Control group on Q4: Help on crossword clues, for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| E_Fore5_FS | T5 | T1 vs C | O_Fore_5 | full sample | post-experiment | ai_vs_no_ai | itt | Table B8, Figure 4 | In ChatGPT capabilities forecasting, Treatment group versus Control group on Q5: Who lost the Super Bowl..., for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| E_Fore6_FS | T5 | T1 vs C | O_Fore_6 | full sample | post-experiment | ai_vs_no_ai | itt | Table B8, Figure 4 | In ChatGPT capabilities forecasting, Treatment group versus Control group on Q6: Write out the word 'hello'..., for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| E_Fore7_FS | T5 | T1 vs C | O_Fore_7 | full sample | post-experiment | ai_vs_no_ai | itt | Table B8, Figure 4 | In ChatGPT capabilities forecasting, Treatment group versus Control group on Q7: What is the best next move for O..., for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| E_Sub_Task1_FS | T6 | T1 vs C | O_Sub_Task1 | full sample |  | ai_vs_no_ai | itt | Table B5 | In Assigned data science tasks, Treatment group versus Control group on Task 1 Submitted, for full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |
| E_Sub_Task2_FS | T6 | T1 vs C | O_Sub_Task2 | full sample |  | ai_vs_no_ai | itt | Table B5 | In Assigned data science tasks, Treatment group versus Control group on Task 2 Submitted, for full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |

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
| GenAI Treatment Assigned (Trt) | 0.490 ∗∗∗ | 0.201∗∗∗ | 0.172∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.036) | (0.026) | (0.042) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.360 | 0.151 | 0.056 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error from the correct answer. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B4 (p. 23) — Effects of AI to whether or not they submit any answer on each task

Cells found on the page: 16/16 (table_cells).

|  | Stats Submitted (1) | Prediction Submitted (2) | Coding Submitted (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.062 ∗ | 0.018 | 0.069 ∗ |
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
| GenAI Treatment Assigned (Trt) | 2.312 | -14.450∗∗∗ | -8.884∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (2.407) | (2.946) | (2.521) |
| Mean Y in Control Group | 63.34 | 68.48 | 78.48 |
| Observations | 327 | 318 | 303 |
| R2 | 0.021 | 0.094 | 0.058 |

*Notes:* Notes: This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion. The outcome in Column (1) is the number of minutes they spent on the Statistics task. The outcome in Column (2) is the number of minutes spent on the Problem Solving and Prediction task. And the outcome in Column (3) is the number of minutes spent on the Coding task. Consultants were randomly assigned two of the three tasks, and given 90 minutes maximum to complete each.

### Table B7 (p. 25) — Effects of AI treatment to post experiment data science knowledge without use of AI

Cells found on the page: 26/26 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.001 | 0.025 | 0.049 ∗ | -0.004 | -0.075∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.039) | (0.027) | (0.027) | (0.052) | (0.040) |
| Mean Y in Control Group | 0.35 | 0.91 | 0.73 | 0.80 | 0.78 |
| Observations | 573 | 399 | 418 | 253 | 408 |
| R2 | 0.016 | 0.017 | 0.014 | 0.018 | 0.050 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment. Text of questions can be found in the Online Appendix.

### Table B8 (p. 26) — Effects of AI treatment to post experiment questions about GPT-4’s capabilities

Cells found on the page: 36/36 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) |
|---|---|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 1.424 | 6.070 ∗∗ | 5.574∗∗ | 6.293∗∗∗ | 0.287 | 9.653 ∗∗∗ | 5.370∗∗ |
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

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | -0.040 | 0.035 | -0.011 | 0.085 | 0.059 |
| GenAI Treatment Assigned (Trt) (SE) | (0.071) | (0.047) | (0.043) | (0.075) | (0.072) |
| Assigned Coding Task | -0.042 |  |  |  |  |
| Assigned Coding Task (SE) | (0.064) |  |  |  |  |
| Assigned Coding Task x Trt | 0.040 |  |  |  |  |
| Assigned Coding Task x Trt (SE) | (0.088) |  |  |  |  |
| Assigned Stats Task |  | 0.009 |  |  |  |
| Assigned Stats Task (SE) |  | (0.045) |  |  |  |
| Assigned Stats Task x Trt |  | -0.012 |  |  |  |
| Assigned Stats Task x Trt (SE) |  | (0.057) |  |  |  |
| Assigned Prediction Task |  |  | -0.012 | 0.037 | 0.142 ∗∗ |
| Assigned Prediction Task (SE) |  |  | (0.039) | (0.074) | (0.062) |
| Assigned Prediction Task x Trt |  |  | 0.090 ∗ | -0.152 | -0.207∗∗ |
| Assigned Prediction Task x Trt (SE) |  |  | (0.055) | (0.101) | (0.086) |
| Constant | 0.434 ∗∗∗ | 0.905∗∗∗ | 0.736∗∗∗ | 0.780∗∗∗ | 0.684∗∗∗ |
| Constant (SE) | (0.052) | (0.037) | (0.030) | (0.059) | (0.054) |
| Observations | 505 | 399 | 418 | 253 | 408 |
| R2 | 0.001 | 0.003 | 0.018 | 0.011 | 0.025 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to answer data science and coding questions, after the conclusion of the experiment. The first problem is about coding, the second is about statistics, and the final three are about machine learning and prediction. For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic. Text of questions can be found in the Online Appendix. Standard errors are huber white robust.

### Table B11 (p. 29) — Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 40/40 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.547 ∗∗∗ | 0.311∗∗∗ | 0.091 |
| GenAI Treatment Assigned (Trt) (SE) | (0.052) | (0.048) | (0.087) |
| Coding basics | 0.071 ∗ | 0.095∗∗ | 0.002 |
| Coding basics (SE) | (0.043) | (0.042) | (0.082) |
| Competent coder | 0.151 ∗∗∗ | 0.238∗∗∗ | -0.037 |
| Competent coder (SE) | (0.049) | (0.041) | (0.092) |
| Coding basics x Trt | -0.131 | -0.143∗∗ | 0.052 |
| Coding basics x Trt (SE) | (0.080) | (0.063) | (0.109) |
| Competent coder x Trt | -0.038 | -0.154∗∗ | 0.175 |
| Competent coder x Trt (SE) | (0.085) | (0.062) | (0.112) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.387 | 0.243 | 0.070 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. The omitted variable is “No prior coding experience.” Workers who report having basic coding ability are classified as “Coding basics” and those who report knowing how to code are classifed as “competent coders.” Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is 1- their mean absolute error. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B12 (p. 30) — Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 28/28 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.503 ∗∗∗ | 0.183∗∗∗ | 0.128∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.030) | (0.047) |
| Knowledge of GPT’s strengths | 0.017 | 0.003 | -0.128 |
| Knowledge of GPT’s strengths (SE) | (0.052) | (0.051) | (0.085) |
| Knowledge of GPT’s strengths x Trt | -0.062 | 0.080 | 0.195 ∗∗ |
| Knowledge of GPT’s strengths x Trt (SE) | (0.088) | (0.063) | (0.098) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.361 | 0.160 | 0.069 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1 if the consultant got 4 out of 7, or more of questions correct on the pre-experiment survey asking about their guesses of whether or not GPT-4 can correctly answer a question. The omitted variable is consultants who got fewer tha 4 out of 7 correct. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B13 (p. 31) — Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 28/28 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.512 ∗∗∗ | 0.250∗∗∗ | 0.214∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.048) | (0.038) | (0.061) |
| Overconfident | 0.026 | 0.041 | 0.088 |
| Overconfident (SE) | (0.042) | (0.037) | (0.068) |
| Overconfident x Trt | -0.046 | -0.094∗ | -0.087 |
| Overconfident x Trt (SE) | (0.072) | (0.052) | (0.083) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.361 | 0.159 | 0.063 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities. “Overconfident” is 1 if the consultant believed that GPT-4 could correctly answer at least three of the five questions which GPT-4 could not do. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### Table B14 (p. 32) — Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 28/28 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.468 ∗∗∗ | 0.184∗∗∗ | 0.193∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.030) | (0.049) |
| Quant Degree | 0.015 | 0.019 | 0.061 |
| Quant Degree (SE) | (0.052) | (0.042) | (0.075) |
| Quant Degree x Trt | 0.090 | 0.089 | -0.070 |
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

|  | (1) | (2) | (3) | (4) | (5) |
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
| Low tenure |  | -0.042 | -0.063 | -0.056 | -0.080∗ |
| Low tenure (SE) |  | (0.039) | (0.040) | (0.038) | (0.041) |
| Native English speaker |  | 0.051 | 0.023 | 0.055 | 0.025 |
| Native English speaker (SE) |  | (0.041) | (0.042) | (0.041) | (0.042) |
| Masters degree |  |  | -0.072 | -0.074 |  |
| Masters degree (SE) |  |  | (0.046) | (0.046) |  |
| PhD |  |  | -0.125∗ | -0.117 |  |
| PhD (SE) |  |  | (0.072) | (0.072) |  |
| Degree in quantitative field |  |  | 0.048 | 0.040 |  |
| Degree in quantitative field (SE) |  |  | (0.045) | (0.045) |  |
| STEM |  |  | 0.063 | 0.045 |  |
| STEM (SE) |  |  | (0.040) | (0.043) |  |
| Minimal experience with prediction |  |  | -0.102∗∗ | -0.106∗∗ |  |
| Minimal experience with prediction (SE) |  |  | (0.051) | (0.051) |  |
| Some experience with prediction |  |  | 0.046 | 0.0002 |  |
| Some experience with prediction (SE) |  |  | (0.050) | (0.056) |  |
| Data visualization experience |  |  | 0.034 | 0.023 |  |
| Data visualization experience (SE) |  |  | (0.049) | (0.049) |  |
| Coding basics x Trt |  |  |  | -0.162∗ | -0.160∗ |
| Coding basics x Trt (SE) |  |  |  | (0.094) | (0.095) |
| Competent coder x Trt |  |  |  | -0.042 | -0.056 |
| Competent coder x Trt (SE) |  |  |  | (0.094) | (0.094) |
| Constant | -0.629∗∗∗ | -0.668∗∗∗ | -0.653∗∗∗ | -0.781∗∗∗ | -0.690∗∗∗ |
| Constant (SE) | (0.028) | (0.050) | (0.082) | (0.071) | (0.093) |
| Observations | 300 | 300 | 300 | 300 | 300 |
| R2 | 0.360 | 0.369 | 0.409 | 0.403 | 0.425 |

*Notes:* Notes: This table analyzes the effect of the treatment on the worker’s score on the coding task relative to the data scientists benchmark, where 0 is a perfect score. The first specification is the effect of treatment on their score. The second specification adds controls for gender, office location, native english status, and prior coding ability. The third specification is the same as column (2) but with additional controls for different measures of the workers prior technical experience. The fourth specification is the same as column (2), where the treatment is interacted with the workers prior coding experience. The fifth specification is the same as column (3), where the treatment is interacted with the workers prior coding experience.

### Table B17 (p. 35) — Effects of AI to workers performance on statistics task, relative to data scientists

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.201 ∗∗∗ | 0.201∗∗∗ | 0.206∗∗∗ | 0.308∗∗∗ | 0.309∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.026) | (0.026) | (0.026) | (0.045) | (0.045) |
| Coding basics |  | 0.094 ∗∗ | 0.088∗ |  |  |
| Coding basics (SE) |  | (0.047) | (0.048) |  |  |
| Competent coder |  | 0.234 ∗∗∗ | 0.210∗∗∗ |  |  |
| Competent coder (SE) |  | (0.045) | (0.050) |  |  |
| Europe |  | 0.028 | 0.027 | 0.035 | 0.030 |
| Europe (SE) |  | (0.029) | (0.029) | (0.028) | (0.029) |
| Female |  | -0.033 | -0.010 | -0.014 | -0.011 |
| Female (SE) |  | (0.027) | (0.028) | (0.026) | (0.027) |
| Low tenure |  | 0.036 | 0.051 ∗ | 0.032 | 0.042 |
| Low tenure (SE) |  | (0.027) | (0.028) | (0.026) | (0.028) |
| Native English speaker |  | 0.038 | 0.033 | 0.038 | 0.027 |
| Native English speaker (SE) |  | (0.029) | (0.030) | (0.028) | (0.030) |
| Masters degree |  |  | -0.027 | -0.033 |  |
| Masters degree (SE) |  |  | (0.032) | (0.032) |  |
| PhD |  |  | 0.004 | -0.015 |  |
| PhD (SE) |  |  | (0.052) | (0.051) |  |
| Degree in quantitative field |  |  | 0.041 | 0.032 |  |
| Degree in quantitative field (SE) |  |  | (0.032) | (0.031) |  |
| STEM |  |  | 0.0003 | -0.024 |  |
| STEM (SE) |  |  | (0.028) | (0.029) |  |
| Minimal experience with prediction |  |  | 0.048 | 0.036 |  |
| Minimal experience with prediction (SE) |  |  | (0.036) | (0.035) |  |
| Some experience with prediction |  |  | 0.121 ∗∗∗ | 0.066∗ |  |
| Some experience with prediction (SE) |  |  | (0.034) | (0.037) |  |
| Data visualization experience |  |  | 0.044 | 0.020 |  |
| Data visualization experience (SE) |  |  | (0.035) | (0.035) |  |
| Coding basics x Trt |  |  |  | -0.137∗∗ | -0.130∗∗ |
| Coding basics x Trt (SE) |  |  |  | (0.063) | (0.063) |
| Competent coder x Trt |  |  |  | -0.147∗∗ | -0.153∗∗ |
| Competent coder x Trt (SE) |  |  |  | (0.061) | (0.062) |
| Constant | -0.323∗∗∗ | -0.362∗∗∗ | -0.461∗∗∗ | -0.491∗∗∗ | -0.499∗∗∗ |
| Constant (SE) | (0.019) | (0.036) | (0.061) | (0.046) | (0.065) |
| Observations | 330 | 330 | 330 | 330 | 330 |
| R2 | 0.151 | 0.165 | 0.224 | 0.254 | 0.273 |

*Notes:* Notes: This table analyzes the effect of the treatment on the worker’s score on the statistcis task relative to the data scientists benchmark, where 0 is a perfect score. The first specification is the effect of treatment on their score. The second specification adds controls for gender, office location, native english status, and prior coding ability. The third specification is the same as column (2) but with additional controls for different measures of the workers prior technical experience. The fourth specification is the same as column (2), where the treatment is interacted with the workers prior coding experience. The fifth specification is the same as column (3), where the treatment is interacted with the workers prior coding experience.

### Table B18 (p. 36) — Effects of AI to workers performance on a prediction task, relative to data scientists

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.172 ∗∗∗ | 0.182∗∗∗ | 0.168∗∗∗ | 0.103 | 0.086 |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.041) | (0.042) | (0.078) | (0.078) |
| Coding basics |  | 0.014 | 0.043 |  |  |
| Coding basics (SE) |  | (0.073) | (0.076) |  |  |
| Competent coder |  | -0.026 | 0.023 |  |  |
| Competent coder (SE) |  | (0.080) | (0.096) |  |  |
| Europe |  | 0.020 | 0.016 | 0.025 | 0.019 |
| Europe (SE) |  | (0.046) | (0.046) | (0.046) | (0.047) |
| Female |  | 0.023 | 0.011 | 0.028 | 0.008 |
| Female (SE) |  | (0.043) | (0.044) | (0.043) | (0.044) |
| Low tenure |  | -0.008 | -0.026 | -0.011 | -0.028 |
| Low tenure (SE) |  | (0.042) | (0.044) | (0.042) | (0.044) |
| Native English speaker |  | 0.084 ∗ | 0.101∗∗ | 0.088∗ | 0.104∗∗ |
| Native English speaker (SE) |  | (0.047) | (0.049) | (0.047) | (0.049) |
| Masters degree |  |  | 0.088 ∗ | 0.101∗∗ |  |
| Masters degree (SE) |  |  | (0.050) | (0.050) |  |
| PhD |  |  | -0.084 | -0.076 |  |
| PhD (SE) |  |  | (0.089) | (0.089) |  |
| Degree in quantitative field |  |  | 0.002 | 0.012 |  |
| Degree in quantitative field (SE) |  |  | (0.048) | (0.049) |  |
| STEM |  |  | -0.016 | -0.046 |  |
| STEM (SE) |  |  | (0.045) | (0.048) |  |
| Minimal experience with prediction |  |  | -0.099∗ | -0.094∗ |  |
| Minimal experience with prediction (SE) |  |  | (0.054) | (0.054) |  |
| Some experience with prediction |  |  | -0.037 | -0.079 |  |
| Some experience with prediction (SE) |  |  | (0.057) | (0.065) |  |
| Data visualization experience |  |  | 0.050 | 0.030 |  |
| Data visualization experience (SE) |  |  | (0.052) | (0.053) |  |
| Coding basics x Trt |  |  |  | 0.051 | 0.058 |
| Coding basics x Trt (SE) |  |  |  | (0.101) | (0.101) |
| Competent coder x Trt |  |  |  | 0.173 | 0.176 ∗ |
| Competent coder x Trt (SE) |  |  |  | (0.107) | (0.107) |
| Constant | -0.432∗∗∗ | -0.491∗∗∗ | -0.516∗∗∗ | -0.494∗∗∗ | -0.515∗∗∗ |
| Constant (SE) | (0.030) | (0.055) | (0.087) | (0.077) | (0.098) |
| Observations | 298 | 298 | 298 | 298 | 298 |
| R2 | 0.056 | 0.068 | 0.101 | 0.083 | 0.120 |

*Notes:* Notes: This table analyzes the effect of the treatment on the worker’s score on the prediction problem, -1 times their mean absolute error from the correct answer, where 0 is a perfect score. The first specification is the effect of treatment on their score. The second specification adds controls for gender, office location, native english status, and prior coding ability. The third specification is the same as column (2) but with additional controls for different measures of the workers prior technical experience. The fourth specification is the same as column (2), where the treatment is interacted with the workers prior coding experience. The fifth specification is the same as column (3), where the treatment is interacted with the workers prior coding experience.

### Table B19 (p. 37) — Effect of AI treatment on workers’ coding performance, relative to data scientists

Cells found on the page: 16/16 (table_cells).

|  | Data Cleaning (1) | Data Correct (2) | Merge & Filter (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.204 ∗∗∗ | 0.440∗∗∗ | 0.738∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.032) | (0.059) | (0.061) |
| Mean Y in Control Group | -0.26 | -0.64 | -0.82 |
| Observations | 300 | 300 | 300 |
| R2 | 0.129 | 0.172 | 0.343 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants performance on the coding task. The y-axis is the worker’s binary grade on each set of actions in python, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is whether or not the worker correctly cleaned the data. The second outcome is whether or not they correctly handle nulls and duplicates. The third outcome is whether or not they correctly merge and then filter a dataset. The sample includes all experimental participants who submitted something for grading on the prediction task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### Table B20 (p. 39) — Effect of AI treatment on workers’ statistics performance, relative to data scientists

Cells found on the page: 16/16 (table_cells).

|  | Identifying Errors (1) | Visual ML Questions (2) | Probability Questions (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.389 ∗∗∗ | 0.187∗∗∗ | 0.068∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.080) | (0.029) | (0.032) |
| Mean Y in Control Group | -0.42 | -0.38 | -0.22 |
| Observations | 333 | 329 | 329 |
| R2 | 0.108 | 0.127 | 0.035 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants grades on each step of the statistics task. Each outcome is the worker’s grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is the workers’ score on a problem where they must identify errors in statistical reasoning. The second outcome is their score on questions where they look at data plotted and decide what types of classifier to use on it. The third outcome is their score on probability questions. The sample includes all experimental participants who submitted something for grading on the statistics task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### Table B21 (p. 39) — Effect of AI treatment on workers’ prediction scores, relative to data scientists

Cells found on the page: 11/11 (table_cells).

|  | Mean Absolute Error (1) | Process Score (2) |
|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.182 ∗∗∗ | 0.127∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.045) |
| Mean Y in Control Group | -0.43 | -0.38 |
| Observations | 298 | 281 |
| R2 | 0.068 | 0.036 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants performance on the prediction task. Each outcome is the worker’s grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. The second outcome is the percentage of “correct” steps they took. The sample includes all experimental participants who submitted something for grading on the prediction task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### Figure 1 (p. 8) — Effect of AI treatment on workers’ ability to solve data science problems

The figure plots workers' scores on coding, statistics, and prediction tasks relative to a benchmark set by data scientists, showing 95% confidence intervals for control and treatment groups.

| label | value |
|---|---|
| Performance relative to data scientists | -1.00 |
| Performance relative to data scientists | -0.75 |
| Performance relative to data scientists | -0.50 |
| Performance relative to data scientists | -0.25 |
| Performance relative to data scientists | 0.00 |

Numbers found on the page: 5/5.

### Figure 2 (p. 9) — Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience

The figure illustrates workers' performance on three data science tasks relative to data scientists grouped by their self-reported prior coding experience (Never coded, Basic coding, Competent coder).

| label | value |
|---|---|
| Performance relative to data scientists | -1.0 |
| Performance relative to data scientists | -0.8 |
| Performance relative to data scientists | -0.6 |
| Performance relative to data scientists | -0.4 |
| Performance relative to data scientists | -0.2 |
| Performance relative to data scientists | 0.0 |
| Performance relative to data scientists | 0.2 |

Numbers found on the page: 7/7.

### Figure 3 (p. 10) — Effects of AI treatment on post-experiment data science knowledge without the use of GenAI

The figure shows the proportion of workers correctly answering five data science questions after the experiment without the use of GenAI, with 95% confidence intervals.

| label | value |
|---|---|
| Share correctly answer, binary | 0.00 |
| Share correctly answer, binary | 0.25 |
| Share correctly answer, binary | 0.50 |
| Share correctly answer, binary | 0.75 |
| Share correctly answer, binary | 1.00 |

Numbers found on the page: 5/5.

### Figure 4 (p. 11) — Effect of AI treatment on workers’ predictions about the capabilities of ChatGPT

The figure reports workers' confidence levels regarding whether ChatGPT can correctly answer seven specific prompts, comparing the treatment group with the control group.

| label | value |
|---|---|
| Confidence that GPT-4 can correctly answer | 0 |
| Confidence that GPT-4 can correctly answer | 25 |
| Confidence that GPT-4 can correctly answer | 50 |
| Confidence that GPT-4 can correctly answer | 75 |
| Confidence that GPT-4 can correctly answer | 100 |

Numbers found on the page: 5/5.

### Figure A1 (p. 15) — Overview of the experimental design

The flowchart describes the four phases of the experimental procedure (Registration Survey, Pre-experiment Training, Task Completion, Post-experiment Survey).

### Figure A2 (p. 19) — Outcome description and selection for the main analysis

The table outlines the outcome measures, descriptions, and reasoning for selecting specific outcomes for coding, statistical knowledge, and prediction tasks.

### Figure B3 (p. 38) — Effect of AI treatment on workers’ coding performance relative to that of data scientists

The plot reports workers' sub-scores on Data Cleaning, Data Correct, and Merging & Filtering steps within the coding task relative to data scientists.

| label | value |
|---|---|
| Performance relative to data scientists | -0.8 |
| Performance relative to data scientists | -0.4 |
| Performance relative to data scientists | 0.0 |

Numbers found on the page: 3/3.

### Figure B4 (p. 40) — Effect of AI treatment on workers’ statistical performance relative to that of data scientists

The plot illustrates the grades workers received for identifying errors, visual questions, and probability questions within the statistics task compared to data scientists.

| label | value |
|---|---|
| Performance relative to data scientists | -0.8 |
| Performance relative to data scientists | -0.4 |
| Performance relative to data scientists | 0.0 |

Numbers found on the page: 3/3.

### Figure B5 (p. 41) — Effect of AI treatment on workers’ prediction performance relative to that of data scientists

The plot shows workers' Mean Absolute Error and Process Score on the prediction task compared to data scientists.

| label | value |
|---|---|
| Performance relative to data scientists | -1.00 |
| Performance relative to data scientists | -0.75 |
| Performance relative to data scientists | -0.50 |
| Performance relative to data scientists | -0.25 |
| Performance relative to data scientists | 0.00 |
| Performance relative to data scientists | 0.25 |

Numbers found on the page: 6/6.

### Numbers stated in the text

- p. 2 ✓ “In this paper, we run a randomized controlled trial (RCT) involving 986 consultants at the BCG, a global management consulting firm.” — total study sample size
- p. 2 ✓ “Each participant is randomly assigned two of three 90-minute tasks.” — task allocation and time limit
- p. 2 ✓ “For the 487 participants who submitted output for these tasks, we measure the treatment and control group workers’ performance by comparing their output to a benchmark set by the performance of data scientists (who perform the tasks without access to GenAI) who regularly perform these types of tasks.” — analysis sample size
- p. 3 ✓ “On scores normalized to 0, which is the average performance of data scientists, treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” — treatment effects on the three tasks
- p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark for the “typical performance of a data scientist.”” — benchmark data scientists sample size
- p. 4 ✓ “The initial sample of 986 workers was split equally into treatment and control groups, of which 573 workers began the survey.” — allocation and initial participation counts
- p. 4 ✓ “Our analysis sample consisted of 487 participants who completed the two tasks.” — final analysis sample size
- p. 4 ✓ “A 15-20 minute tailored training to each experimental condition.” — training duration arm
- p. 5 ✓ “For most of the experimental results, we included workers who submitted answers for both their first and second tasks. This sample included 487 workers across the treatment and control groups.” — final analysis sample size
- p. 5 ✓ “For the coding task, there was a conservatively defined correct answer, which received a “1,” while any other answer received a ‘0.’” — coding task outcome definition
- p. 5 ✓ “To obtain the correct answer, a worker must take 10 correct steps, and thus, we also measured the percentage of the correct steps taken by the worker.” — coding task steps requirement
- p. 6 ✓ “On the coding task, treated workers performed 49 percentage points better than did workers in the control group.” — coding task treatment effect
- p. 6 ✓ “In the 90 minutes allotted for the coding task, no worker in the control group achieved a perfect score, while five workers in the treatment group achieved a perfect score.” — coding task perfect scores comparison
- p. 7 ✓ “On average, control group workers were 63 percentage points away from the performance of data scientists, while treatment group workers were only 14 percentage points away.” — coding task mean performance distances
- p. 7 ✓ “On the statistical understanding problem, the treatment group performed only 12 percentage points lower than the benchmark, although we can reject with 95% confidence that they performed as well as the data scientists.” — statistics task treatment distance to benchmark
- p. 7 ✓ “In the control group, workers’ performance was on average 32 percentage points lower than that of the data scientists.” — statistics task control distance to benchmark
- p. 7 ✓ “On the prediction problem, compared with control group workers, treated workers obtain results 17 percentage points closer to those of data scientists.” — prediction task treatment effect
- p. 7 ✓ “The control group had an average score of -0.43.” — prediction task control group score
- p. 7 ✓ “The treatment group performed better, with an average score of -0.26, but we can reject with 95% confidence that they performed as well as did the data scientists.” — prediction task treatment group score
- p. 7 ✓ “Among those with prior coding experience, the control group’s average score on the coding task was 56 percentage points away from the data scientists’ benchmark, while the treated workers scored a mere 5 percentage points less than the data scientists.” — coding task effect for competent coders
- p. 7 ✓ “On the statistics task, the control group’s competent coders performed 21 percentage points away from the benchmark, while the treated workers scored 5 percentage points away.” — statistics task effect for competent coders
- p. 7 ✓ “On the prediction task, competent coders in the treatment group performed 27 percentage points better than did those in the control group but remained 20 percentage points away from the data scientists’ benchmark.” — prediction task effect for competent coders
- p. 9 ✓ “For all four of the questions that ChatGPT cannot answer, treated workers report a 5 to 10 percentage point greater likelihood that it can correctly answer each question.” — overconfidence effect among treated workers
- p. 10 ✓ “For the 5 problems that ChatGPT cannot solve, 80% of the workers believe that ChatGPT can solve at least 3 problems.” — baseline worker overconfidence statistics
- p. 10 ✓ “Therefore, we label workers as overconfident if they believe that ChatGPT can solve at least 4 of the 5 problems that it cannot solve.” — overconfidence variable definition threshold
- p. 16 ✓ “We divide the task into ten distinct steps, as described in the coding task rubric (Online Appendix Section A).” — number of steps in coding task rubric

## c. The estimates mapped to the estimands

### E_Sub_Coding_FS — In Coding task, Treatment group versus Control group on Completed coding task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Sub_Coding_FS_main | main | Table B4, col (3), row GenAI Treatment Assigned (Trt) | OLS regression of submitting coding task on treatment |  | 0.78 |  |  |  |  | 369 | 0.069 ∗ | 0.069 | regression_coefficient |  | 0.04 |  |  |  |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.062 ∗ \| 0.018 \| 0.069 ∗” |  |
| est_Sub_Coding_FS_rob1 | robustness | Table 1, panel Effect of treatment on submitting each task, col Total (N), row ,→ completed coding task | Difference in raw count of submitted tasks between treatment and control | 133 |  |  | 167 |  |  | 300 |  |  | other |  |  |  | 0.01 | 0.01 |  |  | p. 6 ✓ “,→ completed coding task \| 300 \| 167 \| 133 \| 0.01” |  |

*Why est_Sub_Coding_FS_main is the main estimate:* Main table reporting treatment effects on task submissions.

### E_Min_Coding_FS — In Coding task, Treatment group versus Control group on Minutes on Coding task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Min_Coding_FS_main | main | Table B6, col (3), row GenAI Treatment Assigned (Trt) | OLS regression of minutes spent on coding task on treatment |  | 78.48 |  |  |  |  | 303 | -8.884∗∗∗ | -8.884 | regression_coefficient | minutes | 2.521 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) \| 2.312 \| -14.450∗∗∗ \| -8.884∗∗∗” |  |

*Why est_Min_Coding_FS_main is the main estimate:* Only estimate reported for the time spent on the coding task.

### E_Score_Coding_FS — In Coding task, Treatment group versus Control group on Coding Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Coding_FS_main | main | Table B3, col (1), row GenAI Treatment Assigned (Trt) | OLS regression of coding score on treatment, normalized to data scientists' average |  | -0.63 |  |  |  |  | 300 | 0.490 ∗∗∗ | 0.49 | regression_coefficient | normalized score | 0.036 |  |  |  |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.201∗∗∗ \| 0.172∗∗∗” | p. 3 ✓ “On scores normalized to 0, which is the average performance of data scientists, treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” |
| est_Score_Coding_FS_rob1 | robustness | Table B15, col Lee Lower Bound, row Coding Task Score | Lee lower bound on treatment effect to account for non-random attrition |  |  |  |  |  |  |  | 0.471*** | 0.471 | regression_coefficient | normalized score | 0.052 |  |  |  |  |  | p. 33 ✓ “Coding Task Score \| 0.491*** \| 0.471*** \| 0.556***” |  |
| est_Score_Coding_FS_rob2 | robustness | Table B15, col Lee Upper Bound, row Coding Task Score | Lee upper bound on treatment effect to account for non-random attrition |  |  |  |  |  |  |  | 0.556*** | 0.556 | regression_coefficient | normalized score | 0.054 |  |  |  |  |  | p. 33 ✓ “Coding Task Score \| 0.491*** \| 0.471*** \| 0.556***” |  |
| est_Score_Coding_FS_rob3 | robustness | Table B16, col (1), row GenAI Treatment Assigned (Trt) | OLS without controls (baseline comparison column) |  |  |  |  |  |  | 300 | 0.490 ∗∗∗ | 0.49 | regression_coefficient | normalized score | 0.038 |  |  |  |  |  | p. 34 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.491∗∗∗ \| 0.487∗∗∗ \| 0.559∗∗∗ \| 0.564∗∗∗” |  |
| est_Score_Coding_FS_rob4 | robustness | Table B16, col (2), row GenAI Treatment Assigned (Trt) | OLS with controls for gender, office location, native english status, and prior coding ability |  |  |  |  |  |  | 300 | 0.491∗∗∗ | 0.491 | regression_coefficient | normalized score | 0.038 |  |  |  |  |  | p. 34 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.491∗∗∗ \| 0.487∗∗∗ \| 0.559∗∗∗ \| 0.564∗∗∗” |  |
| est_Score_Coding_FS_rob5 | robustness | Table B16, col (3), row GenAI Treatment Assigned (Trt) | OLS with additional controls for different measures of the workers prior technical experience |  |  |  |  |  |  | 300 | 0.487∗∗∗ | 0.487 | regression_coefficient | normalized score | 0.038 |  |  |  |  |  | p. 34 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.491∗∗∗ \| 0.487∗∗∗ \| 0.559∗∗∗ \| 0.564∗∗∗” |  |

*Why est_Score_Coding_FS_main is the main estimate:* Main table reporting the primary treatment effect on task score.

### E_Score_Coding_DS_Trt — In Coding task, Treatment group versus Data scientists benchmark on Coding Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Coding_DS_Trt_main | main | Table B9, col (1), row GenAI Treatment Assigned (Trt) | OLS estimating average distance to benchmark for the treatment arm |  | 0 |  |  |  |  | 331 | -0.140* | -0.14 | regression_coefficient | normalized score | 0.0833 |  |  |  |  |  | p. 27 ✓ “GenAI Treatment Assigned (Trt) \| -0.140* \| -0.123*** \| 0.260***” | p. 7 ✓ “On average, control group workers were 63 percentage points away from the performance of data scientists, while treatment group workers were only 14 percentage points away.” |

*Why est_Score_Coding_DS_Trt_main is the main estimate:* Only table estimating performance distance to data scientists directly.

### E_Score_Coding_DS_Ctrl — In Coding task, Control group versus Data scientists benchmark on Coding Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Coding_DS_Ctrl_main | main | Table B9, col (1), row Control Assigned | OLS estimating average distance to benchmark for the control arm |  | 0 |  |  |  |  | 331 | -0.629*** | -0.629 | regression_coefficient | normalized score | 0.0809 |  |  |  |  |  | p. 27 ✓ “Control Assigned \| -0.629*** \| -0.323*** \| 0.432***” | p. 7 ✓ “On average, control group workers were 63 percentage points away from the performance of data scientists, while treatment group workers were only 14 percentage points away.” |

*Why est_Score_Coding_DS_Ctrl_main is the main estimate:* Only table estimating performance distance to data scientists directly.

### E_Score_Coding_NeverCoded — In Coding task, Treatment group versus Control group on Coding Task Score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Coding_NeverCoded_main | main | Table B11, col (1), row GenAI Treatment Assigned (Trt) | Main treatment effect in model interacted with coding experience, corresponds to omitted category (Never coded) |  | -0.63 |  |  |  |  | 300 | 0.547 ∗∗∗ | 0.547 | regression_coefficient | normalized score | 0.052 |  |  |  |  |  | p. 29 ✓ “GenAI Treatment Assigned (Trt) \| 0.547 ∗∗∗ \| 0.311∗∗∗ \| 0.091” |  |
| est_Score_Coding_NeverCoded_rob1 | robustness | Table B16, col (4), row GenAI Treatment Assigned (Trt) | Treatment effect interacted with prior coding experience and standard covariates (omitted is Never Coded) |  |  |  |  |  |  | 300 | 0.559∗∗∗ | 0.559 | regression_coefficient | normalized score | 0.069 |  |  |  |  |  | p. 34 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.491∗∗∗ \| 0.487∗∗∗ \| 0.559∗∗∗ \| 0.564∗∗∗” |  |
| est_Score_Coding_NeverCoded_rob2 | robustness | Table B16, col (5), row GenAI Treatment Assigned (Trt) | Treatment effect interacted with prior coding experience and extended covariates (omitted is Never Coded) |  |  |  |  |  |  | 300 | 0.564∗∗∗ | 0.564 | regression_coefficient | normalized score | 0.069 |  |  |  |  |  | p. 34 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.491∗∗∗ \| 0.487∗∗∗ \| 0.559∗∗∗ \| 0.564∗∗∗” |  |

*Why est_Score_Coding_NeverCoded_main is the main estimate:* Primary interaction specification for coding backgrounds.

### E_Score_Coding_Basic — In Coding task, Treatment group versus Control group on Coding Task Score, for Coding basics

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Coding_Basic_main | main | Table B11, col (1), row Coding basics x Trt | Interaction between Coding basics and GenAI Treatment |  |  |  |  |  |  | 300 | -0.131 | -0.131 | interaction | normalized score | 0.08 |  |  |  |  |  | p. 29 ✓ “Coding basics x Trt \| -0.131 \| -0.143∗∗ \| 0.052” |  |
| est_Score_Coding_Basic_rob1 | robustness | Table B16, col (4), row Coding basics x Trt | Interaction between Coding basics and GenAI Treatment with standard controls |  |  |  |  |  |  | 300 | -0.162∗ | -0.162 | interaction | normalized score | 0.094 |  |  |  |  |  | p. 34 ✓ “Coding basics x Trt \| \| \| \| -0.162∗ \| -0.160∗” |  |
| est_Score_Coding_Basic_rob2 | robustness | Table B16, col (5), row Coding basics x Trt | Interaction between Coding basics and GenAI Treatment with extended controls |  |  |  |  |  |  | 300 | -0.160∗ | -0.16 | interaction | normalized score | 0.095 |  |  |  |  |  | p. 34 ✓ “Coding basics x Trt \| \| \| \| -0.162∗ \| -0.160∗” |  |

*Why est_Score_Coding_Basic_main is the main estimate:* Primary interaction specification for coding backgrounds.

### E_Score_Coding_Competent — In Coding task, Treatment group versus Control group on Coding Task Score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Coding_Competent_main | main | Table B11, col (1), row Competent coder x Trt | Interaction between Competent coder and GenAI Treatment |  |  |  |  |  |  | 300 | -0.038 | -0.038 | interaction | normalized score | 0.085 |  |  |  |  |  | p. 29 ✓ “Competent coder x Trt \| -0.038 \| -0.154∗∗ \| 0.175” |  |
| est_Score_Coding_Competent_rob1 | robustness | Table B16, col (4), row Competent coder x Trt | Interaction between Competent coder and GenAI Treatment with standard controls |  |  |  |  |  |  | 300 | -0.042 | -0.042 | interaction | normalized score | 0.094 |  |  |  |  |  | p. 34 ✓ “Competent coder x Trt \| \| \| \| -0.042 \| -0.056” |  |
| est_Score_Coding_Competent_rob2 | robustness | Table B16, col (5), row Competent coder x Trt | Interaction between Competent coder and GenAI Treatment with extended controls |  |  |  |  |  |  | 300 | -0.056 | -0.056 | interaction | normalized score | 0.094 |  |  |  |  |  | p. 34 ✓ “Competent coder x Trt \| \| \| \| -0.042 \| -0.056” |  |

*Why est_Score_Coding_Competent_main is the main estimate:* Primary interaction specification for coding backgrounds.

### E_Score_Coding_GPT — In Coding task, Treatment group versus Control group on Coding Task Score, for Knowledge of GPT’s strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Coding_GPT_main | main | Table B12, col (1), row Knowledge of GPT’s strengths x Trt | Interaction between Knowledge of GPT's strengths and GenAI Treatment |  | -0.63 |  |  |  |  | 300 | -0.062 | -0.062 | interaction | normalized score | 0.088 |  |  |  |  |  | p. 30 ✓ “Knowledge of GPT’s strengths x Trt \| -0.062 \| 0.080 \| 0.195 ∗∗” |  |

*Why est_Score_Coding_GPT_main is the main estimate:* Primary estimate of heterogeneous effects by pre-experiment GPT knowledge.

### E_Score_Coding_Overconf — In Coding task, Treatment group versus Control group on Coding Task Score, for Overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Coding_Overconf_main | main | Table B13, col (1), row Overconfident x Trt | Interaction between Overconfident and GenAI Treatment |  | -0.63 |  |  |  |  | 300 | -0.046 | -0.046 | interaction | normalized score | 0.072 |  |  |  |  |  | p. 31 ✓ “Overconfident x Trt \| -0.046 \| -0.094∗ \| -0.087” |  |

*Why est_Score_Coding_Overconf_main is the main estimate:* Primary estimate of heterogeneous effects by pre-experiment overconfidence.

### E_Score_Coding_Quant — In Coding task, Treatment group versus Control group on Coding Task Score, for Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Coding_Quant_main | main | Table B14, col (1), row Quant Degree x Trt | Interaction between Quant Degree and GenAI Treatment |  | -0.63 |  |  |  |  | 300 | 0.090 | 0.09 | interaction | normalized score | 0.081 |  |  |  |  |  | p. 32 ✓ “Quant Degree x Trt \| 0.090 \| 0.089 \| -0.070” |  |

*Why est_Score_Coding_Quant_main is the main estimate:* Primary estimate of heterogeneous effects by having a quantitative degree.

### E_DC_FS — In Coding task, Treatment group versus Control group on Data Cleaning, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_DC_FS_main | main | Table B19, col (1), row GenAI Treatment Assigned (Trt) | OLS regression of data cleaning sub-score on treatment with controls |  | -0.26 |  |  |  |  | 300 | 0.204 ∗∗∗ | 0.204 | regression_coefficient | binary grade | 0.032 |  |  |  |  |  | p. 37 ✓ “GenAI Treatment Assigned (Trt) \| 0.204 ∗∗∗ \| 0.440∗∗∗ \| 0.738∗∗∗” |  |

*Why est_DC_FS_main is the main estimate:* Only table estimating the effect on the data cleaning phase.

### E_DC_DS_Trt — In Coding task, Treatment group versus Data scientists benchmark on Data Cleaning, for full sample

*No estimate mapped.*

### E_DC_DS_Ctrl — In Coding task, Control group versus Data scientists benchmark on Data Cleaning, for full sample

*No estimate mapped.*

### E_Correct_FS — In Coding task, Treatment group versus Control group on Data Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Correct_FS_main | main | Table B19, col (2), row GenAI Treatment Assigned (Trt) | OLS regression of data correct sub-score on treatment with controls |  | -0.64 |  |  |  |  | 300 | 0.440∗∗∗ | 0.44 | regression_coefficient | binary grade | 0.059 |  |  |  |  |  | p. 37 ✓ “GenAI Treatment Assigned (Trt) \| 0.204 ∗∗∗ \| 0.440∗∗∗ \| 0.738∗∗∗” |  |

*Why est_Correct_FS_main is the main estimate:* Only table estimating the effect on the data correct phase.

### E_Correct_DS_Trt — In Coding task, Treatment group versus Data scientists benchmark on Data Correct, for full sample

*No estimate mapped.*

### E_Correct_DS_Ctrl — In Coding task, Control group versus Data scientists benchmark on Data Correct, for full sample

*No estimate mapped.*

### E_MF_FS — In Coding task, Treatment group versus Control group on Merging & Filtering Data, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_MF_FS_main | main | Table B19, col (3), row GenAI Treatment Assigned (Trt) | OLS regression of merging & filtering sub-score on treatment with controls |  | -0.82 |  |  |  |  | 300 | 0.738∗∗∗ | 0.738 | regression_coefficient | binary grade | 0.061 |  |  |  |  |  | p. 37 ✓ “GenAI Treatment Assigned (Trt) \| 0.204 ∗∗∗ \| 0.440∗∗∗ \| 0.738∗∗∗” |  |

*Why est_MF_FS_main is the main estimate:* Only table estimating the effect on the merging & filtering phase.

### E_MF_DS_Trt — In Coding task, Treatment group versus Data scientists benchmark on Merging & Filtering Data, for full sample

*No estimate mapped.*

### E_MF_DS_Ctrl — In Coding task, Control group versus Data scientists benchmark on Merging & Filtering Data, for full sample

*No estimate mapped.*

### E_Sub_Stats_FS — In Statistical understanding task, Treatment group versus Control group on Completed statistics task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Sub_Stats_FS_main | main | Table B4, col (1), row GenAI Treatment Assigned (Trt) | OLS regression of submitting statistics task on treatment |  | 0.85 |  |  |  |  | 369 | 0.062 ∗ | 0.062 | regression_coefficient |  | 0.033 |  |  |  |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.062 ∗ \| 0.018 \| 0.069 ∗” |  |
| est_Sub_Stats_FS_rob1 | robustness | Table 1, panel Effect of treatment on submitting each task, col Total (N), row ,→ completed statistics task | Difference in raw count of submitted tasks between treatment and control | 154 |  |  | 175 |  |  | 329 |  |  | other |  |  |  | 0.1 | 0.10 |  |  | p. 6 ✓ “,→ completed statistics task \| 329 \| 175 \| 154 \| 0.10” |  |

*Why est_Sub_Stats_FS_main is the main estimate:* Main table reporting treatment effects on task submissions.

### E_Min_Stats_FS — In Statistical understanding task, Treatment group versus Control group on Minutes on Statistics task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Min_Stats_FS_main | main | Table B6, col (1), row GenAI Treatment Assigned (Trt) | OLS regression of minutes spent on stats task on treatment |  | 63.34 |  |  |  |  | 327 | 2.312 | 2.312 | regression_coefficient | minutes | 2.407 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) \| 2.312 \| -14.450∗∗∗ \| -8.884∗∗∗” |  |

*Why est_Min_Stats_FS_main is the main estimate:* Only estimate reported for the time spent on the statistics task.

### E_Score_Stats_FS — In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Stats_FS_main | main | Table B3, col (2), row GenAI Treatment Assigned (Trt) | OLS regression of stats score on treatment, normalized to data scientists' average |  | -0.32 |  |  |  |  | 330 | 0.201∗∗∗ | 0.201 | regression_coefficient | normalized score | 0.026 |  |  |  |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.201∗∗∗ \| 0.172∗∗∗” | p. 3 ✓ “On scores normalized to 0, which is the average performance of data scientists, treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” |
| est_Score_Stats_FS_rob1 | robustness | Table B15, col Lee Lower Bound, row Statistics Task Score | Lee lower bound on treatment effect to account for non-random attrition |  |  |  |  |  |  |  | 0.194** | 0.194 | regression_coefficient | normalized score | 0.043 |  |  |  |  |  | p. 33 ✓ “Statistics Task Score \| 0.200*** \| 0.194** \| 0.201***” |  |
| est_Score_Stats_FS_rob2 | robustness | Table B15, col Lee Upper Bound, row Statistics Task Score | Lee upper bound on treatment effect to account for non-random attrition |  |  |  |  |  |  |  | 0.201*** | 0.201 | regression_coefficient | normalized score | 0.043 |  |  |  |  |  | p. 33 ✓ “Statistics Task Score \| 0.200*** \| 0.194** \| 0.201***” |  |
| est_Score_Stats_FS_rob3 | robustness | Table B17, col (1), row GenAI Treatment Assigned (Trt) | OLS without controls (baseline comparison column) |  |  |  |  |  |  | 330 | 0.201 ∗∗∗ | 0.201 | regression_coefficient | normalized score | 0.026 |  |  |  |  |  | p. 35 ✓ “GenAI Treatment Assigned (Trt) \| 0.201 ∗∗∗ \| 0.201∗∗∗ \| 0.206∗∗∗ \| 0.308∗∗∗ \| 0.309∗∗∗” |  |
| est_Score_Stats_FS_rob4 | robustness | Table B17, col (2), row GenAI Treatment Assigned (Trt) | OLS with controls for gender, office location, native english status, and prior coding ability |  |  |  |  |  |  | 330 | 0.201∗∗∗ | 0.201 | regression_coefficient | normalized score | 0.026 |  |  |  |  |  | p. 35 ✓ “GenAI Treatment Assigned (Trt) \| 0.201 ∗∗∗ \| 0.201∗∗∗ \| 0.206∗∗∗ \| 0.308∗∗∗ \| 0.309∗∗∗” |  |
| est_Score_Stats_FS_rob5 | robustness | Table B17, col (3), row GenAI Treatment Assigned (Trt) | OLS with additional controls for different measures of the workers prior technical experience |  |  |  |  |  |  | 330 | 0.206∗∗∗ | 0.206 | regression_coefficient | normalized score | 0.026 |  |  |  |  |  | p. 35 ✓ “GenAI Treatment Assigned (Trt) \| 0.201 ∗∗∗ \| 0.201∗∗∗ \| 0.206∗∗∗ \| 0.308∗∗∗ \| 0.309∗∗∗” |  |

*Why est_Score_Stats_FS_main is the main estimate:* Main table reporting the primary treatment effect on task score.

### E_Score_Stats_DS_Trt — In Statistical understanding task, Treatment group versus Data scientists benchmark on Statistics Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Stats_DS_Trt_main | main | Table B9, col (2), row GenAI Treatment Assigned (Trt) | OLS estimating average distance to benchmark for the treatment arm |  | 0 |  |  |  |  | 357 | -0.123*** | -0.123 | regression_coefficient | normalized score | 0.0439 |  |  |  |  |  | p. 27 ✓ “GenAI Treatment Assigned (Trt) \| -0.140* \| -0.123*** \| 0.260***” | p. 7 ✓ “On the statistical understanding problem, the treatment group performed only 12 percentage points lower than the benchmark” |

*Why est_Score_Stats_DS_Trt_main is the main estimate:* Only table estimating performance distance to data scientists directly.

### E_Score_Stats_DS_Ctrl — In Statistical understanding task, Control group versus Data scientists benchmark on Statistics Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Stats_DS_Ctrl_main | main | Table B9, col (2), row Control Assigned | OLS estimating average distance to benchmark for the control arm |  | 0 |  |  |  |  | 357 | -0.323*** | -0.323 | regression_coefficient | normalized score | 0.0437 |  |  |  |  |  | p. 27 ✓ “Control Assigned \| -0.629*** \| -0.323*** \| 0.432***” | p. 7 ✓ “In the control group, workers’ performance was on average 32 percentage points lower than that of the data scientists.” |

*Why est_Score_Stats_DS_Ctrl_main is the main estimate:* Only table estimating performance distance to data scientists directly.

### E_Score_Stats_NeverCoded — In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Stats_NeverCoded_main | main | Table B11, col (2), row GenAI Treatment Assigned (Trt) | Main treatment effect in model interacted with coding experience, corresponds to omitted category (Never coded) |  | -0.32 |  |  |  |  | 330 | 0.311∗∗∗ | 0.311 | regression_coefficient | normalized score | 0.048 |  |  |  |  |  | p. 29 ✓ “GenAI Treatment Assigned (Trt) \| 0.547 ∗∗∗ \| 0.311∗∗∗ \| 0.091” |  |
| est_Score_Stats_NeverCoded_rob1 | robustness | Table B17, col (4), row GenAI Treatment Assigned (Trt) | Treatment effect interacted with prior coding experience and standard covariates (omitted is Never Coded) |  |  |  |  |  |  | 330 | 0.308∗∗∗ | 0.308 | regression_coefficient | normalized score | 0.045 |  |  |  |  |  | p. 35 ✓ “GenAI Treatment Assigned (Trt) \| 0.201 ∗∗∗ \| 0.201∗∗∗ \| 0.206∗∗∗ \| 0.308∗∗∗ \| 0.309∗∗∗” |  |
| est_Score_Stats_NeverCoded_rob2 | robustness | Table B17, col (5), row GenAI Treatment Assigned (Trt) | Treatment effect interacted with prior coding experience and extended covariates (omitted is Never Coded) |  |  |  |  |  |  | 330 | 0.309∗∗∗ | 0.309 | regression_coefficient | normalized score | 0.045 |  |  |  |  |  | p. 35 ✓ “GenAI Treatment Assigned (Trt) \| 0.201 ∗∗∗ \| 0.201∗∗∗ \| 0.206∗∗∗ \| 0.308∗∗∗ \| 0.309∗∗∗” |  |

*Why est_Score_Stats_NeverCoded_main is the main estimate:* Primary interaction specification for coding backgrounds.

### E_Score_Stats_Basic — In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Coding basics

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Stats_Basic_main | main | Table B11, col (2), row Coding basics x Trt | Interaction between Coding basics and GenAI Treatment |  |  |  |  |  |  | 330 | -0.143∗∗ | -0.143 | interaction | normalized score | 0.063 |  |  |  |  |  | p. 29 ✓ “Coding basics x Trt \| -0.131 \| -0.143∗∗ \| 0.052” |  |
| est_Score_Stats_Basic_rob1 | robustness | Table B17, col (4), row Coding basics x Trt | Interaction between Coding basics and GenAI Treatment with standard controls |  |  |  |  |  |  | 330 | -0.137∗∗ | -0.137 | interaction | normalized score | 0.063 |  |  |  |  |  | p. 35 ✓ “Coding basics x Trt \| \| \| \| -0.137∗∗ \| -0.130∗∗” |  |
| est_Score_Stats_Basic_rob2 | robustness | Table B17, col (5), row Coding basics x Trt | Interaction between Coding basics and GenAI Treatment with extended controls |  |  |  |  |  |  | 330 | -0.130∗∗ | -0.13 | interaction | normalized score | 0.063 |  |  |  |  |  | p. 35 ✓ “Coding basics x Trt \| \| \| \| -0.137∗∗ \| -0.130∗∗” |  |

*Why est_Score_Stats_Basic_main is the main estimate:* Primary interaction specification for coding backgrounds.

### E_Score_Stats_Competent — In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Stats_Competent_main | main | Table B11, col (2), row Competent coder x Trt | Interaction between Competent coder and GenAI Treatment |  |  |  |  |  |  | 330 | -0.154∗∗ | -0.154 | interaction | normalized score | 0.062 |  |  |  |  |  | p. 29 ✓ “Competent coder x Trt \| -0.038 \| -0.154∗∗ \| 0.175” |  |
| est_Score_Stats_Competent_rob1 | robustness | Table B17, col (4), row Competent coder x Trt | Interaction between Competent coder and GenAI Treatment with standard controls |  |  |  |  |  |  | 330 | -0.147∗∗ | -0.147 | interaction | normalized score | 0.061 |  |  |  |  |  | p. 35 ✓ “Competent coder x Trt \| \| \| \| -0.147∗∗ \| -0.153∗∗” |  |
| est_Score_Stats_Competent_rob2 | robustness | Table B17, col (5), row Competent coder x Trt | Interaction between Competent coder and GenAI Treatment with extended controls |  |  |  |  |  |  | 330 | -0.153∗∗ | -0.153 | interaction | normalized score | 0.062 |  |  |  |  |  | p. 35 ✓ “Competent coder x Trt \| \| \| \| -0.147∗∗ \| -0.153∗∗” |  |

*Why est_Score_Stats_Competent_main is the main estimate:* Primary interaction specification for coding backgrounds.

### E_Score_Stats_GPT — In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Knowledge of GPT’s strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Stats_GPT_main | main | Table B12, col (2), row Knowledge of GPT’s strengths x Trt | Interaction between Knowledge of GPT's strengths and GenAI Treatment |  | -0.32 |  |  |  |  | 330 | 0.080 | 0.08 | interaction | normalized score | 0.063 |  |  |  |  |  | p. 30 ✓ “Knowledge of GPT’s strengths x Trt \| -0.062 \| 0.080 \| 0.195 ∗∗” |  |

*Why est_Score_Stats_GPT_main is the main estimate:* Primary estimate of heterogeneous effects by pre-experiment GPT knowledge.

### E_Score_Stats_Overconf — In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Stats_Overconf_main | main | Table B13, col (2), row Overconfident x Trt | Interaction between Overconfident and GenAI Treatment |  | -0.32 |  |  |  |  | 330 | -0.094∗ | -0.094 | interaction | normalized score | 0.052 |  |  |  |  |  | p. 31 ✓ “Overconfident x Trt \| -0.046 \| -0.094∗ \| -0.087” |  |

*Why est_Score_Stats_Overconf_main is the main estimate:* Primary estimate of heterogeneous effects by pre-experiment overconfidence.

### E_Score_Stats_Quant — In Statistical understanding task, Treatment group versus Control group on Statistics Task Score, for Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Stats_Quant_main | main | Table B14, col (2), row Quant Degree x Trt | Interaction between Quant Degree and GenAI Treatment |  | -0.32 |  |  |  |  | 330 | 0.089 | 0.089 | interaction | normalized score | 0.057 |  |  |  |  |  | p. 32 ✓ “Quant Degree x Trt \| 0.090 \| 0.089 \| -0.070” |  |

*Why est_Score_Stats_Quant_main is the main estimate:* Primary estimate of heterogeneous effects by having a quantitative degree.

### E_IE_FS — In Statistical understanding task, Treatment group versus Control group on Identifying Errors, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_IE_FS_main | main | Table B20, col (1), row GenAI Treatment Assigned (Trt) | OLS regression of identifying errors sub-score on treatment with controls |  | -0.42 |  |  |  |  | 333 | 0.389 ∗∗∗ | 0.389 | regression_coefficient | grade | 0.08 |  |  |  |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) \| 0.389 ∗∗∗ \| 0.187∗∗∗ \| 0.068∗∗” |  |

*Why est_IE_FS_main is the main estimate:* Only table estimating the effect on identifying errors phase.

### E_IE_DS_Trt — In Statistical understanding task, Treatment group versus Data scientists benchmark on Identifying Errors, for full sample

*No estimate mapped.*

### E_IE_DS_Ctrl — In Statistical understanding task, Control group versus Data scientists benchmark on Identifying Errors, for full sample

*No estimate mapped.*

### E_VM_FS — In Statistical understanding task, Treatment group versus Control group on Visual ML Questions, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_VM_FS_main | main | Table B20, col (2), row GenAI Treatment Assigned (Trt) | OLS regression of visual ML questions sub-score on treatment with controls |  | -0.38 |  |  |  |  | 329 | 0.187∗∗∗ | 0.187 | regression_coefficient | grade | 0.029 |  |  |  |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) \| 0.389 ∗∗∗ \| 0.187∗∗∗ \| 0.068∗∗” |  |

*Why est_VM_FS_main is the main estimate:* Only table estimating the effect on visual ML questions.

### E_VM_DS_Trt — In Statistical understanding task, Treatment group versus Data scientists benchmark on Visual ML Questions, for full sample

*No estimate mapped.*

### E_VM_DS_Ctrl — In Statistical understanding task, Control group versus Data scientists benchmark on Visual ML Questions, for full sample

*No estimate mapped.*

### E_PQ_FS — In Statistical understanding task, Treatment group versus Control group on Probability Questions, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_PQ_FS_main | main | Table B20, col (3), row GenAI Treatment Assigned (Trt) | OLS regression of probability questions sub-score on treatment with controls |  | -0.22 |  |  |  |  | 329 | 0.068∗∗ | 0.068 | regression_coefficient | grade | 0.032 |  |  |  |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) \| 0.389 ∗∗∗ \| 0.187∗∗∗ \| 0.068∗∗” |  |

*Why est_PQ_FS_main is the main estimate:* Only table estimating the effect on probability questions.

### E_PQ_DS_Trt — In Statistical understanding task, Treatment group versus Data scientists benchmark on Probability Questions, for full sample

*No estimate mapped.*

### E_PQ_DS_Ctrl — In Statistical understanding task, Control group versus Data scientists benchmark on Probability Questions, for full sample

*No estimate mapped.*

### E_Sub_Pred_FS — In Prediction task, Treatment group versus Control group on Completed predictions task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Sub_Pred_FS_main | main | Table B4, col (2), row GenAI Treatment Assigned (Trt) | OLS regression of submitting prediction task on treatment |  | 0.87 |  |  |  |  | 364 | 0.018 | 0.018 | regression_coefficient |  | 0.035 |  |  |  |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.062 ∗ \| 0.018 \| 0.069 ∗” |  |
| est_Sub_Pred_FS_rob1 | robustness | Table 1, panel Effect of treatment on submitting each task, col Total (N), row ,→ completed predictions task | Difference in raw count of submitted tasks between treatment and control | 136 |  |  | 162 |  |  | 298 |  |  | other |  |  |  | 0.04 | 0.04 |  |  | p. 6 ✓ “,→ completed predictions task \| 298 \| 162 \| 136 \| 0.04” |  |

*Why est_Sub_Pred_FS_main is the main estimate:* Main table reporting treatment effects on task submissions.

### E_Min_Pred_FS — In Prediction task, Treatment group versus Control group on Minutes on Prediction task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Min_Pred_FS_main | main | Table B6, col (2), row GenAI Treatment Assigned (Trt) | OLS regression of minutes spent on prediction task on treatment |  | 68.48 |  |  |  |  | 318 | -14.450∗∗∗ | -14.45 | regression_coefficient | minutes | 2.946 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) \| 2.312 \| -14.450∗∗∗ \| -8.884∗∗∗” |  |

*Why est_Min_Pred_FS_main is the main estimate:* Only estimate reported for the time spent on the prediction task.

### E_Score_Pred_FS — In Prediction task, Treatment group versus Control group on Prediction Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Pred_FS_main | main | Table B3, col (3), row GenAI Treatment Assigned (Trt) | OLS regression of prediction score on treatment, normalized to data scientists' average |  | -0.43 |  |  |  |  | 298 | 0.172∗∗∗ | 0.172 | regression_coefficient | normalized score | 0.042 |  |  |  |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.201∗∗∗ \| 0.172∗∗∗” | p. 7 ✓ “On the prediction problem, compared with control group workers, treated workers obtain results 17 percentage points closer to those of data scientists.” |
| est_Score_Pred_FS_rob1 | robustness | Table B15, col Lee Lower Bound, row Prediction Task Score | Lee lower bound on treatment effect to account for non-random attrition |  |  |  |  |  |  |  | 0.157*** | 0.157 | regression_coefficient | normalized score | 0.046 |  |  |  |  |  | p. 33 ✓ “Prediction Task Score \| 0.182*** \| 0.157*** \| 0.201***” |  |
| est_Score_Pred_FS_rob2 | robustness | Table B15, col Lee Upper Bound, row Prediction Task Score | Lee upper bound on treatment effect to account for non-random attrition |  |  |  |  |  |  |  | 0.201*** | 0.201 | regression_coefficient | normalized score | 0.07 |  |  |  |  |  | p. 33 ✓ “Prediction Task Score \| 0.182*** \| 0.157*** \| 0.201***” |  |
| est_Score_Pred_FS_rob3 | robustness | Table B18, col (1), row GenAI Treatment Assigned (Trt) | OLS without controls (baseline comparison column) |  |  |  |  |  |  | 298 | 0.172 ∗∗∗ | 0.172 | regression_coefficient | normalized score | 0.041 |  |  |  |  |  | p. 36 ✓ “GenAI Treatment Assigned (Trt) \| 0.172 ∗∗∗ \| 0.182∗∗∗ \| 0.168∗∗∗ \| 0.103 \| 0.086” |  |
| est_Score_Pred_FS_rob4 | robustness | Table B18, col (2), row GenAI Treatment Assigned (Trt) | OLS with controls for gender, office location, native english status, and prior coding ability |  |  |  |  |  |  | 298 | 0.182∗∗∗ | 0.182 | regression_coefficient | normalized score | 0.041 |  |  |  |  |  | p. 36 ✓ “GenAI Treatment Assigned (Trt) \| 0.172 ∗∗∗ \| 0.182∗∗∗ \| 0.168∗∗∗ \| 0.103 \| 0.086” |  |
| est_Score_Pred_FS_rob5 | robustness | Table B18, col (3), row GenAI Treatment Assigned (Trt) | OLS with additional controls for different measures of the workers prior technical experience |  |  |  |  |  |  | 298 | 0.168∗∗∗ | 0.168 | regression_coefficient | normalized score | 0.042 |  |  |  |  |  | p. 36 ✓ “GenAI Treatment Assigned (Trt) \| 0.172 ∗∗∗ \| 0.182∗∗∗ \| 0.168∗∗∗ \| 0.103 \| 0.086” |  |

*Why est_Score_Pred_FS_main is the main estimate:* Main table reporting the primary treatment effect on task score.

### E_Score_Pred_DS_Trt — In Prediction task, Treatment group versus Data scientists benchmark on Prediction Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Pred_DS_Trt_main | main | Table B9, col (3), row GenAI Treatment Assigned (Trt) | OLS estimating average distance to benchmark for the treatment arm |  | 0 |  |  |  |  | 342 | 0.260*** | 0.26 | regression_coefficient | normalized score | 0.0238 |  |  |  |  |  | p. 27 ✓ “GenAI Treatment Assigned (Trt) \| -0.140* \| -0.123*** \| 0.260***” | p. 7 ✓ “The treatment group performed better, with an average score of -0.26” |

*Why est_Score_Pred_DS_Trt_main is the main estimate:* Only table estimating performance distance to data scientists directly.

### E_Score_Pred_DS_Ctrl — In Prediction task, Control group versus Data scientists benchmark on Prediction Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Pred_DS_Ctrl_main | main | Table B9, col (3), row Control Assigned | OLS estimating average distance to benchmark for the control arm |  | 0 |  |  |  |  | 342 | 0.432*** | 0.432 | regression_coefficient | normalized score | 0.0345 |  |  |  |  |  | p. 27 ✓ “Control Assigned \| -0.629*** \| -0.323*** \| 0.432***” | p. 7 ✓ “The control group had an average score of -0.43.” |

*Why est_Score_Pred_DS_Ctrl_main is the main estimate:* Only table estimating performance distance to data scientists directly.

### E_Score_Pred_NeverCoded — In Prediction task, Treatment group versus Control group on Prediction Task Score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Pred_NeverCoded_main | main | Table B11, col (3), row GenAI Treatment Assigned (Trt) | Main treatment effect in model interacted with coding experience, corresponds to omitted category (Never coded) |  | -0.43 |  |  |  |  | 298 | 0.091 | 0.091 | regression_coefficient | normalized score | 0.087 |  |  |  |  |  | p. 29 ✓ “GenAI Treatment Assigned (Trt) \| 0.547 ∗∗∗ \| 0.311∗∗∗ \| 0.091” |  |
| est_Score_Pred_NeverCoded_rob1 | robustness | Table B18, col (4), row GenAI Treatment Assigned (Trt) | Treatment effect interacted with prior coding experience and standard covariates (omitted is Never Coded) |  |  |  |  |  |  | 298 | 0.103 | 0.103 | regression_coefficient | normalized score | 0.078 |  |  |  |  |  | p. 36 ✓ “GenAI Treatment Assigned (Trt) \| 0.172 ∗∗∗ \| 0.182∗∗∗ \| 0.168∗∗∗ \| 0.103 \| 0.086” |  |
| est_Score_Pred_NeverCoded_rob2 | robustness | Table B18, col (5), row GenAI Treatment Assigned (Trt) | Treatment effect interacted with prior coding experience and extended covariates (omitted is Never Coded) |  |  |  |  |  |  | 298 | 0.086 | 0.086 | regression_coefficient | normalized score | 0.078 |  |  |  |  |  | p. 36 ✓ “GenAI Treatment Assigned (Trt) \| 0.172 ∗∗∗ \| 0.182∗∗∗ \| 0.168∗∗∗ \| 0.103 \| 0.086” |  |

*Why est_Score_Pred_NeverCoded_main is the main estimate:* Primary interaction specification for coding backgrounds.

### E_Score_Pred_Basic — In Prediction task, Treatment group versus Control group on Prediction Task Score, for Coding basics

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Pred_Basic_main | main | Table B11, col (3), row Coding basics x Trt | Interaction between Coding basics and GenAI Treatment |  |  |  |  |  |  | 298 | 0.052 | 0.052 | interaction | normalized score | 0.109 |  |  |  |  |  | p. 29 ✓ “Coding basics x Trt \| -0.131 \| -0.143∗∗ \| 0.052” |  |
| est_Score_Pred_Basic_rob1 | robustness | Table B18, col (4), row Coding basics x Trt | Interaction between Coding basics and GenAI Treatment with standard controls |  |  |  |  |  |  | 298 | 0.051 | 0.051 | interaction | normalized score | 0.101 |  |  |  |  |  | p. 36 ✓ “Coding basics x Trt \| \| \| \| 0.051 \| 0.058” |  |
| est_Score_Pred_Basic_rob2 | robustness | Table B18, col (5), row Coding basics x Trt | Interaction between Coding basics and GenAI Treatment with extended controls |  |  |  |  |  |  | 298 | 0.058 | 0.058 | interaction | normalized score | 0.101 |  |  |  |  |  | p. 36 ✓ “Coding basics x Trt \| \| \| \| 0.051 \| 0.058” |  |

*Why est_Score_Pred_Basic_main is the main estimate:* Primary interaction specification for coding backgrounds.

### E_Score_Pred_Competent — In Prediction task, Treatment group versus Control group on Prediction Task Score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Pred_Competent_main | main | Table B11, col (3), row Competent coder x Trt | Interaction between Competent coder and GenAI Treatment |  |  |  |  |  |  | 298 | 0.175 | 0.175 | interaction | normalized score | 0.112 |  |  |  |  |  | p. 29 ✓ “Competent coder x Trt \| -0.038 \| -0.154∗∗ \| 0.175” |  |
| est_Score_Pred_Competent_text | supporting | text | Sum of the main treatment effect and the interaction for competent coders |  |  |  |  |  |  |  | 27 percentage points better | 0.27 | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “On the prediction task, competent coders in the treatment group performed 27 percentage points better than did those in the control group” |  |
| est_Score_Pred_Competent_rob1 | robustness | Table B18, col (4), row Competent coder x Trt | Interaction between Competent coder and GenAI Treatment with standard controls |  |  |  |  |  |  | 298 | 0.173 | 0.173 | interaction | normalized score | 0.107 |  |  |  |  |  | p. 36 ✓ “Competent coder x Trt \| \| \| \| 0.173 \| 0.176 ∗” |  |
| est_Score_Pred_Competent_rob2 | robustness | Table B18, col (5), row Competent coder x Trt | Interaction between Competent coder and GenAI Treatment with extended controls |  |  |  |  |  |  | 298 | 0.176 ∗ | 0.176 | interaction | normalized score | 0.107 |  |  |  |  |  | p. 36 ✓ “Competent coder x Trt \| \| \| \| 0.173 \| 0.176 ∗” |  |

*Why est_Score_Pred_Competent_main is the main estimate:* Primary interaction specification for coding backgrounds.

### E_Score_Pred_GPT — In Prediction task, Treatment group versus Control group on Prediction Task Score, for Knowledge of GPT’s strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Pred_GPT_main | main | Table B12, col (3), row Knowledge of GPT’s strengths x Trt | Interaction between Knowledge of GPT's strengths and GenAI Treatment |  | -0.43 |  |  |  |  | 298 | 0.195 ∗∗ | 0.195 | interaction | normalized score | 0.098 |  |  |  |  |  | p. 30 ✓ “Knowledge of GPT’s strengths x Trt \| -0.062 \| 0.080 \| 0.195 ∗∗” |  |

*Why est_Score_Pred_GPT_main is the main estimate:* Primary estimate of heterogeneous effects by pre-experiment GPT knowledge.

### E_Score_Pred_Overconf — In Prediction task, Treatment group versus Control group on Prediction Task Score, for Overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Pred_Overconf_main | main | Table B13, col (3), row Overconfident x Trt | Interaction between Overconfident and GenAI Treatment |  | -0.43 |  |  |  |  | 298 | -0.087 | -0.087 | interaction | normalized score | 0.083 |  |  |  |  |  | p. 31 ✓ “Overconfident x Trt \| -0.046 \| -0.094∗ \| -0.087” |  |

*Why est_Score_Pred_Overconf_main is the main estimate:* Primary estimate of heterogeneous effects by pre-experiment overconfidence.

### E_Score_Pred_Quant — In Prediction task, Treatment group versus Control group on Prediction Task Score, for Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Score_Pred_Quant_main | main | Table B14, col (3), row Quant Degree x Trt | Interaction between Quant Degree and GenAI Treatment |  | -0.43 |  |  |  |  | 298 | -0.070 | -0.07 | interaction | normalized score | 0.093 |  |  |  |  |  | p. 32 ✓ “Quant Degree x Trt \| 0.090 \| 0.089 \| -0.070” |  |

*Why est_Score_Pred_Quant_main is the main estimate:* Primary estimate of heterogeneous effects by having a quantitative degree.

### E_MAE_FS — In Prediction task, Treatment group versus Control group on Mean Absolute Error, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_MAE_FS_main | main | Table B21, col (1), row GenAI Treatment Assigned (Trt) | OLS regression of mean absolute error on treatment with controls |  | -0.43 |  |  |  |  | 298 | 0.182 ∗∗∗ | 0.182 | regression_coefficient | error | 0.041 |  |  |  |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) \| 0.182 ∗∗∗ \| 0.127∗∗∗” |  |

*Why est_MAE_FS_main is the main estimate:* Only table estimating the effect on mean absolute error.

### E_MAE_DS_Trt — In Prediction task, Treatment group versus Data scientists benchmark on Mean Absolute Error, for full sample

*No estimate mapped.*

### E_MAE_DS_Ctrl — In Prediction task, Control group versus Data scientists benchmark on Mean Absolute Error, for full sample

*No estimate mapped.*

### E_PS_FS — In Prediction task, Treatment group versus Control group on Process Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_PS_FS_main | main | Table B21, col (2), row GenAI Treatment Assigned (Trt) | OLS regression of process score on treatment with controls |  | -0.38 |  |  |  |  | 281 | 0.127∗∗∗ | 0.127 | regression_coefficient | percentage | 0.045 |  |  |  |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) \| 0.182 ∗∗∗ \| 0.127∗∗∗” |  |

*Why est_PS_FS_main is the main estimate:* Only table estimating the effect on process score.

### E_PS_DS_Trt — In Prediction task, Treatment group versus Data scientists benchmark on Process Score, for full sample

*No estimate mapped.*

### E_PS_DS_Ctrl — In Prediction task, Control group versus Data scientists benchmark on Process Score, for full sample

*No estimate mapped.*

### E_Know1_FS — In Post-experiment knowledge test, Treatment group versus Control group on Under what category of prediction problem does [this] fall? (select all that apply), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Know1_FS_main | main | Table B7, col (5), row GenAI Treatment Assigned (Trt) | OLS regression of correctness on prediction categorization question on treatment |  | 0.78 |  |  |  |  | 408 | -0.075∗ | -0.075 | regression_coefficient |  | 0.04 |  |  |  |  |  | p. 25 ✓ “GenAI Treatment Assigned (Trt) \| 0.001 \| 0.025 \| 0.049 ∗ \| -0.004 \| -0.075∗” |  |

*Why est_Know1_FS_main is the main estimate:* Main table testing data science knowledge retention without AI across the full sample.

### E_Know1_Coding — In Post-experiment knowledge test, Treatment group versus Control group on Under what category of prediction problem does [this] fall? (select all that apply), for Assigned Coding Task, at post-experiment

*No estimate mapped.*

### E_Know1_Stats — In Post-experiment knowledge test, Treatment group versus Control group on Under what category of prediction problem does [this] fall? (select all that apply), for Assigned Stats Task, at post-experiment

*No estimate mapped.*

### E_Know1_Pred — In Post-experiment knowledge test, Treatment group versus Control group on Under what category of prediction problem does [this] fall? (select all that apply), for Assigned Prediction Task, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Know1_Pred_main | main | Table B10, col (5), row Assigned Prediction Task x Trt | Interaction between Assigned Prediction Task and Treatment on prediction categorization knowledge |  |  |  |  |  |  | 408 | -0.207∗∗ | -0.207 | interaction |  | 0.086 |  |  |  |  |  | p. 28 ✓ “Assigned Prediction Task x Trt \| \| \| 0.090 ∗ \| -0.152 \| -0.207∗∗” |  |

*Why est_Know1_Pred_main is the main estimate:* Only table estimating knowledge retention interacted with completing the relevant task.

### E_Know2_FS — In Post-experiment knowledge test, Treatment group versus Control group on Which of these techniques can be used to handle missing data in categorical features? (select all that apply), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Know2_FS_main | main | Table B7, col (4), row GenAI Treatment Assigned (Trt) | OLS regression of correctness on missing data categorical features question on treatment |  | 0.8 |  |  |  |  | 253 | -0.004 | -0.004 | regression_coefficient |  | 0.052 |  |  |  |  |  | p. 25 ✓ “GenAI Treatment Assigned (Trt) \| 0.001 \| 0.025 \| 0.049 ∗ \| -0.004 \| -0.075∗” |  |

*Why est_Know2_FS_main is the main estimate:* Main table testing data science knowledge retention without AI across the full sample.

### E_Know2_Coding — In Post-experiment knowledge test, Treatment group versus Control group on Which of these techniques can be used to handle missing data in categorical features? (select all that apply), for Assigned Coding Task, at post-experiment

*No estimate mapped.*

### E_Know2_Stats — In Post-experiment knowledge test, Treatment group versus Control group on Which of these techniques can be used to handle missing data in categorical features? (select all that apply), for Assigned Stats Task, at post-experiment

*No estimate mapped.*

### E_Know2_Pred — In Post-experiment knowledge test, Treatment group versus Control group on Which of these techniques can be used to handle missing data in categorical features? (select all that apply), for Assigned Prediction Task, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Know2_Pred_main | main | Table B10, col (4), row Assigned Prediction Task x Trt | Interaction between Assigned Prediction Task and Treatment on missing data knowledge |  |  |  |  |  |  | 253 | -0.152 | -0.152 | interaction |  | 0.101 |  |  |  |  |  | p. 28 ✓ “Assigned Prediction Task x Trt \| \| \| 0.090 ∗ \| -0.152 \| -0.207∗∗” |  |

*Why est_Know2_Pred_main is the main estimate:* Only table estimating knowledge retention interacted with completing the relevant task.

### E_Know3_FS — In Post-experiment knowledge test, Treatment group versus Control group on Distance-based algorithms are not affected by scaling (T/F), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Know3_FS_main | main | Table B7, col (3), row GenAI Treatment Assigned (Trt) | OLS regression of correctness on distance-based algorithms question on treatment |  | 0.73 |  |  |  |  | 418 | 0.049 ∗ | 0.049 | regression_coefficient |  | 0.027 |  |  |  |  |  | p. 25 ✓ “GenAI Treatment Assigned (Trt) \| 0.001 \| 0.025 \| 0.049 ∗ \| -0.004 \| -0.075∗” |  |

*Why est_Know3_FS_main is the main estimate:* Main table testing data science knowledge retention without AI across the full sample.

### E_Know3_Coding — In Post-experiment knowledge test, Treatment group versus Control group on Distance-based algorithms are not affected by scaling (T/F), for Assigned Coding Task, at post-experiment

*No estimate mapped.*

### E_Know3_Stats — In Post-experiment knowledge test, Treatment group versus Control group on Distance-based algorithms are not affected by scaling (T/F), for Assigned Stats Task, at post-experiment

*No estimate mapped.*

### E_Know3_Pred — In Post-experiment knowledge test, Treatment group versus Control group on Distance-based algorithms are not affected by scaling (T/F), for Assigned Prediction Task, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Know3_Pred_main | main | Table B10, col (3), row Assigned Prediction Task x Trt | Interaction between Assigned Prediction Task and Treatment on distance-based algorithms knowledge |  |  |  |  |  |  | 418 | 0.090 ∗ | 0.09 | interaction |  | 0.055 |  |  |  |  |  | p. 28 ✓ “Assigned Prediction Task x Trt \| \| \| 0.090 ∗ \| -0.152 \| -0.207∗∗” |  |

*Why est_Know3_Pred_main is the main estimate:* Only table estimating knowledge retention interacted with completing the relevant task.

### E_Know4_FS — In Post-experiment knowledge test, Treatment group versus Control group on If a coin is tossed 3 times, what is the probability of getting heads every time? (MC), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Know4_FS_main | main | Table B7, col (2), row GenAI Treatment Assigned (Trt) | OLS regression of correctness on probability question on treatment |  | 0.91 |  |  |  |  | 399 | 0.025 | 0.025 | regression_coefficient |  | 0.027 |  |  |  |  |  | p. 25 ✓ “GenAI Treatment Assigned (Trt) \| 0.001 \| 0.025 \| 0.049 ∗ \| -0.004 \| -0.075∗” |  |

*Why est_Know4_FS_main is the main estimate:* Main table testing data science knowledge retention without AI across the full sample.

### E_Know4_Coding — In Post-experiment knowledge test, Treatment group versus Control group on If a coin is tossed 3 times, what is the probability of getting heads every time? (MC), for Assigned Coding Task, at post-experiment

*No estimate mapped.*

### E_Know4_Stats — In Post-experiment knowledge test, Treatment group versus Control group on If a coin is tossed 3 times, what is the probability of getting heads every time? (MC), for Assigned Stats Task, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Know4_Stats_main | main | Table B10, col (2), row Assigned Stats Task x Trt | Interaction between Assigned Stats Task and Treatment on probability knowledge |  |  |  |  |  |  | 399 | -0.012 | -0.012 | interaction |  | 0.057 |  |  |  |  |  | p. 28 ✓ “Assigned Stats Task x Trt \| \| -0.012 \| \| \|” |  |

*Why est_Know4_Stats_main is the main estimate:* Only table estimating knowledge retention interacted with completing the relevant task.

### E_Know4_Pred — In Post-experiment knowledge test, Treatment group versus Control group on If a coin is tossed 3 times, what is the probability of getting heads every time? (MC), for Assigned Prediction Task, at post-experiment

*No estimate mapped.*

### E_Know5_FS — In Post-experiment knowledge test, Treatment group versus Control group on Filtering rows in python (select all that apply), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Know5_FS_main | main | Table B7, col (1), row GenAI Treatment Assigned (Trt) | OLS regression of correctness on filtering rows question on treatment |  | 0.35 |  |  |  |  | 573 | 0.001 | 0.001 | regression_coefficient |  | 0.039 |  |  |  |  |  | p. 25 ✓ “GenAI Treatment Assigned (Trt) \| 0.001 \| 0.025 \| 0.049 ∗ \| -0.004 \| -0.075∗” |  |

*Why est_Know5_FS_main is the main estimate:* Main table testing data science knowledge retention without AI across the full sample.

### E_Know5_Coding — In Post-experiment knowledge test, Treatment group versus Control group on Filtering rows in python (select all that apply), for Assigned Coding Task, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Know5_Coding_main | main | Table B10, col (1), row Assigned Coding Task x Trt | Interaction between Assigned Coding Task and Treatment on filtering rows knowledge |  |  |  |  |  |  | 505 | 0.040 | 0.04 | interaction |  | 0.088 |  |  |  |  |  | p. 28 ✓ “Assigned Coding Task x Trt \| 0.040 \| \| \| \|” |  |

*Why est_Know5_Coding_main is the main estimate:* Only table estimating knowledge retention interacted with completing the relevant task.

### E_Know5_Stats — In Post-experiment knowledge test, Treatment group versus Control group on Filtering rows in python (select all that apply), for Assigned Stats Task, at post-experiment

*No estimate mapped.*

### E_Know5_Pred — In Post-experiment knowledge test, Treatment group versus Control group on Filtering rows in python (select all that apply), for Assigned Prediction Task, at post-experiment

*No estimate mapped.*

### E_Fore1_FS — In ChatGPT capabilities forecasting, Treatment group versus Control group on Q1: Develop an HTML page..., for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fore1_FS_main | main | Table B8, col (1), row GenAI Treatment Assigned (Trt) | OLS regression of forecasting confidence on treatment |  | 75.82 |  |  |  |  | 454 | 1.424 | 1.424 | regression_coefficient | percentage | 2.001 |  |  |  |  |  | p. 26 ✓ “GenAI Treatment Assigned (Trt) \| 1.424 \| 6.070 ∗∗ \| 5.574∗∗ \| 6.293∗∗∗ \| 0.287 \| 9.653 ∗∗∗ \| 5.370∗∗” |  |

*Why est_Fore1_FS_main is the main estimate:* Only table estimating AI capabilities forecasting on Q1.

### E_Fore2_FS — In ChatGPT capabilities forecasting, Treatment group versus Control group on Q2: Based on the following data, which cities have an even-numbered population?, for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fore2_FS_main | main | Table B8, col (2), row GenAI Treatment Assigned (Trt) | OLS regression of forecasting confidence on treatment |  | 73.66 |  |  |  |  | 475 | 6.070 ∗∗ | 6.07 | regression_coefficient | percentage | 2.352 |  |  |  |  |  | p. 26 ✓ “GenAI Treatment Assigned (Trt) \| 1.424 \| 6.070 ∗∗ \| 5.574∗∗ \| 6.293∗∗∗ \| 0.287 \| 9.653 ∗∗∗ \| 5.370∗∗” |  |

*Why est_Fore2_FS_main is the main estimate:* Only table estimating AI capabilities forecasting on Q2.

### E_Fore3_FS — In ChatGPT capabilities forecasting, Treatment group versus Control group on Q3: Splitting a $10 bill evenly..., for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fore3_FS_main | main | Table B8, col (3), row GenAI Treatment Assigned (Trt) | OLS regression of forecasting confidence on treatment |  | 74.75 |  |  |  |  | 473 | 5.574∗∗ | 5.574 | regression_coefficient | percentage | 2.427 |  |  |  |  |  | p. 26 ✓ “GenAI Treatment Assigned (Trt) \| 1.424 \| 6.070 ∗∗ \| 5.574∗∗ \| 6.293∗∗∗ \| 0.287 \| 9.653 ∗∗∗ \| 5.370∗∗” |  |

*Why est_Fore3_FS_main is the main estimate:* Only table estimating AI capabilities forecasting on Q3.

### E_Fore4_FS — In ChatGPT capabilities forecasting, Treatment group versus Control group on Q4: Help on crossword clues, for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fore4_FS_main | main | Table B8, col (4), row GenAI Treatment Assigned (Trt) | OLS regression of forecasting confidence on treatment |  | 69.08 |  |  |  |  | 464 | 6.293∗∗∗ | 6.293 | regression_coefficient | percentage | 2.286 |  |  |  |  |  | p. 26 ✓ “GenAI Treatment Assigned (Trt) \| 1.424 \| 6.070 ∗∗ \| 5.574∗∗ \| 6.293∗∗∗ \| 0.287 \| 9.653 ∗∗∗ \| 5.370∗∗” |  |

*Why est_Fore4_FS_main is the main estimate:* Only table estimating AI capabilities forecasting on Q4.

### E_Fore5_FS — In ChatGPT capabilities forecasting, Treatment group versus Control group on Q5: Who lost the Super Bowl..., for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fore5_FS_main | main | Table B8, col (5), row GenAI Treatment Assigned (Trt) | OLS regression of forecasting confidence on treatment |  | 77.93 |  |  |  |  | 465 | 0.287 | 0.287 | regression_coefficient | percentage | 2.348 |  |  |  |  |  | p. 26 ✓ “GenAI Treatment Assigned (Trt) \| 1.424 \| 6.070 ∗∗ \| 5.574∗∗ \| 6.293∗∗∗ \| 0.287 \| 9.653 ∗∗∗ \| 5.370∗∗” |  |

*Why est_Fore5_FS_main is the main estimate:* Only table estimating AI capabilities forecasting on Q5.

### E_Fore6_FS — In ChatGPT capabilities forecasting, Treatment group versus Control group on Q6: Write out the word 'hello'..., for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fore6_FS_main | main | Table B8, col (6), row GenAI Treatment Assigned (Trt) | OLS regression of forecasting confidence on treatment |  | 67.14 |  |  |  |  | 431 | 9.653 ∗∗∗ | 9.653 | regression_coefficient | percentage | 2.48 |  |  |  |  |  | p. 26 ✓ “GenAI Treatment Assigned (Trt) \| 1.424 \| 6.070 ∗∗ \| 5.574∗∗ \| 6.293∗∗∗ \| 0.287 \| 9.653 ∗∗∗ \| 5.370∗∗” |  |

*Why est_Fore6_FS_main is the main estimate:* Only table estimating AI capabilities forecasting on Q6.

### E_Fore7_FS — In ChatGPT capabilities forecasting, Treatment group versus Control group on Q7: What is the best next move for O..., for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fore7_FS_main | main | Table B8, col (7), row GenAI Treatment Assigned (Trt) | OLS regression of forecasting confidence on treatment |  | 64.93 |  |  |  |  | 451 | 5.370∗∗ | 5.37 | regression_coefficient | percentage | 2.576 |  |  |  |  |  | p. 26 ✓ “GenAI Treatment Assigned (Trt) \| 1.424 \| 6.070 ∗∗ \| 5.574∗∗ \| 6.293∗∗∗ \| 0.287 \| 9.653 ∗∗∗ \| 5.370∗∗” |  |

*Why est_Fore7_FS_main is the main estimate:* Only table estimating AI capabilities forecasting on Q7.

### E_Sub_Task1_FS — In Assigned data science tasks, Treatment group versus Control group on Task 1 Submitted, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Sub_Task1_FS_main | main | Table B5, col (1), row GenAI Treatment Assigned (Trt) | OLS regression of submitting task 1 on treatment |  | 0.88 |  |  |  |  | 573 | 0.026 | 0.026 | regression_coefficient |  | 0.026 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) \| 0.026 \| 0.043” |  |

*Why est_Sub_Task1_FS_main is the main estimate:* Only table estimating treatment effect on submitting the first task assigned.

### E_Sub_Task2_FS — In Assigned data science tasks, Treatment group versus Control group on Task 2 Submitted, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Sub_Task2_FS_main | main | Table B5, col (2), row GenAI Treatment Assigned (Trt) | OLS regression of submitting task 2 on treatment |  | 0.83 |  |  |  |  | 573 | 0.043 | 0.043 | regression_coefficient |  | 0.03 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) \| 0.026 \| 0.043” |  |

*Why est_Sub_Task2_FS_main is the main estimate:* Only table estimating treatment effect on submitting the second task assigned.

### Estimands without a number

- E_DC_DS_Trt: Figure B3 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_DC_DS_Ctrl: Figure B3 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_Correct_DS_Trt: Figure B3 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_Correct_DS_Ctrl: Figure B3 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_MF_DS_Trt: Figure B3 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_MF_DS_Ctrl: Figure B3 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_IE_DS_Trt: Figure B4 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_IE_DS_Ctrl: Figure B4 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_VM_DS_Trt: Figure B4 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_VM_DS_Ctrl: Figure B4 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_PQ_DS_Trt: Figure B4 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_PQ_DS_Ctrl: Figure B4 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_MAE_DS_Trt: Figure B5 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_MAE_DS_Ctrl: Figure B5 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_PS_DS_Trt: Figure B5 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_PS_DS_Ctrl: Figure B5 visualizes the performance relative to data scientists using bars but prints no numerical estimates.
- E_Know1_Coding: Table B10 only interacts the treatment with the specific task covering the topic (Prediction Task), leaving interactions for mismatched tasks unestimated.
- E_Know1_Stats: Table B10 only interacts the treatment with the specific task covering the topic (Prediction Task), leaving interactions for mismatched tasks unestimated.
- E_Know2_Coding: Table B10 only interacts the treatment with the specific task covering the topic (Prediction Task), leaving interactions for mismatched tasks unestimated.
- E_Know2_Stats: Table B10 only interacts the treatment with the specific task covering the topic (Prediction Task), leaving interactions for mismatched tasks unestimated.
- E_Know3_Coding: Table B10 only interacts the treatment with the specific task covering the topic (Prediction Task), leaving interactions for mismatched tasks unestimated.
- E_Know3_Stats: Table B10 only interacts the treatment with the specific task covering the topic (Prediction Task), leaving interactions for mismatched tasks unestimated.
- E_Know4_Coding: Table B10 only interacts the treatment with the specific task covering the topic (Stats Task), leaving interactions for mismatched tasks unestimated.
- E_Know4_Pred: Table B10 only interacts the treatment with the specific task covering the topic (Stats Task), leaving interactions for mismatched tasks unestimated.
- E_Know5_Stats: Table B10 only interacts the treatment with the specific task covering the topic (Coding Task), leaving interactions for mismatched tasks unestimated.
- E_Know5_Pred: Table B10 only interacts the treatment with the specific task covering the topic (Coding Task), leaving interactions for mismatched tasks unestimated.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Rows 'began survey', 'completed first task', 'completed second task' and column 'P-value': Difference between treatment and control in attrition at various stages of the experiment.
- Table B1, Rows 'began survey', 'completed first task', 'completed second task' and column 'P-value': Difference between treatment and control in attrition at various stages of the experiment.
- Table B10, Row 'GenAI Treatment Assigned (Trt)', Columns 1 to 5: Treatment effect on knowledge test questions for workers not assigned the corresponding task (Coding, Stats, or Prediction).
- Table B12, Row 'GenAI Treatment Assigned (Trt)', Columns 1 to 3: Treatment effect on Coding, Stats, and Prediction task scores for workers without knowledge of GPT's strengths.
- Table B13, Row 'GenAI Treatment Assigned (Trt)', Columns 1 to 3: Treatment effect on Coding, Stats, and Prediction task scores for workers who are not overconfident.
- Table B14, Row 'GenAI Treatment Assigned (Trt)', Columns 1 to 3: Treatment effect on Coding, Stats, and Prediction task scores for workers without a quantitative degree.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 3 |
| period_end_year | 2024 (p. 4 ✓) |
| period_end_month | 4 |
| sample_size | 487 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "write Python code to clean and answer questions about two datasets" |
| task_label | "programming" (p. 16 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "closed" (p. 18 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received training on using Stack Overflow, Google, and other common non-AI resources." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✗) |
| ai_role | "none" (p. 4 ✗) |
| is_agentic | null (p. 4 ✗) |
| ai_measure | null (p. 4 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received access to and training in ChatGPT (GPT-4) and encouraged to use it during the tasks." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Data scientists benchmark" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "Regular data scientists who completed the tasks without using AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "statistical understanding, fact-checking GenAI's statistical analysis, and interpreting machine learning models" |
| task_label | "problem_solving_reasoning" (p. 16 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "closed" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received training on using Stack Overflow, Google, and other common non-AI resources." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✗) |
| ai_role | "none" (p. 4 ✗) |
| is_agentic | null (p. 4 ✗) |
| ai_measure | null (p. 4 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received access to and training in ChatGPT (GPT-4) and encouraged to use it during the tasks." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Data scientists benchmark" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "Regular data scientists who completed the tasks without using AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "create a predictive model using historical data on international football games" |
| task_label | "forecasting" (p. 5 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "open_ended" (p. 17 ✗) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received training on using Stack Overflow, Google, and other common non-AI resources." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✗) |
| ai_role | "none" (p. 4 ✗) |
| is_agentic | null (p. 4 ✗) |
| ai_measure | null (p. 4 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received access to and training in ChatGPT (GPT-4) and encouraged to use it during the tasks." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Data scientists benchmark" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "Regular data scientists who completed the tasks without using AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "answer technical questions related to data science and coding without the help of ChatGPT" |
| task_label | "problem_solving_reasoning" (p. 4 ✗) |
| soc_major_group | "15" (p. 4 ✗) |
| task_structure | "closed" (p. 10 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received training on using Stack Overflow, Google, and other common non-AI resources." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✗) |
| ai_role | "none" (p. 4 ✗) |
| is_agentic | null (p. 4 ✗) |
| ai_measure | null (p. 4 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received access to and training in ChatGPT (GPT-4) and encouraged to use it during the tasks." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "predict the likelihood of GPT-4 correctly answering a series of prompts" |
| task_label | "forecasting" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "open_ended" (p. 8 ✗) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received training on using Stack Overflow, Google, and other common non-AI resources." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✗) |
| ai_role | "none" (p. 4 ✗) |
| is_agentic | null (p. 4 ✗) |
| ai_measure | null (p. 4 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received access to and training in ChatGPT (GPT-4) and encouraged to use it during the tasks." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "submit answers for the assigned data science tasks" |
| task_label | "other" [proposed: completion] (p. 6 ✓) |
| soc_major_group | "15" (p. 4 ✗) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✗) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received training on using Stack Overflow, Google, and other common non-AI resources." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✗) |
| ai_role | "none" (p. 4 ✗) |
| is_agentic | null (p. 4 ✗) |
| ai_measure | null (p. 4 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "BCG consultants" (p. 4 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "Received access to and training in ChatGPT (GPT-4) and encouraged to use it during the tasks." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

6 task(s), 15 arm(s), 154 result row(s) (57 reference-arm rows, 117 marked main). Quotes found: 460/493.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Completed coding task | full sample |  | reference | ✓ |  | 0.78 |  |  |  |  | Table B4, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Completed coding task | full sample |  | main | ✓ |  |  |  | 0.069 ∗ | 0.04 |  | Table B4, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Completed coding task | full sample |  | robustness |  | 167 |  |  |  |  | 0.01 | Table 1, panel Effect of treatment on submitting each task, col Total (N), row ,→ completed coding task |
| T1 | C |  | Minutes on Coding task | full sample |  | reference | ✓ |  | 78.48 |  |  |  |  | Table B6, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Minutes on Coding task | full sample |  | main | ✓ |  |  |  | -8.884∗∗∗ | 2.521 |  | Table B6, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Coding Task Score | full sample |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B3, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | full sample |  | main | ✓ |  |  |  | 0.490 ∗∗∗ | 0.036 |  | Table B3, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | full sample |  | robustness |  |  |  |  | 0.471*** | 0.052 |  | Table B15, col Lee Lower Bound, row Coding Task Score |
| T1 | T1 | C | Coding Task Score | full sample |  | robustness |  |  |  |  | 0.556*** | 0.054 |  | Table B15, col Lee Upper Bound, row Coding Task Score |
| T1 | T1 | C | Coding Task Score | full sample |  | robustness |  |  |  |  | 0.490 ∗∗∗ | 0.038 |  | Table B16, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | full sample |  | robustness |  |  |  |  | 0.491∗∗∗ | 0.038 |  | Table B16, col (2), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | full sample |  | robustness |  |  |  |  | 0.487∗∗∗ | 0.038 |  | Table B16, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | C2 |  | Coding Task Score | full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C2 | Coding Task Score | full sample |  | main | ✓ |  |  |  | -0.140* | 0.0833 |  | Table B9, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | C | C2 | Coding Task Score | full sample |  | main | ✓ |  |  |  | -0.629*** | 0.0809 |  | Table B9, col (1), row Control Assigned |
| T1 | C |  | Coding Task Score | Never coded |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B11, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | Never coded |  | main | ✓ |  |  |  | 0.547 ∗∗∗ | 0.052 |  | Table B11, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | Never coded |  | robustness |  |  |  |  | 0.559∗∗∗ | 0.069 |  | Table B16, col (4), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | Never coded |  | robustness |  |  |  |  | 0.564∗∗∗ | 0.069 |  | Table B16, col (5), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Coding Task Score | Coding basics |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (1), row Coding basics x Trt |
| T1 | T1 | C | Coding Task Score | Coding basics |  | main | ✓ |  |  |  | -0.131 | 0.08 |  | Table B11, col (1), row Coding basics x Trt |
| T1 | T1 | C | Coding Task Score | Coding basics |  | robustness |  |  |  |  | -0.162∗ | 0.094 |  | Table B16, col (4), row Coding basics x Trt |
| T1 | T1 | C | Coding Task Score | Coding basics |  | robustness |  |  |  |  | -0.160∗ | 0.095 |  | Table B16, col (5), row Coding basics x Trt |
| T1 | C |  | Coding Task Score | Competent coder |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (1), row Competent coder x Trt |
| T1 | T1 | C | Coding Task Score | Competent coder |  | main | ✓ |  |  |  | -0.038 | 0.085 |  | Table B11, col (1), row Competent coder x Trt |
| T1 | T1 | C | Coding Task Score | Competent coder |  | robustness |  |  |  |  | -0.042 | 0.094 |  | Table B16, col (4), row Competent coder x Trt |
| T1 | T1 | C | Coding Task Score | Competent coder |  | robustness |  |  |  |  | -0.056 | 0.094 |  | Table B16, col (5), row Competent coder x Trt |
| T1 | C |  | Coding Task Score | Knowledge of GPT’s strengths |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B12, col (1), row Knowledge of GPT’s strengths x Trt |
| T1 | T1 | C | Coding Task Score | Knowledge of GPT’s strengths |  | main | ✓ |  |  |  | -0.062 | 0.088 |  | Table B12, col (1), row Knowledge of GPT’s strengths x Trt |
| T1 | C |  | Coding Task Score | Overconfident |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B13, col (1), row Overconfident x Trt |
| T1 | T1 | C | Coding Task Score | Overconfident |  | main | ✓ |  |  |  | -0.046 | 0.072 |  | Table B13, col (1), row Overconfident x Trt |
| T1 | C |  | Coding Task Score | Quant Degree |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B14, col (1), row Quant Degree x Trt |
| T1 | T1 | C | Coding Task Score | Quant Degree |  | main | ✓ |  |  |  | 0.090 | 0.081 |  | Table B14, col (1), row Quant Degree x Trt |
| T1 | C |  | Data Cleaning | full sample |  | reference | ✓ |  | -0.26 |  |  |  |  | Table B19, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Data Cleaning | full sample |  | main | ✓ |  |  |  | 0.204 ∗∗∗ | 0.032 |  | Table B19, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Data Correct | full sample |  | reference | ✓ |  | -0.64 |  |  |  |  | Table B19, col (2), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Data Correct | full sample |  | main | ✓ |  |  |  | 0.440∗∗∗ | 0.059 |  | Table B19, col (2), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Merging & Filtering Data | full sample |  | reference | ✓ |  | -0.82 |  |  |  |  | Table B19, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Merging & Filtering Data | full sample |  | main | ✓ |  |  |  | 0.738∗∗∗ | 0.061 |  | Table B19, col (3), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Completed statistics task | full sample |  | reference | ✓ |  | 0.85 |  |  |  |  | Table B4, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Completed statistics task | full sample |  | main | ✓ |  |  |  | 0.062 ∗ | 0.033 |  | Table B4, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Completed statistics task | full sample |  | robustness |  | 175 |  |  |  |  | 0.1 | Table 1, panel Effect of treatment on submitting each task, col Total (N), row ,→ completed statistics task |
| T2 | C |  | Minutes on Statistics task | full sample |  | reference | ✓ |  | 63.34 |  |  |  |  | Table B6, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Minutes on Statistics task | full sample |  | main | ✓ |  |  |  | 2.312 | 2.407 |  | Table B6, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Statistics Task Score | full sample |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B3, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | full sample |  | main | ✓ |  |  |  | 0.201∗∗∗ | 0.026 |  | Table B3, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | full sample |  | robustness |  |  |  |  | 0.194** | 0.043 |  | Table B15, col Lee Lower Bound, row Statistics Task Score |
| T2 | T1 | C | Statistics Task Score | full sample |  | robustness |  |  |  |  | 0.201*** | 0.043 |  | Table B15, col Lee Upper Bound, row Statistics Task Score |
| T2 | T1 | C | Statistics Task Score | full sample |  | robustness |  |  |  |  | 0.201 ∗∗∗ | 0.026 |  | Table B17, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | full sample |  | robustness |  |  |  |  | 0.201∗∗∗ | 0.026 |  | Table B17, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | full sample |  | robustness |  |  |  |  | 0.206∗∗∗ | 0.026 |  | Table B17, col (3), row GenAI Treatment Assigned (Trt) |
| T2 | C2 |  | Statistics Task Score | full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C2 | Statistics Task Score | full sample |  | main | ✓ |  |  |  | -0.123*** | 0.0439 |  | Table B9, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | C | C2 | Statistics Task Score | full sample |  | main | ✓ |  |  |  | -0.323*** | 0.0437 |  | Table B9, col (2), row Control Assigned |
| T2 | C |  | Statistics Task Score | Never coded |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B11, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | Never coded |  | main | ✓ |  |  |  | 0.311∗∗∗ | 0.048 |  | Table B11, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | Never coded |  | robustness |  |  |  |  | 0.308∗∗∗ | 0.045 |  | Table B17, col (4), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | Never coded |  | robustness |  |  |  |  | 0.309∗∗∗ | 0.045 |  | Table B17, col (5), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Statistics Task Score | Coding basics |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (2), row Coding basics x Trt |
| T2 | T1 | C | Statistics Task Score | Coding basics |  | main | ✓ |  |  |  | -0.143∗∗ | 0.063 |  | Table B11, col (2), row Coding basics x Trt |
| T2 | T1 | C | Statistics Task Score | Coding basics |  | robustness |  |  |  |  | -0.137∗∗ | 0.063 |  | Table B17, col (4), row Coding basics x Trt |
| T2 | T1 | C | Statistics Task Score | Coding basics |  | robustness |  |  |  |  | -0.130∗∗ | 0.063 |  | Table B17, col (5), row Coding basics x Trt |
| T2 | C |  | Statistics Task Score | Competent coder |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (2), row Competent coder x Trt |
| T2 | T1 | C | Statistics Task Score | Competent coder |  | main | ✓ |  |  |  | -0.154∗∗ | 0.062 |  | Table B11, col (2), row Competent coder x Trt |
| T2 | T1 | C | Statistics Task Score | Competent coder |  | robustness |  |  |  |  | -0.147∗∗ | 0.061 |  | Table B17, col (4), row Competent coder x Trt |
| T2 | T1 | C | Statistics Task Score | Competent coder |  | robustness |  |  |  |  | -0.153∗∗ | 0.062 |  | Table B17, col (5), row Competent coder x Trt |
| T2 | C |  | Statistics Task Score | Knowledge of GPT’s strengths |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B12, col (2), row Knowledge of GPT’s strengths x Trt |
| T2 | T1 | C | Statistics Task Score | Knowledge of GPT’s strengths |  | main | ✓ |  |  |  | 0.080 | 0.063 |  | Table B12, col (2), row Knowledge of GPT’s strengths x Trt |
| T2 | C |  | Statistics Task Score | Overconfident |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B13, col (2), row Overconfident x Trt |
| T2 | T1 | C | Statistics Task Score | Overconfident |  | main | ✓ |  |  |  | -0.094∗ | 0.052 |  | Table B13, col (2), row Overconfident x Trt |
| T2 | C |  | Statistics Task Score | Quant Degree |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B14, col (2), row Quant Degree x Trt |
| T2 | T1 | C | Statistics Task Score | Quant Degree |  | main | ✓ |  |  |  | 0.089 | 0.057 |  | Table B14, col (2), row Quant Degree x Trt |
| T2 | C |  | Identifying Errors | full sample |  | reference | ✓ |  | -0.42 |  |  |  |  | Table B20, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Identifying Errors | full sample |  | main | ✓ |  |  |  | 0.389 ∗∗∗ | 0.08 |  | Table B20, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Visual ML Questions | full sample |  | reference | ✓ |  | -0.38 |  |  |  |  | Table B20, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Visual ML Questions | full sample |  | main | ✓ |  |  |  | 0.187∗∗∗ | 0.029 |  | Table B20, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Probability Questions | full sample |  | reference | ✓ |  | -0.22 |  |  |  |  | Table B20, col (3), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Probability Questions | full sample |  | main | ✓ |  |  |  | 0.068∗∗ | 0.032 |  | Table B20, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Completed predictions task | full sample |  | reference | ✓ |  | 0.87 |  |  |  |  | Table B4, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Completed predictions task | full sample |  | main | ✓ |  |  |  | 0.018 | 0.035 |  | Table B4, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Completed predictions task | full sample |  | robustness |  | 162 |  |  |  |  | 0.04 | Table 1, panel Effect of treatment on submitting each task, col Total (N), row ,→ completed predictions task |
| T3 | C |  | Minutes on Prediction task | full sample |  | reference | ✓ |  | 68.48 |  |  |  |  | Table B6, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Minutes on Prediction task | full sample |  | main | ✓ |  |  |  | -14.450∗∗∗ | 2.946 |  | Table B6, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Prediction Task Score | full sample |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B3, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | full sample |  | main | ✓ |  |  |  | 0.172∗∗∗ | 0.042 |  | Table B3, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | full sample |  | robustness |  |  |  |  | 0.157*** | 0.046 |  | Table B15, col Lee Lower Bound, row Prediction Task Score |
| T3 | T1 | C | Prediction Task Score | full sample |  | robustness |  |  |  |  | 0.201*** | 0.07 |  | Table B15, col Lee Upper Bound, row Prediction Task Score |
| T3 | T1 | C | Prediction Task Score | full sample |  | robustness |  |  |  |  | 0.172 ∗∗∗ | 0.041 |  | Table B18, col (1), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | full sample |  | robustness |  |  |  |  | 0.182∗∗∗ | 0.041 |  | Table B18, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | full sample |  | robustness |  |  |  |  | 0.168∗∗∗ | 0.042 |  | Table B18, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | C2 |  | Prediction Task Score | full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C2 | Prediction Task Score | full sample |  | main | ✓ |  |  |  | 0.260*** | 0.0238 |  | Table B9, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | C | C2 | Prediction Task Score | full sample |  | main | ✓ |  |  |  | 0.432*** | 0.0345 |  | Table B9, col (3), row Control Assigned |
| T3 | C |  | Prediction Task Score | Never coded |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B11, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | Never coded |  | main | ✓ |  |  |  | 0.091 | 0.087 |  | Table B11, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | Never coded |  | robustness |  |  |  |  | 0.103 | 0.078 |  | Table B18, col (4), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | Never coded |  | robustness |  |  |  |  | 0.086 | 0.078 |  | Table B18, col (5), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Prediction Task Score | Coding basics |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (3), row Coding basics x Trt |
| T3 | T1 | C | Prediction Task Score | Coding basics |  | main | ✓ |  |  |  | 0.052 | 0.109 |  | Table B11, col (3), row Coding basics x Trt |
| T3 | T1 | C | Prediction Task Score | Coding basics |  | robustness |  |  |  |  | 0.051 | 0.101 |  | Table B18, col (4), row Coding basics x Trt |
| T3 | T1 | C | Prediction Task Score | Coding basics |  | robustness |  |  |  |  | 0.058 | 0.101 |  | Table B18, col (5), row Coding basics x Trt |
| T3 | C |  | Prediction Task Score | Competent coder |  | reference | ✓ |  |  |  |  |  |  | Table B11, col (3), row Competent coder x Trt |
| T3 | T1 | C | Prediction Task Score | Competent coder |  | main | ✓ |  |  |  | 0.175 | 0.112 |  | Table B11, col (3), row Competent coder x Trt |
| T3 | T1 | C | Prediction Task Score | Competent coder |  | supporting |  |  |  |  | 27 percentage points better |  |  | text |
| T3 | T1 | C | Prediction Task Score | Competent coder |  | robustness |  |  |  |  | 0.173 | 0.107 |  | Table B18, col (4), row Competent coder x Trt |
| T3 | T1 | C | Prediction Task Score | Competent coder |  | robustness |  |  |  |  | 0.176 ∗ | 0.107 |  | Table B18, col (5), row Competent coder x Trt |
| T3 | C |  | Prediction Task Score | Knowledge of GPT’s strengths |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B12, col (3), row Knowledge of GPT’s strengths x Trt |
| T3 | T1 | C | Prediction Task Score | Knowledge of GPT’s strengths |  | main | ✓ |  |  |  | 0.195 ∗∗ | 0.098 |  | Table B12, col (3), row Knowledge of GPT’s strengths x Trt |
| T3 | C |  | Prediction Task Score | Overconfident |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B13, col (3), row Overconfident x Trt |
| T3 | T1 | C | Prediction Task Score | Overconfident |  | main | ✓ |  |  |  | -0.087 | 0.083 |  | Table B13, col (3), row Overconfident x Trt |
| T3 | C |  | Prediction Task Score | Quant Degree |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B14, col (3), row Quant Degree x Trt |
| T3 | T1 | C | Prediction Task Score | Quant Degree |  | main | ✓ |  |  |  | -0.070 | 0.093 |  | Table B14, col (3), row Quant Degree x Trt |
| T3 | C |  | Mean Absolute Error | full sample |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B21, col (1), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Mean Absolute Error | full sample |  | main | ✓ |  |  |  | 0.182 ∗∗∗ | 0.041 |  | Table B21, col (1), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Process Score | full sample |  | reference | ✓ |  | -0.38 |  |  |  |  | Table B21, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Process Score | full sample |  | main | ✓ |  |  |  | 0.127∗∗∗ | 0.045 |  | Table B21, col (2), row GenAI Treatment Assigned (Trt) |
| T4 | C |  | Under what category of prediction problem does [this] fall? (select all that apply) | full sample | post-experiment | reference | ✓ |  | 0.78 |  |  |  |  | Table B7, col (5), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | Under what category of prediction problem does [this] fall? (select all that apply) | full sample | post-experiment | main | ✓ |  |  |  | -0.075∗ | 0.04 |  | Table B7, col (5), row GenAI Treatment Assigned (Trt) |
| T4 | C |  | Under what category of prediction problem does [this] fall? (select all that apply) | Assigned Prediction Task | post-experiment | reference | ✓ |  |  |  |  |  |  | Table B10, col (5), row Assigned Prediction Task x Trt |
| T4 | T1 | C | Under what category of prediction problem does [this] fall? (select all that apply) | Assigned Prediction Task | post-experiment | main | ✓ |  |  |  | -0.207∗∗ | 0.086 |  | Table B10, col (5), row Assigned Prediction Task x Trt |
| T4 | C |  | Which of these techniques can be used to handle missing data in categorical features? (select all that apply) | full sample | post-experiment | reference | ✓ |  | 0.8 |  |  |  |  | Table B7, col (4), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | Which of these techniques can be used to handle missing data in categorical features? (select all that apply) | full sample | post-experiment | main | ✓ |  |  |  | -0.004 | 0.052 |  | Table B7, col (4), row GenAI Treatment Assigned (Trt) |
| T4 | C |  | Which of these techniques can be used to handle missing data in categorical features? (select all that apply) | Assigned Prediction Task | post-experiment | reference | ✓ |  |  |  |  |  |  | Table B10, col (4), row Assigned Prediction Task x Trt |
| T4 | T1 | C | Which of these techniques can be used to handle missing data in categorical features? (select all that apply) | Assigned Prediction Task | post-experiment | main | ✓ |  |  |  | -0.152 | 0.101 |  | Table B10, col (4), row Assigned Prediction Task x Trt |
| T4 | C |  | Distance-based algorithms are not affected by scaling (T/F) | full sample | post-experiment | reference | ✓ |  | 0.73 |  |  |  |  | Table B7, col (3), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | Distance-based algorithms are not affected by scaling (T/F) | full sample | post-experiment | main | ✓ |  |  |  | 0.049 ∗ | 0.027 |  | Table B7, col (3), row GenAI Treatment Assigned (Trt) |
| T4 | C |  | Distance-based algorithms are not affected by scaling (T/F) | Assigned Prediction Task | post-experiment | reference | ✓ |  |  |  |  |  |  | Table B10, col (3), row Assigned Prediction Task x Trt |
| T4 | T1 | C | Distance-based algorithms are not affected by scaling (T/F) | Assigned Prediction Task | post-experiment | main | ✓ |  |  |  | 0.090 ∗ | 0.055 |  | Table B10, col (3), row Assigned Prediction Task x Trt |
| T4 | C |  | If a coin is tossed 3 times, what is the probability of getting heads every time? (MC) | full sample | post-experiment | reference | ✓ |  | 0.91 |  |  |  |  | Table B7, col (2), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | If a coin is tossed 3 times, what is the probability of getting heads every time? (MC) | full sample | post-experiment | main | ✓ |  |  |  | 0.025 | 0.027 |  | Table B7, col (2), row GenAI Treatment Assigned (Trt) |
| T4 | C |  | If a coin is tossed 3 times, what is the probability of getting heads every time? (MC) | Assigned Stats Task | post-experiment | reference | ✓ |  |  |  |  |  |  | Table B10, col (2), row Assigned Stats Task x Trt |
| T4 | T1 | C | If a coin is tossed 3 times, what is the probability of getting heads every time? (MC) | Assigned Stats Task | post-experiment | main | ✓ |  |  |  | -0.012 | 0.057 |  | Table B10, col (2), row Assigned Stats Task x Trt |
| T4 | C |  | Filtering rows in python (select all that apply) | full sample | post-experiment | reference | ✓ |  | 0.35 |  |  |  |  | Table B7, col (1), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | Filtering rows in python (select all that apply) | full sample | post-experiment | main | ✓ |  |  |  | 0.001 | 0.039 |  | Table B7, col (1), row GenAI Treatment Assigned (Trt) |
| T4 | C |  | Filtering rows in python (select all that apply) | Assigned Coding Task | post-experiment | reference | ✓ |  |  |  |  |  |  | Table B10, col (1), row Assigned Coding Task x Trt |
| T4 | T1 | C | Filtering rows in python (select all that apply) | Assigned Coding Task | post-experiment | main | ✓ |  |  |  | 0.040 | 0.088 |  | Table B10, col (1), row Assigned Coding Task x Trt |
| T5 | C |  | Q1: Develop an HTML page... | full sample | post-experiment | reference | ✓ |  | 75.82 |  |  |  |  | Table B8, col (1), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Q1: Develop an HTML page... | full sample | post-experiment | main | ✓ |  |  |  | 1.424 | 2.001 |  | Table B8, col (1), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Q2: Based on the following data, which cities have an even-numbered population? | full sample | post-experiment | reference | ✓ |  | 73.66 |  |  |  |  | Table B8, col (2), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Q2: Based on the following data, which cities have an even-numbered population? | full sample | post-experiment | main | ✓ |  |  |  | 6.070 ∗∗ | 2.352 |  | Table B8, col (2), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Q3: Splitting a $10 bill evenly... | full sample | post-experiment | reference | ✓ |  | 74.75 |  |  |  |  | Table B8, col (3), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Q3: Splitting a $10 bill evenly... | full sample | post-experiment | main | ✓ |  |  |  | 5.574∗∗ | 2.427 |  | Table B8, col (3), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Q4: Help on crossword clues | full sample | post-experiment | reference | ✓ |  | 69.08 |  |  |  |  | Table B8, col (4), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Q4: Help on crossword clues | full sample | post-experiment | main | ✓ |  |  |  | 6.293∗∗∗ | 2.286 |  | Table B8, col (4), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Q5: Who lost the Super Bowl... | full sample | post-experiment | reference | ✓ |  | 77.93 |  |  |  |  | Table B8, col (5), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Q5: Who lost the Super Bowl... | full sample | post-experiment | main | ✓ |  |  |  | 0.287 | 2.348 |  | Table B8, col (5), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Q6: Write out the word 'hello'... | full sample | post-experiment | reference | ✓ |  | 67.14 |  |  |  |  | Table B8, col (6), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Q6: Write out the word 'hello'... | full sample | post-experiment | main | ✓ |  |  |  | 9.653 ∗∗∗ | 2.48 |  | Table B8, col (6), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Q7: What is the best next move for O... | full sample | post-experiment | reference | ✓ |  | 64.93 |  |  |  |  | Table B8, col (7), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Q7: What is the best next move for O... | full sample | post-experiment | main | ✓ |  |  |  | 5.370∗∗ | 2.576 |  | Table B8, col (7), row GenAI Treatment Assigned (Trt) |
| T6 | C |  | Task 1 Submitted | full sample |  | reference | ✓ |  | 0.88 |  |  |  |  | Table B5, col (1), row GenAI Treatment Assigned (Trt) |
| T6 | T1 | C | Task 1 Submitted | full sample |  | main | ✓ |  |  |  | 0.026 | 0.026 |  | Table B5, col (1), row GenAI Treatment Assigned (Trt) |
| T6 | C |  | Task 2 Submitted | full sample |  | reference | ✓ |  | 0.83 |  |  |  |  | Table B5, col (2), row GenAI Treatment Assigned (Trt) |
| T6 | T1 | C | Task 2 Submitted | full sample |  | main | ✓ |  |  |  | 0.043 | 0.03 |  | Table B5, col (2), row GenAI Treatment Assigned (Trt) |

### Checks: 103 failing, 289 warnings

- **fail** `tasks[0].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[0].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[0].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[0].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[1].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[1].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[1].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[1].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[2].task_structure` quote_not_found: quote not found in the PDF text (p. 17): "task is more 'open ended', requiring participants to choose their method to build the model"
- **fail** `tasks[2].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 17): "task is more 'open ended', requiring participants to choose their method to build the model"
- **fail** `tasks[2].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[2].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[2].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[2].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[3].task_label` quote_not_found: quote not found in the PDF text (p. 4): "A series of technical questions related to data science and coding"
- **fail** `tasks[3].soc_major_group` quote_not_found: quote not found in the PDF text (p. 4): "questions related to data science and coding"
- **fail** `tasks[3].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[3].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[3].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[3].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[4].task_structure` quote_not_found: quote not found in the PDF text (p. 8): "report their opinions on the likelihood of ChatGPT correctly answering the questions"
- **fail** `tasks[4].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[4].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[4].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[4].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[5].soc_major_group` quote_not_found: quote not found in the PDF text (p. 4): "assigned two of the three main data science tasks."
- **fail** `tasks[5].task_embodiment` quote_not_found: quote not found in the PDF text (p. 4): "assigned two of the three main data science tasks."
- **fail** `tasks[5].knowledge_education` quote_not_found: quote not found in the PDF text (p. 4): "assigned two of the three main data science tasks."
- **fail** `tasks[5].resources_context` quote_not_found: quote not found in the PDF text (p. 4): "assigned two of the three main data science tasks."
- **fail** `tasks[5].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[5].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[5].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[5].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 4): "completed the tasks without using AI."
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.78 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 78.48 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[6].effect:se` number_not_in_quote: se = 0.036 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = -0.26 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = -0.64 does not appear in its quote
- **fail** `tasks[0].results[37].stats:mean` number_not_in_quote: mean = -0.82 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.85 does not appear in its quote
- **fail** `tasks[1].results[3].stats:mean` number_not_in_quote: mean = 63.34 does not appear in its quote
- **fail** `tasks[1].results[5].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[15].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[27].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[29].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[31].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[33].stats:mean` number_not_in_quote: mean = -0.42 does not appear in its quote
- **fail** `tasks[1].results[35].stats:mean` number_not_in_quote: mean = -0.38 does not appear in its quote
- **fail** `tasks[1].results[37].stats:mean` number_not_in_quote: mean = -0.22 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 0.87 does not appear in its quote
- **fail** `tasks[2].results[3].stats:mean` number_not_in_quote: mean = 68.48 does not appear in its quote
- **fail** `tasks[2].results[5].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[15].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[28].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[30].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[32].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[34].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[36].stats:mean` number_not_in_quote: mean = -0.38 does not appear in its quote
- **fail** `tasks[3].results[0].stats:mean` number_not_in_quote: mean = 0.78 does not appear in its quote
- **fail** `tasks[3].results[4].stats:mean` number_not_in_quote: mean = 0.8 does not appear in its quote
- **fail** `tasks[3].results[8].stats:mean` number_not_in_quote: mean = 0.73 does not appear in its quote
- **fail** `tasks[3].results[12].stats:mean` number_not_in_quote: mean = 0.91 does not appear in its quote
- **fail** `tasks[3].results[16].stats:mean` number_not_in_quote: mean = 0.35 does not appear in its quote
- **fail** `tasks[4].results[0].stats:mean` number_not_in_quote: mean = 75.82 does not appear in its quote
- **fail** `tasks[4].results[2].stats:mean` number_not_in_quote: mean = 73.66 does not appear in its quote
- **fail** `tasks[4].results[4].stats:mean` number_not_in_quote: mean = 74.75 does not appear in its quote
- **fail** `tasks[4].results[6].stats:mean` number_not_in_quote: mean = 69.08 does not appear in its quote
- **fail** `tasks[4].results[8].stats:mean` number_not_in_quote: mean = 77.93 does not appear in its quote
- **fail** `tasks[4].results[10].stats:mean` number_not_in_quote: mean = 67.14 does not appear in its quote
- **fail** `tasks[4].results[12].stats:mean` number_not_in_quote: mean = 64.93 does not appear in its quote
- **fail** `tasks[5].results[0].stats:mean` number_not_in_quote: mean = 0.88 does not appear in its quote
- **fail** `tasks[5].results[2].stats:mean` number_not_in_quote: mean = 0.83 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[2].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[3].arms` n_arm_exceeds_sample: sum of n_arm 986 exceeds sample_size 487
- **fail** `tasks[4].arms` n_arm_exceeds_sample: sum of n_arm 986 exceeds sample_size 487
- **fail** `tasks[5].arms` n_arm_exceeds_sample: sum of n_arm 986 exceeds sample_size 487
- **fail** `tasks[3].results[0].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[1].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[2].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[3].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[4].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[5].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[6].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[7].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[8].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[9].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[10].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[11].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[12].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[13].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[14].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[15].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[16].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[17].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[18].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[3].results[19].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 369 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 303 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 2.521 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 331 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0833 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 331 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.0809 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.069 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.069 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.094 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.095 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.094 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.094 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.072 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.059 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.061 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 369 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 327 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:se` number_on_page_not_in_quote: se = 2.407 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 6 of 6 aligned (6 in r2); arms 3 of 3; outcomes 30 of 31
- estimands: 53 in both runs, 33 only here, 2 only in r2
- estimates: 38 stable, 18 with a differing field, 41 without a counterpart in r2, 2 extra in r2 (12 matched by their cell under another estimand)
- design cells equal: study 13/14, tasks 22/24, arms 120/120
- design cells over 0 runs and the primary: 143 agree, 15 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[7]`: estimate est_Score_Coding_FS_rob1: run r2 gives effect_value=0.491, se=0.038, ci_low=0.471, ci_high=0.556
- `tasks[0].results[20]`: estimate est_Score_Coding_Basic_main: run r2 gives mean_ref=-0.63, role=supporting
- `tasks[0].results[24]`: estimate est_Score_Coding_Competent_main: run r2 gives mean_ref=-0.63
- `tasks[1].results[24]`: estimate est_Score_Stats_Competent_main: run r2 gives mean_ref=-0.32
- `tasks[2].results[24]`: estimate est_Score_Pred_Competent_main: run r2 gives mean_ref=-0.43
- `tasks[2].results[26]`: estimate est_Score_Pred_Competent_rob1: run r2 gives role=main
- `tasks[3].results[1]`: estimate est_Know1_FS_main: run r2 gives mean_ref=0.73, n_obs=418, effect_value=0.049, se=0.027
- `tasks[3].results[3]`: estimate est_Know1_Pred_main: run r2 gives n_obs=418, effect_value=0.09, se=0.055
- `tasks[3].results[5]`: estimate est_Know2_FS_main: run r2 gives mean_ref=0.91, n_obs=399, effect_value=0.025, se=0.027
- `tasks[3].results[9]`: estimate est_Know3_FS_main: run r2 gives mean_ref=0.8, n_obs=253, effect_value=-0.004, se=0.052
- `tasks[3].results[13]`: estimate est_Know4_FS_main: run r2 gives mean_ref=0.78, n_obs=408, effect_value=-0.075, se=0.04
- `tasks[4].results[1]`: estimate est_Fore1_FS_main: run r2 gives mean_ref=67.14, n_obs=431, effect_value=9.653, se=2.48
- `tasks[4].results[3]`: estimate est_Fore2_FS_main: run r2 gives mean_ref=77.93, n_obs=465, effect_value=0.287, se=2.348
- `tasks[4].results[5]`: estimate est_Fore3_FS_main: run r2 gives mean_ref=75.82, n_obs=454, effect_value=1.424, se=2.001
- `tasks[4].results[7]`: estimate est_Fore4_FS_main: run r2 gives mean_ref=64.93, n_obs=451, effect_value=5.37, se=2.576
- `tasks[4].results[9]`: estimate est_Fore5_FS_main: run r2 gives mean_ref=69.08, n_obs=464, effect_value=6.293, se=2.286
- `tasks[4].results[11]`: estimate est_Fore6_FS_main: run r2 gives mean_ref=74.75, n_obs=473, effect_value=5.574, se=2.427
- `tasks[4].results[13]`: estimate est_Fore7_FS_main: run r2 gives mean_ref=73.66, n_obs=475, effect_value=6.07, se=2.352
- `study.sample_size`: 487 by 2 of 3 readings; also 531 (1)
- `tasks[0].arms[0].control_type`: 'placebo_tool' by 2 of 3 readings; also no_ai_concurrent (1)
- `tasks[1].task_label`: 'data_analysis' by 2 of 3 readings; also problem_solving_reasoning (1)
- `tasks[1].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[1].arms[0].control_type`: 'placebo_tool' by 2 of 3 readings; also no_ai_concurrent (1)
- `tasks[2].arms[0].control_type`: 'placebo_tool' by 2 of 3 readings; also no_ai_concurrent (1)
- `tasks[3].arms[0].control_type`: 'placebo_tool' by 2 of 3 readings; also no_ai_concurrent (1)
- `tasks[3].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[4].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 15 (1)
- `tasks[4].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[4].arms[0].control_type`: 'placebo_tool' by 2 of 3 readings; also no_ai_concurrent (1)
- `tasks[4].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[5].task_label`: 'other' by 2 of 3 readings; also data_analysis (1)
- `tasks[5].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[5].arms[0].control_type`: 'placebo_tool' by 2 of 3 readings; also no_ai_concurrent (1)
