# Split extraction, a trial — AI Can Help Workers Gain New Technical Capabilities Without Gaining Knowledge (af044e33a478)

Four passes run 2026-11-04 05:51 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 43,325 input and 19,523 output tokens, about $0.32. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Coding task | Write Python code to clean and answer questions about two datasets. | consultants and data scientists | p. 4 ✓ “The first task was a coding task testing workers’ ability to write code in Python.” |
| T2 | Statistical understanding task | Fact-check statistical recommendations and interpret machine learning model outputs. | consultants and data scientists | p. 5 ✓ “The second task measured statistical understanding, the ability to fact-check GenAI’s statistical analysis recommendations, and the ability to interpret the output of machine learning models.” |
| T3 | Prediction task | Create a predictive model using historical data to quantify match predictability. | consultants and data scientists | p. 5 ✓ “The third task was a prediction task, which required workers to create a predictive model using historical data on international football games to develop an investment strategy.” |
| T4 | Any assigned data science task | Completing the first or second data science task randomly assigned to the worker. | consultants | p. 2 ✓ “Each participant is randomly assigned two of three 90-minute tasks.” |
| T5 | Post-experiment knowledge survey | Answer technical data science and coding questions without GenAI assistance. | consultants | p. 4 ✓ “A postexperiment survey that included a series of technical questions related to the tasks that all participants had to answer without the help of ChatGPT.” |
| T6 | Predicting ChatGPT's capabilities | Report confidence on the likelihood of ChatGPT correctly answering a set of problems. | consultants | p. 6 ✓ “In the pre- and postexperiment surveys, we provided workers with a series of problems and asked them “How likely is GPT-4 to solve this problem correctly?”” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6 | yes | placebo_tool | Control | training on leveraging Google and commonly used websites such as Stack Overflow | consultants at BCG | 493 | p. 6 ✓ “Total workers allocated \| 983 \| 493 \| 493” | p. 2 ✓ “a control group, which receives training on using Stack Overflow and other resources commonly used by data scientists” |
| T1 | T1, T2, T3, T4, T5, T6 |  |  | Treatment | access to and training in ChatGPT | consultants at BCG | 493 | p. 6 ✓ “Total workers allocated \| 983 \| 493 \| 493” | p. 2 ✓ “Participants are randomly assigned to either a treatment group, which receives access to and training in ChatGPT” |
| T2 | T1, T2, T3 | yes | expert_benchmark | Data scientists benchmark | complete the tasks used in the experiment without using AI | BCG data scientists | 44 | p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark” | p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| coding_submitted | Submitted the coding task | Probability | up | performance | completion_share | productivity_time | worker | system observation | p. 6 ✓ “shows treatment effects on whether or not workers completed each task” |
| stats_submitted | Submitted the statistics task | Probability | up | performance | completion_share | productivity_time | worker | system observation | p. 6 ✓ “shows treatment effects on whether or not workers completed each task” |
| prediction_submitted | Submitted the prediction task | Probability | up | performance | completion_share | productivity_time | worker | system observation | p. 6 ✓ “shows treatment effects on whether or not workers completed each task” |
| task_submitted | Submitted any answer on the assigned task | Probability | up | performance | completion_share | productivity_time | worker | system observation | p. 24 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |
| coding_time | Minutes to complete coding task | Minutes | down | performance | duration | productivity_time | worker | measured by timer | p. 24 ✓ “The outcome in Column (3) is the number of minutes spent on the Coding task.” |
| stats_time | Minutes to complete stats task | Minutes | down | performance | duration | productivity_time | worker | measured by timer | p. 24 ✓ “The outcome in Column (1) is the number of minutes they spent on the Statistics task.” |
| prediction_time | Minutes to complete prediction task | Minutes | down | performance | duration | productivity_time | worker | measured by timer | p. 24 ✓ “The outcome in Column (2) is the number of minutes spent on the Problem Solving and Prediction task.” |
| coding_score | Coding Task Score | Score | up | performance | rating | productivity_quality | output | graded against a rubric | p. 8 ✓ “The first outcome is the percentage of correct steps they take in answering the coding question.” |
| stats_score | Statistics Task Score | Score | up | performance | rating | productivity_quality | output | graded against a rubric | p. 8 ✓ “The second outcome is the sum of the workers’ scores on each statistics question, divided by the total number of possible points.” |
| prediction_score | Prediction Task Score | Score | up | performance | rating | productivity_quality | output | graded against benchmark predictions | p. 8 ✓ “The third outcome is the score they received on the prediction problem, which is 1 minus their mean absolute error.” |
| prediction_mae | Mean Absolute Error on prediction task | Error | down | performance | error_count | productivity_quality | output | distance from data scientists' benchmark | p. 27 ✓ “The third outcome is their mean absolute error of the distance from their answer to the data scientist’s answer.” |
| coding_clean | Correctly cleans the data | Binary | up | performance | pass_rate | productivity_quality | output | binary grade on a set of actions | p. 38 ✓ “The first outcome is whether or not the worker correctly cleans the data.” |
| coding_correct | Correctly handles nulls and duplicates | Binary | up | performance | pass_rate | productivity_quality | output | binary grade on a set of actions | p. 38 ✓ “The second outcome is whether or not the worker correctly handles nulls and duplicates.” |
| coding_merge | Correctly merges and filters a dataset | Binary | up | performance | pass_rate | productivity_quality | output | binary grade on a set of actions | p. 38 ✓ “The third outcome is whether or not the worker correctly merges and then filters a dataset.” |
| stats_errors | Score on identifying errors in statistical reasoning | Score | up | performance | rating | productivity_quality | output | graded against a rubric | p. 40 ✓ “The first outcome is the workers’ score on a problem where they must identify errors in statistical reasoning.” |
| stats_visual | Score on visual ML questions | Score | up | performance | rating | productivity_quality | output | graded against a rubric | p. 40 ✓ “The second outcome is their score on questions where they look at data plotted and decide which types of classifier to use on it.” |
| stats_prob | Score on probability questions | Score | up | performance | rating | productivity_quality | output | graded against a rubric | p. 40 ✓ “The third outcome is their score on probability questions.” |
| prediction_process | Process Score on prediction task | Percentage | up | performance | rating | productivity_quality | output | percentage of correct steps | p. 41 ✓ “The second outcome is the percentage of “correct” steps the worker takes.” |
| knowledge_1 | Correctly answer data science or coding question (1) | Probability | up | learning |  | productivity_quality | worker | post-experiment survey test | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| knowledge_2 | Correctly answer data science or coding question (2) | Probability | up | learning |  | productivity_quality | worker | post-experiment survey test | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| knowledge_3 | Correctly answer data science or coding question (3) | Probability | up | learning |  | productivity_quality | worker | post-experiment survey test | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| knowledge_4 | Correctly answer data science or coding question (4) | Probability | up | learning |  | productivity_quality | worker | post-experiment survey test | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| knowledge_5 | Correctly answer data science or coding question (5) | Probability | up | learning |  | productivity_quality | worker | post-experiment survey test | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| capability_1 | Confidence that GPT-4 can answer question (1) | Percentage | neutral | subjective |  | secondary_outcome | worker | self-reported confidence | p. 26 ✓ “For each question, the consultant gave a percentage confidence in GPT-4’s ability to answer the question correctly.” |
| capability_2 | Confidence that GPT-4 can answer question (2) | Percentage | neutral | subjective |  | secondary_outcome | worker | self-reported confidence | p. 26 ✓ “For each question, the consultant gave a percentage confidence in GPT-4’s ability to answer the question correctly.” |
| capability_3 | Confidence that GPT-4 can answer question (3) | Percentage | neutral | subjective |  | secondary_outcome | worker | self-reported confidence | p. 26 ✓ “For each question, the consultant gave a percentage confidence in GPT-4’s ability to answer the question correctly.” |
| capability_4 | Confidence that GPT-4 can answer question (4) | Percentage | neutral | subjective |  | secondary_outcome | worker | self-reported confidence | p. 26 ✓ “For each question, the consultant gave a percentage confidence in GPT-4’s ability to answer the question correctly.” |
| capability_5 | Confidence that GPT-4 can answer question (5) | Percentage | neutral | subjective |  | secondary_outcome | worker | self-reported confidence | p. 26 ✓ “For each question, the consultant gave a percentage confidence in GPT-4’s ability to answer the question correctly.” |
| capability_6 | Confidence that GPT-4 can answer question (6) | Percentage | neutral | subjective |  | secondary_outcome | worker | self-reported confidence | p. 26 ✓ “For each question, the consultant gave a percentage confidence in GPT-4’s ability to answer the question correctly.” |
| capability_7 | Confidence that GPT-4 can answer question (7) | Percentage | neutral | subjective |  | secondary_outcome | worker | self-reported confidence | p. 26 ✓ “For each question, the consultant gave a percentage confidence in GPT-4’s ability to answer the question correctly.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| cod_sub_t_c | T1 | T1 vs C | coding_submitted | full sample |  | ai_vs_no_ai | itt | T able 1, T able B4 | In coding task, treatment versus control on Submitted the coding task, for full sample | p. 6 ✓ “shows treatment effects on whether or not workers completed each task” |
| sta_sub_t_c | T2 | T1 vs C | stats_submitted | full sample |  | ai_vs_no_ai | itt | T able 1, T able B4 | In statistical understanding task, treatment versus control on Submitted the statistics task, for full sample | p. 6 ✓ “shows treatment effects on whether or not workers completed each task” |
| pre_sub_t_c | T3 | T1 vs C | prediction_submitted | full sample |  | ai_vs_no_ai | itt | T able 1, T able B4 | In prediction task, treatment versus control on Submitted the prediction task, for full sample | p. 6 ✓ “shows treatment effects on whether or not workers completed each task” |
| tsk_sub1_t_c | T4 | T1 vs C | task_submitted | full sample | first task | ai_vs_no_ai | itt | T able B5 | In any assigned data science task, treatment versus control on Submitted any answer on the assigned task, for full sample, at first task | p. 24 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |
| tsk_sub2_t_c | T4 | T1 vs C | task_submitted | full sample | second task | ai_vs_no_ai | itt | T able B5 | In any assigned data science task, treatment versus control on Submitted any answer on the assigned task, for full sample, at second task | p. 24 ✓ “This table analyzes the effect of the treatment on the consultants submitting any answer to each question.” |
| cod_tim_t_c | T1 | T1 vs C | coding_time | full sample |  | ai_vs_no_ai | itt | T able B6 | In coding task, treatment versus control on Minutes to complete coding task, for full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion.” |
| sta_tim_t_c | T2 | T1 vs C | stats_time | full sample |  | ai_vs_no_ai | itt | T able B6 | In statistical understanding task, treatment versus control on Minutes to complete stats task, for full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion.” |
| pre_tim_t_c | T3 | T1 vs C | prediction_time | full sample |  | ai_vs_no_ai | itt | T able B6 | In prediction task, treatment versus control on Minutes to complete prediction task, for full sample | p. 24 ✓ “This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion.” |
| cod_sco_t_c | T1 | T1 vs C | coding_score | full sample |  | ai_vs_no_ai | itt | Fig. 1, T able B3, T able B15, T able B16 | In coding task, treatment versus control on Coding Task Score, for full sample | p. 8 ✓ “This plot reports the effect of the treatment on the workers’ performance across the 3 tasks.” |
| cod_sco_t_b | T1 | T1 vs T2 | coding_score | full sample |  | vs_benchmark | not_applicable | Fig. 1, T able B9 | In coding task, treatment versus Data scientists benchmark on Coding Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| cod_sco_c_b | T1 | C vs T2 | coding_score | full sample |  | vs_benchmark | not_applicable | Fig. 1, T able B9 | In coding task, control versus Data scientists benchmark on Coding Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| sta_sco_t_c | T2 | T1 vs C | stats_score | full sample |  | ai_vs_no_ai | itt | Fig. 1, T able B3, T able B15, T able B17 | In statistical understanding task, treatment versus control on Statistics Task Score, for full sample | p. 8 ✓ “This plot reports the effect of the treatment on the workers’ performance across the 3 tasks.” |
| sta_sco_t_b | T2 | T1 vs T2 | stats_score | full sample |  | vs_benchmark | not_applicable | Fig. 1, T able B9 | In statistical understanding task, treatment versus Data scientists benchmark on Statistics Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| sta_sco_c_b | T2 | C vs T2 | stats_score | full sample |  | vs_benchmark | not_applicable | Fig. 1, T able B9 | In statistical understanding task, control versus Data scientists benchmark on Statistics Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| pre_sco_t_c | T3 | T1 vs C | prediction_score | full sample |  | ai_vs_no_ai | itt | Fig. 1, T able B3, T able B15 | In prediction task, treatment versus control on Prediction Task Score, for full sample | p. 8 ✓ “This plot reports the effect of the treatment on the workers’ performance across the 3 tasks.” |
| pre_sco_t_b | T3 | T1 vs T2 | prediction_score | full sample |  | vs_benchmark | not_applicable | Fig. 1, T able B9 | In prediction task, treatment versus Data scientists benchmark on Prediction Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| pre_sco_c_b | T3 | C vs T2 | prediction_score | full sample |  | vs_benchmark | not_applicable | Fig. 1, T able B9 | In prediction task, control versus Data scientists benchmark on Prediction Task Score, for full sample | p. 27 ✓ “This table illustrates the performance of workers in the control and treatment arms compared to data scientists’.” |
| cod_sco_exp | T1 | T1 vs C | coding_score | prior coding experience |  | interaction | itt | Fig. 2, T able B11, T able B16 | In coding task, treatment versus control on Coding Task Score, for prior coding experience | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| sta_sco_exp | T2 | T1 vs C | stats_score | prior coding experience |  | interaction | itt | Fig. 2, T able B11, T able B17 | In statistical understanding task, treatment versus control on Statistics Task Score, for prior coding experience | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| pre_sco_exp | T3 | T1 vs C | prediction_score | prior coding experience |  | interaction | itt | Fig. 2, T able B11 | In prediction task, treatment versus control on Prediction Task Score, for prior coding experience | p. 9 ✓ “This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding.” |
| pre_mae_exp | T3 | T1 vs C | prediction_mae | prior coding experience |  | interaction | itt | T able B18 | In prediction task, treatment versus control on Mean Absolute Error on prediction task, for prior coding experience | p. 36 ✓ “This table analyzes the effect of the treatment on the worker’s score on the prediction problem... where the treatment is interacted with the workers prior coding experience.” |
| cod_sco_kno | T1 | T1 vs C | coding_score | knowledge of GPT's strengths |  | interaction | itt | T able B12 | In coding task, treatment versus control on Coding Task Score, for knowledge of GPT's strengths | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1...” |
| sta_sco_kno | T2 | T1 vs C | stats_score | knowledge of GPT's strengths |  | interaction | itt | T able B12 | In statistical understanding task, treatment versus control on Statistics Task Score, for knowledge of GPT's strengths | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1...” |
| pre_sco_kno | T3 | T1 vs C | prediction_score | knowledge of GPT's strengths |  | interaction | itt | T able B12 | In prediction task, treatment versus control on Prediction Task Score, for knowledge of GPT's strengths | p. 30 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment coding knowledge. “Knowledge of GPT’s strengths” is 1...” |
| cod_sco_ove | T1 | T1 vs C | coding_score | overconfidence |  | interaction | itt | T able B13 | In coding task, treatment versus control on Coding Task Score, for overconfidence | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities.” |
| sta_sco_ove | T2 | T1 vs C | stats_score | overconfidence |  | interaction | itt | T able B13 | In statistical understanding task, treatment versus control on Statistics Task Score, for overconfidence | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities.” |
| pre_sco_ove | T3 | T1 vs C | prediction_score | overconfidence |  | interaction | itt | T able B13 | In prediction task, treatment versus control on Prediction Task Score, for overconfidence | p. 31 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions, by their pre-experiment estimates of GPT-4’s current capabilities.” |
| cod_sco_qua | T1 | T1 vs C | coding_score | quantitative degree |  | interaction | itt | T able B14 | In coding task, treatment versus control on Coding Task Score, for quantitative degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions... “Quant Degree” is 1 if the worker reports having any formal degree” |
| sta_sco_qua | T2 | T1 vs C | stats_score | quantitative degree |  | interaction | itt | T able B14 | In statistical understanding task, treatment versus control on Statistics Task Score, for quantitative degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions... “Quant Degree” is 1 if the worker reports having any formal degree” |
| pre_sco_qua | T3 | T1 vs C | prediction_score | quantitative degree |  | interaction | itt | T able B14 | In prediction task, treatment versus control on Prediction Task Score, for quantitative degree | p. 32 ✓ “This table analyzes the effect of the treatment on the consultants ability to correctly answer questions... “Quant Degree” is 1 if the worker reports having any formal degree” |
| pre_mae_t_c | T3 | T1 vs C | prediction_mae | full sample |  | ai_vs_no_ai | itt | T able B18, T able B21, Fig. B5 | In prediction task, treatment versus control on Mean Absolute Error on prediction task, for full sample | p. 36 ✓ “This table analyzes the effect of the treatment on the worker’s score on the prediction problem... The first specification is the effect of treatment on their score.” |
| cod_cle_t_c | T1 | T1 vs C | coding_clean | full sample |  | ai_vs_no_ai | itt | T able B19, Fig. B3 | In coding task, treatment versus control on Correctly cleans the data, for full sample | p. 38 ✓ “This plot reports the effect of the treatment on workers’ performance on the coding task.” |
| cod_cor_t_c | T1 | T1 vs C | coding_correct | full sample |  | ai_vs_no_ai | itt | T able B19, Fig. B3 | In coding task, treatment versus control on Correctly handles nulls and duplicates, for full sample | p. 38 ✓ “This plot reports the effect of the treatment on workers’ performance on the coding task.” |
| cod_mer_t_c | T1 | T1 vs C | coding_merge | full sample |  | ai_vs_no_ai | itt | T able B19, Fig. B3 | In coding task, treatment versus control on Correctly merges and filters a dataset, for full sample | p. 38 ✓ “This plot reports the effect of the treatment on workers’ performance on the coding task.” |
| sta_err_t_c | T2 | T1 vs C | stats_errors | full sample |  | ai_vs_no_ai | itt | T able B20, Fig. B4 | In statistical understanding task, treatment versus control on Score on identifying errors in statistical reasoning, for full sample | p. 40 ✓ “This plot reports the effect of the treatment on workers’ grades on each step of the statistics task.” |
| sta_vis_t_c | T2 | T1 vs C | stats_visual | full sample |  | ai_vs_no_ai | itt | T able B20, Fig. B4 | In statistical understanding task, treatment versus control on Score on visual ML questions, for full sample | p. 40 ✓ “This plot reports the effect of the treatment on workers’ grades on each step of the statistics task.” |
| sta_pro_t_c | T2 | T1 vs C | stats_prob | full sample |  | ai_vs_no_ai | itt | T able B20, Fig. B4 | In statistical understanding task, treatment versus control on Score on probability questions, for full sample | p. 40 ✓ “This plot reports the effect of the treatment on workers’ grades on each step of the statistics task.” |
| pre_pro_t_c | T3 | T1 vs C | prediction_process | full sample |  | ai_vs_no_ai | itt | T able B21, Fig. B5 | In prediction task, treatment versus control on Process Score on prediction task, for full sample | p. 39 ✓ “This table reports the effect of the treatment on the consultants performance on the prediction task.” |
| kno_1_t_c | T5 | T1 vs C | knowledge_1 | full sample |  | ai_vs_no_ai | itt | T able B7, Fig. 3 | In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (1), for full sample | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| kno_2_t_c | T5 | T1 vs C | knowledge_2 | full sample |  | ai_vs_no_ai | itt | T able B7, Fig. 3 | In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (2), for full sample | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| kno_3_t_c | T5 | T1 vs C | knowledge_3 | full sample |  | ai_vs_no_ai | itt | T able B7, Fig. 3 | In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (3), for full sample | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| kno_4_t_c | T5 | T1 vs C | knowledge_4 | full sample |  | ai_vs_no_ai | itt | T able B7, Fig. 3 | In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (4), for full sample | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| kno_5_t_c | T5 | T1 vs C | knowledge_5 | full sample |  | ai_vs_no_ai | itt | T able B7, Fig. 3 | In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (5), for full sample | p. 25 ✓ “This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment.” |
| kno_1_ass | T5 | T1 vs C | knowledge_1 | assigned relevant task |  | interaction | itt | T able B10 | In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (1), for assigned relevant task | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| kno_2_ass | T5 | T1 vs C | knowledge_2 | assigned relevant task |  | interaction | itt | T able B10 | In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (2), for assigned relevant task | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| kno_3_ass | T5 | T1 vs C | knowledge_3 | assigned relevant task |  | interaction | itt | T able B10 | In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (3), for assigned relevant task | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| kno_4_ass | T5 | T1 vs C | knowledge_4 | assigned relevant task |  | interaction | itt | T able B10 | In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (4), for assigned relevant task | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| kno_5_ass | T5 | T1 vs C | knowledge_5 | assigned relevant task |  | interaction | itt | T able B10 | In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (5), for assigned relevant task | p. 28 ✓ “For each problem the treatment is interacted with an indicator for whichever task gave the worker experience in that topic.” |
| cap_1_t_c | T6 | T1 vs C | capability_1 | full sample | post-experiment | ai_vs_no_ai | itt | T able B8, Fig. 4 | In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (1), for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| cap_2_t_c | T6 | T1 vs C | capability_2 | full sample | post-experiment | ai_vs_no_ai | itt | T able B8, Fig. 4 | In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (2), for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| cap_3_t_c | T6 | T1 vs C | capability_3 | full sample | post-experiment | ai_vs_no_ai | itt | T able B8, Fig. 4 | In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (3), for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| cap_4_t_c | T6 | T1 vs C | capability_4 | full sample | post-experiment | ai_vs_no_ai | itt | T able B8, Fig. 4 | In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (4), for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| cap_5_t_c | T6 | T1 vs C | capability_5 | full sample | post-experiment | ai_vs_no_ai | itt | T able B8, Fig. 4 | In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (5), for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| cap_6_t_c | T6 | T1 vs C | capability_6 | full sample | post-experiment | ai_vs_no_ai | itt | T able B8, Fig. 4 | In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (6), for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |
| cap_7_t_c | T6 | T1 vs C | capability_7 | full sample | post-experiment | ai_vs_no_ai | itt | T able B8, Fig. 4 | In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (7), for full sample, at post-experiment | p. 26 ✓ “This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment.” |

## b. The exhibits as printed

### T able 1 (p. 6) — Building the experimental sample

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

### T able B1 (p. 21) — Comparison of worker covariates by treatment assignment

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

### T able B2 (p. 22) — Comparing those who submit something for both tasks (primary analysis sample) to attritors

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

### T able B3 (p. 23) — Effects of AI to workers performance on data science tasks, relative to data scientists

Cells found on the page: 16/16 (table_cells).

|  | Coding Task Score (1) | Stats Task Score (2) | Prediction Task Score (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.490 ∗∗∗ | 0.201∗∗∗ | 0.172∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.036) | (0.026) | (0.042) |
| Mean Y in Control Group | -0.63 | -0.32 | -0.43 |
| Observations | 300 | 330 | 298 |
| R2 | 0.360 | 0.151 | 0.056 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions. Each outcome is normalized relative to the performance of BCG data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The third outcome is the score they got on the prediction problem, which is -1 times their mean absolute error from the correct answer. Exact definition of grading for each problem can be found in Appendix Section A. All standard errors are huber white robust.

### T able B4 (p. 23) — Effects of AI to whether or not they submit any answer on each task

Cells found on the page: 16/16 (table_cells).

|  | Stats Submitted (1) | Prediction Submitted (2) | Coding Submitted (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.062 ∗ | 0.018 | 0.069 ∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.033) | (0.035) | (0.040) |
| Mean Y in Control Group | 0.85 | 0.87 | 0.78 |
| Observations | 369 | 364 | 369 |
| R2 | 0.024 | 0.006 | 0.015 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants submitting any answer to each question. Text of problems can be found in Appendix Section A.

### T able B5 (p. 24) — Effects of AI to whether or not they get submit any answer on each task

Cells found on the page: 11/11 (table_cells).

|  | Task 1 Submitted (1) | Task 2 Submitted (2) |
|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.026 | 0.043 |
| GenAI Treatment Assigned (Trt) (SE) | (0.026) | (0.030) |
| Mean Y in Control Group | 0.88 | 0.83 |
| Observations | 573 | 573 |
| R2 | 0.014 | 0.016 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants submitting any answer to each question. Text of problems can be found in Appendix Section A.

### T able B6 (p. 24) — Effects of AI on number of minutes to complete each task

Cells found on the page: 16/16 (table_cells).

|  | Mins on Stats (1) | Mins on Prediction (2) | Mins on Coding (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 2.312 | -14.450∗∗∗ | -8.884∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (2.407) | (2.946) | (2.521) |
| Mean Y in Control Group | 63.34 | 68.48 | 78.48 |
| Observations | 327 | 318 | 303 |
| R2 | 0.021 | 0.094 | 0.058 |

*Notes:* Notes: This table analyzes the effect of the treatment on the length of time it took for consultants to finish each task, conditional on completion. The outcome in Column (1) is the number of minutes they spent on the Statistics task. The outcome in Column (2) is the number of minutes spent on the Problem Solving and Prediction task. And the outcome in Column (3) is the number of minutes spent on the Coding task. Consultants were randomly assigned two of the three tasks, and given 90 minutes maximum to complete each.

### T able B7 (p. 25) — Effects of AI treatment to post experiment data science knowledge without use of AI

Cells found on the page: 26/26 (table_cells).

|  | Data science or coding question (1) | Data science or coding question (2) | Data science or coding question (3) | Data science or coding question (4) | Data science or coding question (5) |
|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.001 | 0.025 | 0.049 ∗ | -0.004 | -0.075∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.039) | (0.027) | (0.027) | (0.052) | (0.040) |
| Mean Y in Control Group | 0.35 | 0.91 | 0.73 | 0.80 | 0.78 |
| Observations | 573 | 399 | 418 | 253 | 408 |
| R2 | 0.016 | 0.017 | 0.014 | 0.018 | 0.050 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants’ ability to answer data science and coding questions, after the conclusion of the experiment. Text of questions can be found in the Online Appendix.

### T able B8 (p. 26) — Effects of AI treatment to post experiment questions about GPT-4’s capabilities

Cells found on the page: 36/36 (table_cells).

|  | “Can GPT-4 answer [this question] correctly?” (1) | “Can GPT-4 answer [this question] correctly?” (2) | “Can GPT-4 answer [this question] correctly?” (3) | “Can GPT-4 answer [this question] correctly?” (4) | “Can GPT-4 answer [this question] correctly?” (5) | “Can GPT-4 answer [this question] correctly?” (6) | “Can GPT-4 answer [this question] correctly?” (7) |
|---|---|---|---|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 1.424 | 6.070 ∗∗ | 5.574∗∗ | 6.293∗∗∗ | 0.287 | 9.653 ∗∗∗ | 5.370∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (2.001) | (2.352) | (2.427) | (2.286) | (2.348) | (2.480) | (2.576) |
| Mean Y in Control Group | 75.82 | 73.66 | 74.75 | 69.08 | 77.93 | 67.14 | 64.93 |
| Observations | 454 | 475 | 473 | 464 | 465 | 431 | 451 |
| R2 | 0.043 | 0.023 | 0.028 | 0.026 | 0.005 | 0.086 | 0.013 |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants’ confidence in GPT-4’s ability to get the right answer on various questions, after the conclusion of the experiment. For each question, the consultant gave a percentage confidence in GPT-4’s ability to answer the question correctly. The question in Columns 1 and 4, and 5 GPT-4 usually get correct. Questions 2,3,6 and7, GPT-4 almost never get correct. Text of questions can be found in the Online Appendix.

### T able B9 (p. 27) — Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’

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

### T able B10 (p. 28) — Effects of AI treatment to post experiment data science knowledge without use of AI

Cells found on the page: 51/51 (table_cells).

|  | Data science or coding question (1) | Data science or coding question (2) | Data science or coding question (3) | Data science or coding question (4) | Data science or coding question (5) |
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

### T able B11 (p. 29) — Effects of AI to workers performance on data science tasks, relative to data scientists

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

### T able B12 (p. 30) — Effects of AI to workers performance on data science tasks, relative to data scientists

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

### T able B13 (p. 31) — Effects of AI to workers performance on data science tasks, relative to data scientists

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

### T able B14 (p. 32) — Effects of AI to workers performance on data science tasks, relative to data scientists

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

### T able B15 (p. 33) — Lee Bounds on Treatment Effects for Main Results

Cells found on the page: 18/18 (table_cells).

| Treatment effect | Lee Lower Bound | Lee Upper Bound |
|---|---|---|
| Statistics Task Score | 0.200*** | 0.194** | 0.201*** |
| Statistics Task Score (SE) | (0.026) | (0.043) | (0.043) |
| Prediction Task Score | 0.182*** | 0.157*** | 0.201*** |
| Prediction Task Score (SE) | (0.041) | (0.046) | (0.070) |
| Coding Task Score | 0.491*** | 0.471*** | 0.556*** |
| Coding Task Score (SE) | (0.038) | (0.052) | (0.054) |

*Notes:* Notes: This table analyzes the effect of the treatment on the consultants ability to correctly answer questions. The first outcome is the sum of the consultant’s score on each statistics question, divided by the total number of possible points. The second outcome is the percentage of correct steps they take in answering the coding question. The third outcome is the score they got on the prediction problem, which is their mean absolute error multiplied by -1 for ease of interpretation. Exact definition of grading can be found in Appendix Section A. All regressions include no controls.

### T able B16 (p. 34) — Effects of AI to workers performance on coding task, relative to data scientists

Cells found on the page: 60/60 (table_cells).

|  | Coding Score (1) | Coding Score (2) | Coding Score (3) | Coding Score (4) | Coding Score (5) |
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
| Masters degree |  |  | -0.072 |  | -0.074 |
| Masters degree (SE) |  |  | (0.046) |  | (0.046) |
| PhD |  |  | -0.125∗ |  | -0.117 |
| PhD (SE) |  |  | (0.072) |  | (0.072) |
| Degree in quantitative field |  |  | 0.048 |  | 0.040 |
| Degree in quantitative field (SE) |  |  | (0.045) |  | (0.045) |
| STEM |  |  | 0.063 |  | 0.045 |
| STEM (SE) |  |  | (0.040) |  | (0.043) |
| Minimal experience with prediction |  |  | -0.102∗∗ |  | -0.106∗∗ |
| Minimal experience with prediction (SE) |  |  | (0.051) |  | (0.051) |
| Some experience with prediction |  |  | 0.046 |  | 0.0002 |
| Some experience with prediction (SE) |  |  | (0.050) |  | (0.056) |
| Data visualization experience |  |  | 0.034 |  | 0.023 |
| Data visualization experience (SE) |  |  | (0.049) |  | (0.049) |
| Coding basics x Trt |  |  |  | -0.162∗ | -0.160∗ |
| Coding basics x Trt (SE) |  |  |  | (0.094) | (0.095) |
| Competent coder x Trt |  |  |  | -0.042 | -0.056 |
| Competent coder x Trt (SE) |  |  |  | (0.094) | (0.094) |
| Constant | -0.629∗∗∗ | -0.668∗∗∗ | -0.653∗∗∗ | -0.781∗∗∗ | -0.690∗∗∗ |
| Constant (SE) | (0.028) | (0.050) | (0.082) | (0.071) | (0.093) |
| Observations | 300 | 300 | 300 | 300 | 300 |
| R2 | 0.360 | 0.369 | 0.409 | 0.403 | 0.425 |

*Notes:* Notes: This table analyzes the effect of the treatment on the worker’s score on the coding task relative to the data scientists benchmark, where 0 is a perfect score. The first specification is the effect of treatment on their score. The second specification adds controls for gender, office location, native english status, and prior coding ability. The third specification is the same as column (2) but with additional controls for different measures of the workers prior technical experience. The fourth specification is the same as column (2), where the treatment is interacted with the workers prior coding experience. The fifth specification is the same as column (3), where the treatment is interacted with the workers prior coding experience.

### T able B17 (p. 35) — Effects of AI to workers performance on statistics task, relative to data scientists

Cells found on the page: 60/60 (table_cells).

|  | Statistics Score (1) | Statistics Score (2) | Statistics Score (3) | Statistics Score (4) | Statistics Score (5) |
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
| Masters degree |  |  | -0.027 |  | -0.033 |
| Masters degree (SE) |  |  | (0.032) |  | (0.032) |
| PhD |  |  | 0.004 |  | -0.015 |
| PhD (SE) |  |  | (0.052) |  | (0.051) |
| Degree in quantitative field |  |  | 0.041 |  | 0.032 |
| Degree in quantitative field (SE) |  |  | (0.032) |  | (0.031) |
| STEM |  |  | 0.0003 |  | -0.024 |
| STEM (SE) |  |  | (0.028) |  | (0.029) |
| Minimal experience with prediction |  |  | 0.048 |  | 0.036 |
| Minimal experience with prediction (SE) |  |  | (0.036) |  | (0.035) |
| Some experience with prediction |  |  | 0.121 ∗∗∗ |  | 0.066∗ |
| Some experience with prediction (SE) |  |  | (0.034) |  | (0.037) |
| Data visualization experience |  |  | 0.044 |  | 0.020 |
| Data visualization experience (SE) |  |  | (0.035) |  | (0.035) |
| Coding basics x Trt |  |  |  | -0.137∗∗ | -0.130∗∗ |
| Coding basics x Trt (SE) |  |  |  | (0.063) | (0.063) |
| Competent coder x Trt |  |  |  | -0.147∗∗ | -0.153∗∗ |
| Competent coder x Trt (SE) |  |  |  | (0.061) | (0.062) |
| Constant | -0.323∗∗∗ | -0.362∗∗∗ | -0.461∗∗∗ | -0.491∗∗∗ | -0.499∗∗∗ |
| Constant (SE) | (0.019) | (0.036) | (0.061) | (0.046) | (0.065) |
| Observations | 330 | 330 | 330 | 330 | 330 |
| R2 | 0.151 | 0.165 | 0.224 | 0.254 | 0.273 |

*Notes:* Notes: This table analyzes the effect of the treatment on the worker’s score on the statistcis task relative to the data scientists benchmark, where 0 is a perfect score. The first specification is the effect of treatment on their score. The second specification adds controls for gender, office location, native english status, and prior coding ability. The third specification is the same as column (2) but with additional controls for different measures of the workers prior technical experience. The fourth specification is the same as column (2), where the treatment is interacted with the workers prior coding experience. The fifth specification is the same as column (3), where the treatment is interacted with the workers prior coding experience.

### T able B18 (p. 36) — Effects of AI to workers performance on a prediction task, relative to data scientists

Cells found on the page: 60/60 (table_cells).

|  | Mean Absolute Error (1) | Mean Absolute Error (2) | Mean Absolute Error (3) | Mean Absolute Error (4) | Mean Absolute Error (5) |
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
| Masters degree |  |  | 0.088 ∗ |  | 0.101∗∗ |
| Masters degree (SE) |  |  | (0.050) |  | (0.050) |
| PhD |  |  | -0.084 |  | -0.076 |
| PhD (SE) |  |  | (0.089) |  | (0.089) |
| Degree in quantitative field |  |  | 0.002 |  | 0.012 |
| Degree in quantitative field (SE) |  |  | (0.048) |  | (0.049) |
| STEM |  |  | -0.016 |  | -0.046 |
| STEM (SE) |  |  | (0.045) |  | (0.048) |
| Minimal experience with prediction |  |  | -0.099∗ |  | -0.094∗ |
| Minimal experience with prediction (SE) |  |  | (0.054) |  | (0.054) |
| Some experience with prediction |  |  | -0.037 |  | -0.079 |
| Some experience with prediction (SE) |  |  | (0.057) |  | (0.065) |
| Data visualization experience |  |  | 0.050 |  | 0.030 |
| Data visualization experience (SE) |  |  | (0.052) |  | (0.053) |
| Coding basics x Trt |  |  |  | 0.051 | 0.058 |
| Coding basics x Trt (SE) |  |  |  | (0.101) | (0.101) |
| Competent coder x Trt |  |  |  | 0.173 | 0.176 ∗ |
| Competent coder x Trt (SE) |  |  |  | (0.107) | (0.107) |
| Constant | -0.432∗∗∗ | -0.491∗∗∗ | -0.516∗∗∗ | -0.494∗∗∗ | -0.515∗∗∗ |
| Constant (SE) | (0.030) | (0.055) | (0.087) | (0.077) | (0.098) |
| Observations | 298 | 298 | 298 | 298 | 298 |
| R2 | 0.056 | 0.068 | 0.101 | 0.083 | 0.120 |

*Notes:* Notes: This table analyzes the effect of the treatment on the worker’s score on the prediction problem, -1 times their mean absolute error from the correct answer, where 0 is a perfect score. The first specification is the effect of treatment on their score. The second specification adds controls for gender, office location, native english status, and prior coding ability. The third specification is the same as column (2) but with additional controls for different measures of the workers prior technical experience. The fourth specification is the same as column (2), where the treatment is interacted with the workers prior coding experience. The fifth specification is the same as column (3), where the treatment is interacted with the workers prior coding experience.

### T able B19 (p. 37) — Effect of AI treatment on workers’ coding performance, relative to data scientists

Cells found on the page: 16/16 (table_cells).

|  | Data Cleaning (1) | Data Correct (2) | Merge & Filter (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.204 ∗∗∗ | 0.440∗∗∗ | 0.738∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.032) | (0.059) | (0.061) |
| Mean Y in Control Group | -0.26 | -0.64 | -0.82 |
| Observations | 300 | 300 | 300 |
| R2 | 0.129 | 0.172 | 0.343 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants performance on the coding task. The y-axis is the worker’s binary grade on each set of actions in python, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is whether or not the worker correctly cleaned the data. The second outcome is whether or not they correctly handle nulls and duplicates. The third outcome is whether or not they correctly merge and then filter a dataset. The sample includes all experimental participants who submitted something for grading on the prediction task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### T able B20 (p. 39) — Effect of AI treatment on workers’ statistics performance, relative to data scientists

Cells found on the page: 16/16 (table_cells).

|  | Identifying Errors (1) | Visual ML Questions (2) | Probability Questions (3) |
|---|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.389 ∗∗∗ | 0.187∗∗∗ | 0.068∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.080) | (0.029) | (0.032) |
| Mean Y in Control Group | -0.42 | -0.38 | -0.22 |
| Observations | 333 | 329 | 329 |
| R2 | 0.108 | 0.127 | 0.035 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants grades on each step of the statistics task. Each outcome is the worker’s grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is the workers’ score on a problem where they must identify errors in statistical reasoning. The second outcome is their score on questions where they look at data plotted and decide what types of classifier to use on it. The third outcome is their score on probability questions. The sample includes all experimental participants who submitted something for grading on the statistics task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### T able B21 (p. 39) — Effect of AI treatment on workers’ prediction scores, relative to data scientists

Cells found on the page: 11/11 (table_cells).

|  | Mean Absolute Error (1) | Process Score (2) |
|---|---|---|
| GenAI Treatment Assigned (Trt) | 0.182 ∗∗∗ | 0.127∗∗∗ |
| GenAI Treatment Assigned (Trt) (SE) | (0.041) | (0.045) |
| Mean Y in Control Group | -0.43 | -0.38 |
| Observations | 298 | 281 |
| R2 | 0.068 | 0.036 |

*Notes:* Notes: This table reports the effect of the treatment on the consultants performance on the prediction task. Each outcome is the worker’s grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is the score they got on the prediction problem, which is -1 times their mean absolute error. The second outcome is the percentage of “correct” steps they took. The sample includes all experimental participants who submitted something for grading on the prediction task. Text of problems can be found in Appendix Section efsec:tasks. Exact definition of grading for each problem can be found in Appendix Section A. All regressions include controls for gender, location, native english status, and low tenure.

### Fig. 1 (p. 8) — Effect of AI treatment on workers’ ability to solve data science problems

Notes: This plot reports the effect of the treatment on the workers’ performance across the 3 tasks. The x-axis is the mean score for each treatment group on each set of problems, where 0 is the average for data scientists. The first outcome is the percentage of correct steps they take in answering the coding question. The second outcome is the sum of the workers’ scores on each statistics question, divided by the total number of possible points. The third outcome is the score they received on the prediction problem, which is 1 minus their mean absolute error. The wider bars indicate the 95% CIs of the mean of the treatment group relative to the mean in the control group. The narrower bars indicate the 95% CIs of the treatment and control means compared to the data scientists’ benchmark of 0. All standard errors are Huber–White robust. The sample includes all experimental participants who submitted a portion of each task for grading. The text of the problems can be found in Appendix Section A. Regression details for comparing treatment and control can be found in Appendix Table B3 and those for comparing the treatment arms to the benchmark in Appendix Table B9.

| label | value |
|---|---|
| Performance relative to data scientists | -1.00 |
| Performance relative to data scientists | -0.75 |
| Performance relative to data scientists | -0.50 |
| Performance relative to data scientists | -0.25 |
| Performance relative to data scientists | 0.00 |

Numbers found on the page: 5/5.

### Fig. 2 (p. 9) — Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience

Notes: This plot reports the effect of the treatment on the workers’ scores on each data science task according to their self-reported prior experience with coding. The x-axis is the mean score for each treatment group on each set of problems, where 0 is the benchmark set by the data scientists and -1 means that the worker received no points on the task. The first outcome is the percentage of correct steps that they take in answering the coding question. The second outcome is the sum of the workers’ scores on each statistics question, divided by the total number of possible points. The third outcome is the score they received on the prediction problem, which is -1 times their mean absolute error. Huber–White robust standard errors are based on the difference between the means of the treatment and control groups, and we plot the 95% CIs around each estimate. Because the data scientists are all at least competent coders, we cannot compare the performance of each worker in the treatment group to that of the data scientists interacted with coding experience. The sample includes all experimental participants who submitted a portion of each task for grading. The text of the problems can be found in Appendix Section A. Regression details can be found in Table B11.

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

### Fig. 3 (p. 10) — Effects of AI treatment on post-experiment data science knowledge without the use of GenAI

Notes: This analysis looks at the effect of treatment on workers’ ability to correctly answer data science questions after the conclusion of the experiment. The x-axis is the mean probability of getting the correct answer for each treatment group. The y-axis has the text of each question, with the format of the answer. A 95% CI is plotted around each estimate. The text of the questions can be found in the “postsurvey” section of the Online Appendix. Regression details can be found in Appendix Table B7.

| label | value |
|---|---|
| Share correctly answer, binary | 0.00 |
| Share correctly answer, binary | 0.25 |
| Share correctly answer, binary | 0.50 |
| Share correctly answer, binary | 0.75 |
| Share correctly answer, binary | 1.00 |
| If a coin is tossed 3 times... | 3 |

Numbers found on the page: 6/6.

### Fig. 4 (p. 11) — Effect of AI treatment on workers’ predictions about the capabilities of ChatGPT

Notes: This analysis looks at the effect of treatment on workers’ confidence in AI’s capabilities. The x-axis is the difference in workers’ confidence out of 100 that ChatGPT can answer the question correctly. A summary of the text of each question is on the y axis, with whether or not ChatGPT can obtain the correct answer. A 95% CI is plotted around each estimate. The text of the questions can be found in the “postsurvey” section of the Online Appendix [19]. Regression details can be found in Appendix Table B8.

| label | value |
|---|---|
| Confidence that GPT-4 can correctly answer | 0 |
| Confidence that GPT-4 can correctly answer | 25 |
| Confidence that GPT-4 can correctly answer | 50 |
| Confidence that GPT-4 can correctly answer | 75 |
| Confidence that GPT-4 can correctly answer | 100 |
| Q7 | 7 |
| GPT-4 | 4 |
| Q6 | 6 |
| GPT-4 | 4 |
| Q5 | 5 |
| GPT-4 | 4 |
| Q4 | 4 |
| GPT-4 | 4 |
| Q3 | 3 |
| splitting a $10 bill | 10 |
| GPT-4 | 4 |
| Q2 | 2 |
| GPT-4 | 4 |
| Q1 | 1 |
| rotates 90 clockwise | 90 |
| GPT-4 | 4 |

Numbers found on the page: 21/21.

### Fig. A1 (p. 15) — Overview of the experimental design

Notes: The registration survey is in Appendix Section ??. The pre-experiment survey and training information can be found in Appendix Section ??. The text of all three tasks can be found in Appendix Section A.2. The postexperiment survey can be found in Appendix Section ??.

| label | value |
|---|---|
| survey phase | 1 |
| survey phase | 2 |
| training phase | 3 |
| tasks phase | 4 |
| survey phase | 5 |
| training duration | 15 |
| training duration | 20 |
| tasks | 2 |
| tasks | 3 |
| task duration | 90 |

Numbers found on the page: 10/10.

### Fig. A2 (p. 19) — Outcome description and selection for the main analysis

Notes: This figure illustrates the different outcomes for each task, those selected for our main analysis and the reasoning behind the selection.

| label | value |
|---|---|
| workers in the treatment got the right answer | 5 |
| steps to get the correct answer | 10 |
| years of experience | 5 |
| correctness score | 0 |
| correctness score | 1 |
| Copyright | 2024 |

Numbers found on the page: 6/6.

### Fig. B3 (p. 38) — Effect of AI treatment on workers’ coding performance relative to that of data scientists

Notes: This plot reports the effect of the treatment on workers’ performance on the coding task. The y-axis is the worker’s binary grade on each set of actions in Python, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is whether or not the worker correctly cleans the data. The second outcome is whether or not the worker correctly handles nulls and duplicates. The third outcome is whether or not the worker correctly merges and then filters a dataset. A 95% CI is plotted around the treatment group’s mean as compared to that of the control group. The benchmark set by the data scientists is also plotted. All regressions include controls for gender, location, native English speaker status, and low tenure. The sample includes all experimental participants who submit a portion of each coding task for grading. The text of the problems can be found in Appendix Section A.2. Regression details can be found in Appendix Table B19.

| label | value |
|---|---|
| Performance relative to data scientists | -0.8 |
| Performance relative to data scientists | -0.4 |
| Performance relative to data scientists | 0.0 |

Numbers found on the page: 3/3.

### Fig. B4 (p. 40) — Effect of AI treatment on workers’ statistical performance relative to that of data scientists

Notes: This plot reports the effect of the treatment on workers’ grades on each step of the statistics task. The y-axis is the workers’ grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is the workers’ score on a problem where they must identify errors in statistical reasoning. The second outcome is their score on questions where they look at data plotted and decide which types of classifier to use on it. The third outcome is their score on probability questions. A 95% CI is plotted around the treatment group’s mean as compared to that of the control group. The benchmark set by the data scientists is also plotted. All regressions include controls for gender, location, native English speaker status, and low tenure. The sample includes all experimental participants who submit a portion of the statistics task for grading. The text of the problems can be found in Appendix Section A.2. Regression details can be found in Appendix Table B20.

| label | value |
|---|---|
| Performance relative to data scientists | -0.8 |
| Performance relative to data scientists | -0.4 |
| Performance relative to data scientists | 0.0 |

Numbers found on the page: 3/3.

### Fig. B5 (p. 41) — Effect of AI treatment on workers’ prediction performance relative to that of data scientists

Notes: This plot reports the effect of the treatment on workers’ performance on the prediction task. The y-axis is the worker’s grade on each set of problems, where 0 is a perfect score and -1 is the lowest possible score. The first outcome is the score that the worker receives on the prediction problem, which is -1 times his or her mean absolute error. The second outcome is the percentage of “correct” steps the worker takes. A 95% CI is plotted around the treatment group’s mean as compared to that of the control group. The benchmark set by the data scientists is also plotted. All regressions include controls for gender, location, native English speaker status, and low tenure. The sample includes all experimental participants who submit a portion of the statistics task for grading. The text of the problems can be found in Appendix Section A.2. Regression details can be found in Appendix Table B21.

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

- p. 2 ✓ “In this paper, we run a randomized controlled trial (RCT) involving 986 consultants at the BCG, a global management consulting firm.” — RCT sample size
- p. 2 ✓ “For the 487 participants who submitted output for these tasks, we measure the treatment and control group workers’ performance by comparing their output to a benchmark set by the performance of data scientists (who perform the tasks without access to GenAI) who regularly perform these types of tasks.” — analysis sample size
- p. 2 ✓ “Each participant is randomly assigned two of three 90-minute tasks.” — task assignment and duration
- p. 3 ✓ “On scores normalized to 0, which is the average performance of data scientists, treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” — treatment effects on scores
- p. 4 ✓ “The initial sample of 986 workers was split equally into treatment and control groups, of which 573 workers began the survey.” — survey participants
- p. 4 ✓ “Our analysis sample consisted of 487 participants who completed the two tasks.” — final analysis sample
- p. 4 ✓ “2. A 15-20 minute tailored training to each experimental condition.” — training duration
- p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark for the “typical performance of a data scientist.”” — benchmark sample size
- p. 5 ✓ “This sample included 487 workers across the treatment and control groups.” — analysis sample
- p. 5 ✓ “However, more than 60% reported either having never coded before or knowing only the basics of coding.” — coding background of participants
- p. 5 ✓ “Each task was intended to take 90 minutes to complete, and thus, to avoid fatigue, we assigned each participant two of the three tasks randomly, with the task order being randomized.” — task assignment and duration
- p. 5 ✓ “To obtain the correct answer, a worker must take 10 correct steps, and thus, we also measured the percentage of the correct steps taken by the worker.” — coding task steps
- p. 6 ✓ “On the coding task, treated workers performed 49 percentage points better than did workers in the control group.” — treatment effect on coding task
- p. 7 ✓ “In the 90 minutes allotted for the coding task, no worker in the control group achieved a perfect score, while five workers in the treatment group achieved a perfect score.” — perfect scores on coding task
- p. 7 ✓ “On average, control group workers were 63 percentage points away from the performance of data scientists, while treatment group workers were only 14 percentage points away.” — distance from benchmark on coding
- p. 7 ✓ “On the statistical understanding problem, the treatment group performed only 12 percentage points lower than the benchmark, although we can reject with 95% confidence that they performed as well as the data scientists.” — treatment group performance on stats
- p. 7 ✓ “In the control group, workers’ performance was on average 32 percentage points lower than that of the data scientists.” — control group performance on stats
- p. 7 ✓ “On the prediction problem, compared with control group workers, treated workers obtain results 17 percentage points closer to those of data scientists.” — treatment effect on prediction task
- p. 7 ✓ “For ease of interpretation, we multiply this error term by -1 so that a score of 0 implies that workers submitted a correct vector and a score of -1 denotes a vector that is orthogonal to any baseline answer. The control group had an average score of -0.43.” — control group prediction score
- p. 7 ✓ “The treatment group performed better, with an average score of -0.26, but we can reject with 95% confidence that they performed as well as did the data scientists.” — treatment group prediction score
- p. 7 ✓ “Among those with prior coding experience, the control group’s average score on the coding task was 56 percentage points away from the data scientists’ benchmark, while the treated workers scored a mere 5 percentage points less than the data scientists.” — coding scores for competent coders
- p. 7 ✓ “On the statistics task, the control group’s competent coders performed 21 percentage points away from the benchmark, while the treated workers scored 5 percentage points away.” — stats scores for competent coders
- p. 7 ✓ “On the prediction task, competent coders in the treatment group performed 27 percentage points better than did those in the control group but remained 20 percentage points away from the data scientists’ benchmark.” — prediction scores for competent coders
- p. 8 ✓ “In the postexperiment survey, workers are asked five questions on topics related to their tasks.” — postexperiment survey questions
- p. 9 ✓ “Before and after the experiment, we pose seven questions (or prompts) and ask the workers to report their opinions on the likelihood of ChatGPT correctly answering the questions [19].” — ChatGPT capability questions
- p. 9 ✓ “ChatGPT is unable to answer 5 of the questions given before the experiment and 4 of the questions given after the experiment.” — ChatGPT failure rates on questions
- p. 9 ✓ “Workers in both groups are optimistic about ChatGPT’s capabilities—the base rate for each question is between 65 and 78%.” — baseline optimism for ChatGPT
- p. 9 ✓ “For all four of the questions that ChatGPT cannot answer, treated workers report a 5 to 10 percentage point greater likelihood that it can correctly answer each question.” — overconfidence of treated workers
- p. 10 ✓ “For the 5 problems that ChatGPT cannot solve, 80% of the workers believe that ChatGPT can solve at least 3 problems.” — pre-experiment overconfidence
- p. 10 ✓ “Therefore, we label workers as overconfident if they believe that ChatGPT can solve at least 4 of the 5 problems that it cannot solve.” — definition of overconfident worker
- p. 16 ✓ “We divide the task into ten distinct steps, as described in the coding task rubric (Online Appendix Section A).” — coding task grading rubric
- p. 18 ✓ “The final score we give workers on the prediction problem is 1 minus the loss score so that the score is between (0 , 1), where 1 is a perfect score.” — prediction problem scoring

## c. The estimates mapped to the estimands

### cod_sub_t_c — In coding task, treatment versus control on Submitted the coding task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_sub_t_c_b4 | main | T able B4, col Coding Submitted (3), row GenAI Treatment Assigned (Trt) | Linear regression without controls |  | 0.78 |  |  |  |  | 369 | 0.069 ∗ | 0.069 | regression_coefficient | probability | 0.04 |  |  | ∗ |  |  | p. 23 ✗ “0.069 ∗” | p. 3 ✓ “Treated workers are more likely to submit answers for the three tasks” |
| cod_sub_t_c_1 | supporting | T able 1, panel Effect of treatment on submitting each task, col Treatment (N), row ,→ completed coding task | Simple difference in submitted counts between groups. | 133 |  |  | 167 |  |  | 300 |  |  | other | count |  |  | 0.01 | 0.01 |  |  | p. 6 ✗ “167” |  |

*Why cod_sub_t_c_b4 is the main estimate:* Main regression table reporting average treatment effects on submitting each task.

### sta_sub_t_c — In statistical understanding task, treatment versus control on Submitted the statistics task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_sub_t_c_b4 | main | T able B4, col Stats Submitted (1), row GenAI Treatment Assigned (Trt) | Linear regression without controls |  | 0.85 |  |  |  |  | 369 | 0.062 ∗ | 0.062 | regression_coefficient | probability | 0.033 |  |  | ∗ |  |  | p. 23 ✗ “0.062 ∗” | p. 3 ✓ “Treated workers are more likely to submit answers for the three tasks” |

*Why sta_sub_t_c_b4 is the main estimate:* Main regression table reporting average treatment effects on submitting each task.

### pre_sub_t_c — In prediction task, treatment versus control on Submitted the prediction task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_sub_t_c_b4 | main | T able B4, col Prediction Submitted (2), row GenAI Treatment Assigned (Trt) | Linear regression without controls |  | 0.87 |  |  |  |  | 364 | 0.018 | 0.018 | regression_coefficient | probability | 0.035 |  |  |  |  |  | p. 23 ✗ “0.018” | p. 3 ✓ “Treated workers are more likely to submit answers for the three tasks” |

*Why pre_sub_t_c_b4 is the main estimate:* Main regression table reporting average treatment effects on submitting each task.

### tsk_sub1_t_c — In any assigned data science task, treatment versus control on Submitted any answer on the assigned task, for full sample, at first task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tsk_sub1_t_c_b5 | main | T able B5, col Task 1 Submitted (1), row GenAI Treatment Assigned (Trt) | Linear regression without controls |  | 0.88 |  |  |  |  | 573 | 0.026 | 0.026 | regression_coefficient | probability | 0.026 |  |  |  |  |  | p. 24 ✗ “0.026” |  |

*Why tsk_sub1_t_c_b5 is the main estimate:* Main table evaluating effect on first assigned task submission.

### tsk_sub2_t_c — In any assigned data science task, treatment versus control on Submitted any answer on the assigned task, for full sample, at second task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tsk_sub2_t_c_b5 | main | T able B5, col Task 2 Submitted (2), row GenAI Treatment Assigned (Trt) | Linear regression without controls |  | 0.83 |  |  |  |  | 573 | 0.043 | 0.043 | regression_coefficient | probability | 0.03 |  |  |  |  |  | p. 24 ✗ “0.043” |  |

*Why tsk_sub2_t_c_b5 is the main estimate:* Main table evaluating effect on second assigned task submission.

### cod_tim_t_c — In coding task, treatment versus control on Minutes to complete coding task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_tim_t_c_b6 | main | T able B6, col Mins on Coding (3), row GenAI Treatment Assigned (Trt) | Linear regression conditional on completion |  | 78.48 |  |  |  |  | 303 | -8.884∗∗∗ | -8.884 | regression_coefficient | minutes | 2.521 |  |  | ∗∗∗ |  |  | p. 24 ✗ “-8.884∗∗∗” | p. 3 ✓ “take less time to submit answers for the prediction and coding problems than do those workers in the control group.” |

*Why cod_tim_t_c_b6 is the main estimate:* Main table evaluating effect on time taken per task.

### sta_tim_t_c — In statistical understanding task, treatment versus control on Minutes to complete stats task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_tim_t_c_b6 | main | T able B6, col Mins on Stats (1), row GenAI Treatment Assigned (Trt) | Linear regression conditional on completion |  | 63.34 |  |  |  |  | 327 | 2.312 | 2.312 | regression_coefficient | minutes | 2.407 |  |  |  |  |  | p. 24 ✗ “2.312” |  |

*Why sta_tim_t_c_b6 is the main estimate:* Main table evaluating effect on time taken per task.

### pre_tim_t_c — In prediction task, treatment versus control on Minutes to complete prediction task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_tim_t_c_b6 | main | T able B6, col Mins on Prediction (2), row GenAI Treatment Assigned (Trt) | Linear regression conditional on completion |  | 68.48 |  |  |  |  | 318 | -14.450∗∗∗ | -14.45 | regression_coefficient | minutes | 2.946 |  |  | ∗∗∗ |  |  | p. 24 ✗ “-14.450∗∗∗” | p. 3 ✓ “take less time to submit answers for the prediction and coding problems than do those workers in the control group.” |

*Why pre_tim_t_c_b6 is the main estimate:* Main table evaluating effect on time taken per task.

### cod_sco_t_c — In coding task, treatment versus control on Coding Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_sco_t_c_b3 | main | T able B3, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | Linear regression of normalized scores |  | -0.63 |  |  |  |  | 300 | 0.490 ∗∗∗ | 0.49 | regression_coefficient | score | 0.036 |  |  | ∗∗∗ |  |  | p. 23 ✗ “0.490 ∗∗∗” | p. 3 ✓ “treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” |
| cod_sco_t_c_lee | robustness | T able B15, col Treatment effect, row Coding Task Score | Lee Bounds on Treatment Effects |  |  |  |  |  |  |  | 0.491*** | 0.491 | regression_coefficient | score | 0.038 | [0.471, 0.556] |  | *** |  |  | p. 33 ✗ “0.491***” |  |

*Why cod_sco_t_c_b3 is the main estimate:* Main table providing the primary treatment effects on performance scores.

### cod_sco_t_b — In coding task, treatment versus Data scientists benchmark on Coding Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_sco_t_b_b9 | main | T able B9, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | Linear regression of scores minus the benchmark (where benchmark=0) |  | 0 |  |  |  |  | 331 | -0.140* | -0.14 | mean_difference | score | 0.0833 |  |  | * |  |  | p. 27 ✗ “-0.140*” | p. 7 ✓ “while treatment group workers were only 14 percentage points away.” |

*Why cod_sco_t_b_b9 is the main estimate:* Main table evaluating treatment performance against data scientists benchmark.

### cod_sco_c_b — In coding task, control versus Data scientists benchmark on Coding Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_sco_c_b_b9 | main | T able B9, col Coding Task Score (1), row Control Assigned | Linear regression of scores minus the benchmark (where benchmark=0) |  | 0 |  |  |  |  | 331 | -0.629*** | -0.629 | mean_difference | score | 0.0809 |  |  | *** |  |  | p. 27 ✗ “-0.629***” | p. 7 ✓ “On average, control group workers were 63 percentage points away from the performance of data scientists” |

*Why cod_sco_c_b_b9 is the main estimate:* Main table evaluating control performance against data scientists benchmark.

### sta_sco_t_c — In statistical understanding task, treatment versus control on Statistics Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_sco_t_c_b3 | main | T able B3, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | Linear regression of normalized scores |  | -0.32 |  |  |  |  | 330 | 0.201∗∗∗ | 0.201 | regression_coefficient | score | 0.026 |  |  | ∗∗∗ |  |  | p. 23 ✗ “0.201∗∗∗” | p. 3 ✓ “treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” |

*Why sta_sco_t_c_b3 is the main estimate:* Main table providing the primary treatment effects on performance scores.

### sta_sco_t_b — In statistical understanding task, treatment versus Data scientists benchmark on Statistics Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_sco_t_b_b9 | main | T able B9, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | Linear regression of scores minus the benchmark (where benchmark=0) |  | 0 |  |  |  |  | 357 | -0.123*** | -0.123 | mean_difference | score | 0.0439 |  |  | *** |  |  | p. 27 ✗ “-0.123***” | p. 7 ✓ “On the statistical understanding problem, the treatment group performed only 12 percentage points lower than the benchmark” |

*Why sta_sco_t_b_b9 is the main estimate:* Main table evaluating treatment performance against data scientists benchmark.

### sta_sco_c_b — In statistical understanding task, control versus Data scientists benchmark on Statistics Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_sco_c_b_b9 | main | T able B9, col Stats Task Score (2), row Control Assigned | Linear regression of scores minus the benchmark (where benchmark=0) |  | 0 |  |  |  |  | 357 | -0.323*** | -0.323 | mean_difference | score | 0.0437 |  |  | *** |  |  | p. 27 ✗ “-0.323***” | p. 7 ✓ “In the control group, workers’ performance was on average 32 percentage points lower than that of the data scientists.” |

*Why sta_sco_c_b_b9 is the main estimate:* Main table evaluating control performance against data scientists benchmark.

### pre_sco_t_c — In prediction task, treatment versus control on Prediction Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_sco_t_c_b3 | main | T able B3, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | Linear regression of normalized scores |  | -0.43 |  |  |  |  | 298 | 0.172∗∗∗ | 0.172 | regression_coefficient | score | 0.042 |  |  | ∗∗∗ |  |  | p. 23 ✗ “0.172∗∗∗” | p. 3 ✓ “treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” |

*Why pre_sco_t_c_b3 is the main estimate:* Main table providing the primary treatment effects on performance scores.

### pre_sco_t_b — In prediction task, treatment versus Data scientists benchmark on Prediction Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_sco_t_b_b9 | main | T able B9, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | Linear regression of scores minus the benchmark (where benchmark=0) |  | 0 |  |  |  |  | 342 | 0.260*** | 0.26 | mean_difference | score | 0.0238 |  |  | *** |  |  | p. 27 ✗ “0.260***” | p. 7 ✓ “The treatment group performed better, with an average score of -0.26” |

*Why pre_sco_t_b_b9 is the main estimate:* Main table evaluating treatment performance against data scientists benchmark.

### pre_sco_c_b — In prediction task, control versus Data scientists benchmark on Prediction Task Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_sco_c_b_b9 | main | T able B9, col Prediction Task Score (3), row Control Assigned | Linear regression of scores minus the benchmark (where benchmark=0) |  | 0 |  |  |  |  | 342 | 0.432*** | 0.432 | mean_difference | score | 0.0345 |  |  | *** |  |  | p. 27 ✗ “0.432***” | p. 7 ✓ “The control group had an average score of -0.43.” |

*Why pre_sco_c_b_b9 is the main estimate:* Main table evaluating control performance against data scientists benchmark.

### cod_sco_exp — In coding task, treatment versus control on Coding Task Score, for prior coding experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_sco_exp_b11_comp | main | T able B11, col Coding Task Score (1), row Competent coder x Trt | Linear regression including interactions with coding expertise |  | -0.63 |  |  |  |  | 300 | -0.038 | -0.038 | interaction | score | 0.085 |  |  |  |  |  | p. 29 ✗ “-0.038” |  |
| cod_sco_exp_b11_basic | supporting | T able B11, col Coding Task Score (1), row Coding basics x Trt | Linear regression including interactions with coding expertise |  | -0.63 |  |  |  |  | 300 | -0.131 | -0.131 | interaction | score | 0.08 |  |  |  |  |  | p. 29 ✗ “-0.131” |  |

*Why cod_sco_exp_b11_comp is the main estimate:* Main specification showing heterogeneous effect by prior coding experience (competent coder).

### sta_sco_exp — In statistical understanding task, treatment versus control on Statistics Task Score, for prior coding experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_sco_exp_b11_comp | main | T able B11, col Stats Task Score (2), row Competent coder x Trt | Linear regression including interactions with coding expertise |  | -0.32 |  |  |  |  | 330 | -0.154∗∗ | -0.154 | interaction | score | 0.062 |  |  | ∗∗ |  |  | p. 29 ✗ “-0.154∗∗” |  |

*Why sta_sco_exp_b11_comp is the main estimate:* Main specification showing heterogeneous effect by prior coding experience (competent coder).

### pre_sco_exp — In prediction task, treatment versus control on Prediction Task Score, for prior coding experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_sco_exp_b11_comp | main | T able B11, col Prediction Task Score (3), row Competent coder x Trt | Linear regression including interactions with coding expertise |  | -0.43 |  |  |  |  | 298 | 0.175 | 0.175 | interaction | score | 0.112 |  |  |  |  |  | p. 29 ✗ “0.175” | p. 7 ✓ “On the prediction task, competent coders in the treatment group performed 27 percentage points better than did those in the control group” |

*Why pre_sco_exp_b11_comp is the main estimate:* Main specification showing heterogeneous effect by prior coding experience (competent coder).

### pre_mae_exp — In prediction task, treatment versus control on Mean Absolute Error on prediction task, for prior coding experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_mae_exp_b18_comp | main | T able B18, col Mean Absolute Error (4), row Competent coder x Trt | Linear regression including interactions with coding expertise on MAE |  |  |  |  |  |  | 298 | 0.173 | 0.173 | interaction | score | 0.107 |  |  |  |  |  | p. 36 ✗ “0.173” |  |

*Why pre_mae_exp_b18_comp is the main estimate:* Appendix table robustness check predicting MAE for prior coding experience.

### cod_sco_kno — In coding task, treatment versus control on Coding Task Score, for knowledge of GPT's strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_sco_kno_b12 | main | T able B12, col Coding Task Score (1), row Knowledge of GPT’s strengths x Trt | Linear regression interacting treatment with knowledge dummy |  | -0.63 |  |  |  |  | 300 | -0.062 | -0.062 | interaction | score | 0.088 |  |  |  |  |  | p. 30 ✗ “-0.062” |  |

*Why cod_sco_kno_b12 is the main estimate:* Main specification showing heterogeneous effect by knowledge of GPT's strengths.

### sta_sco_kno — In statistical understanding task, treatment versus control on Statistics Task Score, for knowledge of GPT's strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_sco_kno_b12 | main | T able B12, col Stats Task Score (2), row Knowledge of GPT’s strengths x Trt | Linear regression interacting treatment with knowledge dummy |  | -0.32 |  |  |  |  | 330 | 0.080 | 0.08 | interaction | score | 0.063 |  |  |  |  |  | p. 30 ✗ “0.080” |  |

*Why sta_sco_kno_b12 is the main estimate:* Main specification showing heterogeneous effect by knowledge of GPT's strengths.

### pre_sco_kno — In prediction task, treatment versus control on Prediction Task Score, for knowledge of GPT's strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_sco_kno_b12 | main | T able B12, col Prediction Task Score (3), row Knowledge of GPT’s strengths x Trt | Linear regression interacting treatment with knowledge dummy |  | -0.43 |  |  |  |  | 298 | 0.195 ∗∗ | 0.195 | interaction | score | 0.098 |  |  | ∗∗ |  |  | p. 30 ✗ “0.195 ∗∗” |  |

*Why pre_sco_kno_b12 is the main estimate:* Main specification showing heterogeneous effect by knowledge of GPT's strengths.

### cod_sco_ove — In coding task, treatment versus control on Coding Task Score, for overconfidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_sco_ove_b13 | main | T able B13, col Coding Task Score (1), row Overconfident x Trt | Linear regression interacting treatment with overconfident dummy |  | -0.63 |  |  |  |  | 300 | -0.046 | -0.046 | interaction | score | 0.072 |  |  |  |  |  | p. 31 ✗ “-0.046” |  |

*Why cod_sco_ove_b13 is the main estimate:* Main specification showing heterogeneous effect by overconfidence.

### sta_sco_ove — In statistical understanding task, treatment versus control on Statistics Task Score, for overconfidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_sco_ove_b13 | main | T able B13, col Stats Task Score (2), row Overconfident x Trt | Linear regression interacting treatment with overconfident dummy |  | -0.32 |  |  |  |  | 330 | -0.094∗ | -0.094 | interaction | score | 0.052 |  |  | ∗ |  |  | p. 31 ✗ “-0.094∗” |  |

*Why sta_sco_ove_b13 is the main estimate:* Main specification showing heterogeneous effect by overconfidence.

### pre_sco_ove — In prediction task, treatment versus control on Prediction Task Score, for overconfidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_sco_ove_b13 | main | T able B13, col Prediction Task Score (3), row Overconfident x Trt | Linear regression interacting treatment with overconfident dummy |  | -0.43 |  |  |  |  | 298 | -0.087 | -0.087 | interaction | score | 0.083 |  |  |  |  |  | p. 31 ✗ “-0.087” |  |

*Why pre_sco_ove_b13 is the main estimate:* Main specification showing heterogeneous effect by overconfidence.

### cod_sco_qua — In coding task, treatment versus control on Coding Task Score, for quantitative degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_sco_qua_b14 | main | T able B14, col Coding Task Score (1), row Quant Degree x Trt | Linear regression interacting treatment with quantitative degree dummy |  | -0.63 |  |  |  |  | 300 | 0.090 | 0.09 | interaction | score | 0.081 |  |  |  |  |  | p. 32 ✗ “0.090” |  |

*Why cod_sco_qua_b14 is the main estimate:* Main specification showing heterogeneous effect by quantitative degree.

### sta_sco_qua — In statistical understanding task, treatment versus control on Statistics Task Score, for quantitative degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_sco_qua_b14 | main | T able B14, col Stats Task Score (2), row Quant Degree x Trt | Linear regression interacting treatment with quantitative degree dummy |  | -0.32 |  |  |  |  | 330 | 0.089 | 0.089 | interaction | score | 0.057 |  |  |  |  |  | p. 32 ✗ “0.089” |  |

*Why sta_sco_qua_b14 is the main estimate:* Main specification showing heterogeneous effect by quantitative degree.

### pre_sco_qua — In prediction task, treatment versus control on Prediction Task Score, for quantitative degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_sco_qua_b14 | main | T able B14, col Prediction Task Score (3), row Quant Degree x Trt | Linear regression interacting treatment with quantitative degree dummy |  | -0.43 |  |  |  |  | 298 | -0.070 | -0.07 | interaction | score | 0.093 |  |  |  |  |  | p. 32 ✗ “-0.070” |  |

*Why pre_sco_qua_b14 is the main estimate:* Main specification showing heterogeneous effect by quantitative degree.

### pre_mae_t_c — In prediction task, treatment versus control on Mean Absolute Error on prediction task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_mae_t_c_b21 | main | T able B21, col Mean Absolute Error (1), row GenAI Treatment Assigned (Trt) | Linear regression predicting negative MAE with controls |  | -0.43 |  |  |  |  | 298 | 0.182 ∗∗∗ | 0.182 | regression_coefficient | score | 0.041 |  |  | ∗∗∗ |  |  | p. 39 ✗ “0.182 ∗∗∗” |  |

*Why pre_mae_t_c_b21 is the main estimate:* Main table evaluating alternative metric MAE on prediction task performance.

### cod_cle_t_c — In coding task, treatment versus control on Correctly cleans the data, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_cle_t_c_b19 | main | T able B19, col Data Cleaning (1), row GenAI Treatment Assigned (Trt) | Linear regression with demographic controls on binary grade |  | -0.26 |  |  |  |  | 300 | 0.204 ∗∗∗ | 0.204 | regression_coefficient | score | 0.032 |  |  | ∗∗∗ |  |  | p. 37 ✗ “0.204 ∗∗∗” |  |

*Why cod_cle_t_c_b19 is the main estimate:* Main regression table evaluating process steps for coding.

### cod_cor_t_c — In coding task, treatment versus control on Correctly handles nulls and duplicates, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_cor_t_c_b19 | main | T able B19, col Data Correct (2), row GenAI Treatment Assigned (Trt) | Linear regression with demographic controls on binary grade |  | -0.64 |  |  |  |  | 300 | 0.440∗∗∗ | 0.44 | regression_coefficient | score | 0.059 |  |  | ∗∗∗ |  |  | p. 37 ✗ “0.440∗∗∗” |  |

*Why cod_cor_t_c_b19 is the main estimate:* Main regression table evaluating process steps for coding.

### cod_mer_t_c — In coding task, treatment versus control on Correctly merges and filters a dataset, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cod_mer_t_c_b19 | main | T able B19, col Merge & Filter (3), row GenAI Treatment Assigned (Trt) | Linear regression with demographic controls on binary grade |  | -0.82 |  |  |  |  | 300 | 0.738∗∗∗ | 0.738 | regression_coefficient | score | 0.061 |  |  | ∗∗∗ |  |  | p. 37 ✗ “0.738∗∗∗” |  |

*Why cod_mer_t_c_b19 is the main estimate:* Main regression table evaluating process steps for coding.

### sta_err_t_c — In statistical understanding task, treatment versus control on Score on identifying errors in statistical reasoning, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_err_t_c_b20 | main | T able B20, col Identifying Errors (1), row GenAI Treatment Assigned (Trt) | Linear regression with controls evaluating identifying errors score |  | -0.42 |  |  |  |  | 333 | 0.389 ∗∗∗ | 0.389 | regression_coefficient | score | 0.08 |  |  | ∗∗∗ |  |  | p. 39 ✗ “0.389 ∗∗∗” |  |

*Why sta_err_t_c_b20 is the main estimate:* Main regression table evaluating step scores for stats task.

### sta_vis_t_c — In statistical understanding task, treatment versus control on Score on visual ML questions, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_vis_t_c_b20 | main | T able B20, col Visual ML Questions (2), row GenAI Treatment Assigned (Trt) | Linear regression with controls evaluating visual ML questions score |  | -0.38 |  |  |  |  | 329 | 0.187∗∗∗ | 0.187 | regression_coefficient | score | 0.029 |  |  | ∗∗∗ |  |  | p. 39 ✗ “0.187∗∗∗” |  |

*Why sta_vis_t_c_b20 is the main estimate:* Main regression table evaluating step scores for stats task.

### sta_pro_t_c — In statistical understanding task, treatment versus control on Score on probability questions, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sta_pro_t_c_b20 | main | T able B20, col Probability Questions (3), row GenAI Treatment Assigned (Trt) | Linear regression with controls evaluating probability questions score |  | -0.22 |  |  |  |  | 329 | 0.068∗∗ | 0.068 | regression_coefficient | score | 0.032 |  |  | ∗∗ |  |  | p. 39 ✗ “0.068∗∗” |  |

*Why sta_pro_t_c_b20 is the main estimate:* Main regression table evaluating step scores for stats task.

### pre_pro_t_c — In prediction task, treatment versus control on Process Score on prediction task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_pro_t_c_b21 | main | T able B21, col Process Score (2), row GenAI Treatment Assigned (Trt) | Linear regression predicting Process Score with controls |  | -0.38 |  |  |  |  | 281 | 0.127∗∗∗ | 0.127 | regression_coefficient | score | 0.045 |  |  | ∗∗∗ |  |  | p. 39 ✗ “0.127∗∗∗” |  |

*Why pre_pro_t_c_b21 is the main estimate:* Main table evaluating alternative metric Process Score on prediction task.

### kno_1_t_c — In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (1), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kno_1_t_c_b7 | main | T able B7, col Data science or coding question (1), row GenAI Treatment Assigned (Trt) | Linear regression comparing post survey responses without controls |  | 0.35 |  |  |  |  | 573 | 0.001 | 0.001 | regression_coefficient | probability | 0.039 |  |  |  |  |  | p. 25 ✗ “0.001” |  |

*Why kno_1_t_c_b7 is the main estimate:* Main table analyzing post experiment unassisted knowledge on question 1.

### kno_2_t_c — In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (2), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kno_2_t_c_b7 | main | T able B7, col Data science or coding question (2), row GenAI Treatment Assigned (Trt) | Linear regression comparing post survey responses without controls |  | 0.91 |  |  |  |  | 399 | 0.025 | 0.025 | regression_coefficient | probability | 0.027 |  |  |  |  |  | p. 25 ✗ “0.025” |  |

*Why kno_2_t_c_b7 is the main estimate:* Main table analyzing post experiment unassisted knowledge on question 2.

### kno_3_t_c — In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (3), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kno_3_t_c_b7 | main | T able B7, col Data science or coding question (3), row GenAI Treatment Assigned (Trt) | Linear regression comparing post survey responses without controls |  | 0.73 |  |  |  |  | 418 | 0.049 ∗ | 0.049 | regression_coefficient | probability | 0.027 |  |  | ∗ |  |  | p. 25 ✗ “0.049 ∗” |  |

*Why kno_3_t_c_b7 is the main estimate:* Main table analyzing post experiment unassisted knowledge on question 3.

### kno_4_t_c — In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (4), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kno_4_t_c_b7 | main | T able B7, col Data science or coding question (4), row GenAI Treatment Assigned (Trt) | Linear regression comparing post survey responses without controls |  | 0.8 |  |  |  |  | 253 | -0.004 | -0.004 | regression_coefficient | probability | 0.052 |  |  |  |  |  | p. 25 ✗ “-0.004” |  |

*Why kno_4_t_c_b7 is the main estimate:* Main table analyzing post experiment unassisted knowledge on question 4.

### kno_5_t_c — In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (5), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kno_5_t_c_b7 | main | T able B7, col Data science or coding question (5), row GenAI Treatment Assigned (Trt) | Linear regression comparing post survey responses without controls |  | 0.78 |  |  |  |  | 408 | -0.075∗ | -0.075 | regression_coefficient | probability | 0.04 |  |  | ∗ |  |  | p. 25 ✗ “-0.075∗” |  |

*Why kno_5_t_c_b7 is the main estimate:* Main table analyzing post experiment unassisted knowledge on question 5.

### kno_1_ass — In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (1), for assigned relevant task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kno_1_ass_b10 | main | T able B10, col Data science or coding question (1), row Assigned Coding Task x Trt | Linear regression adding assigned task interaction term. |  |  |  |  |  |  | 505 | 0.040 | 0.04 | interaction | probability | 0.088 |  |  |  |  |  | p. 28 ✗ “0.040” |  |

*Why kno_1_ass_b10 is the main estimate:* Main robustness check table evaluating learning dependent on assigned task interaction.

### kno_2_ass — In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (2), for assigned relevant task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kno_2_ass_b10 | main | T able B10, col Data science or coding question (2), row Assigned Stats Task x Trt | Linear regression adding assigned task interaction term. |  |  |  |  |  |  | 399 | -0.012 | -0.012 | interaction | probability | 0.057 |  |  |  |  |  | p. 28 ✗ “-0.012” |  |

*Why kno_2_ass_b10 is the main estimate:* Main robustness check table evaluating learning dependent on assigned task interaction.

### kno_3_ass — In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (3), for assigned relevant task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kno_3_ass_b10 | main | T able B10, col Data science or coding question (3), row Assigned Prediction Task x Trt | Linear regression adding assigned task interaction term. |  |  |  |  |  |  | 418 | 0.090 ∗ | 0.09 | interaction | probability | 0.055 |  |  | ∗ |  |  | p. 28 ✗ “0.090 ∗” |  |

*Why kno_3_ass_b10 is the main estimate:* Main robustness check table evaluating learning dependent on assigned task interaction.

### kno_4_ass — In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (4), for assigned relevant task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kno_4_ass_b10 | main | T able B10, col Data science or coding question (4), row Assigned Prediction Task x Trt | Linear regression adding assigned task interaction term. |  |  |  |  |  |  | 253 | -0.152 | -0.152 | interaction | probability | 0.101 |  |  |  |  |  | p. 28 ✗ “-0.152” |  |

*Why kno_4_ass_b10 is the main estimate:* Main robustness check table evaluating learning dependent on assigned task interaction.

### kno_5_ass — In post-experiment knowledge survey, treatment versus control on Correctly answer data science or coding question (5), for assigned relevant task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kno_5_ass_b10 | main | T able B10, col Data science or coding question (5), row Assigned Prediction Task x Trt | Linear regression adding assigned task interaction term. |  |  |  |  |  |  | 408 | -0.207∗∗ | -0.207 | interaction | probability | 0.086 |  |  | ∗∗ |  |  | p. 28 ✗ “-0.207∗∗” |  |

*Why kno_5_ass_b10 is the main estimate:* Main robustness check table evaluating learning dependent on assigned task interaction.

### cap_1_t_c — In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (1), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap_1_t_c_b8 | main | T able B8, col “Can GPT-4 answer [this question] correctly?” (1), row GenAI Treatment Assigned (Trt) | Linear regression comparing post experiment estimated confidence scores. |  | 75.82 |  |  |  |  | 454 | 1.424 | 1.424 | regression_coefficient | Percentage | 2.001 |  |  |  |  |  | p. 26 ✗ “1.424” |  |

*Why cap_1_t_c_b8 is the main estimate:* Main regression table evaluating confidence in GPT-4 for question 1.

### cap_2_t_c — In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (2), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap_2_t_c_b8 | main | T able B8, col “Can GPT-4 answer [this question] correctly?” (2), row GenAI Treatment Assigned (Trt) | Linear regression comparing post experiment estimated confidence scores. |  | 73.66 |  |  |  |  | 475 | 6.070 ∗∗ | 6.07 | regression_coefficient | Percentage | 2.352 |  |  | ∗∗ |  |  | p. 26 ✗ “6.070 ∗∗” |  |

*Why cap_2_t_c_b8 is the main estimate:* Main regression table evaluating confidence in GPT-4 for question 2.

### cap_3_t_c — In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (3), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap_3_t_c_b8 | main | T able B8, col “Can GPT-4 answer [this question] correctly?” (3), row GenAI Treatment Assigned (Trt) | Linear regression comparing post experiment estimated confidence scores. |  | 74.75 |  |  |  |  | 473 | 5.574∗∗ | 5.574 | regression_coefficient | Percentage | 2.427 |  |  | ∗∗ |  |  | p. 26 ✗ “5.574∗∗” |  |

*Why cap_3_t_c_b8 is the main estimate:* Main regression table evaluating confidence in GPT-4 for question 3.

### cap_4_t_c — In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (4), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap_4_t_c_b8 | main | T able B8, col “Can GPT-4 answer [this question] correctly?” (4), row GenAI Treatment Assigned (Trt) | Linear regression comparing post experiment estimated confidence scores. |  | 69.08 |  |  |  |  | 464 | 6.293∗∗∗ | 6.293 | regression_coefficient | Percentage | 2.286 |  |  | ∗∗∗ |  |  | p. 26 ✗ “6.293∗∗∗” |  |

*Why cap_4_t_c_b8 is the main estimate:* Main regression table evaluating confidence in GPT-4 for question 4.

### cap_5_t_c — In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (5), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap_5_t_c_b8 | main | T able B8, col “Can GPT-4 answer [this question] correctly?” (5), row GenAI Treatment Assigned (Trt) | Linear regression comparing post experiment estimated confidence scores. |  | 77.93 |  |  |  |  | 465 | 0.287 | 0.287 | regression_coefficient | Percentage | 2.348 |  |  |  |  |  | p. 26 ✗ “0.287” |  |

*Why cap_5_t_c_b8 is the main estimate:* Main regression table evaluating confidence in GPT-4 for question 5.

### cap_6_t_c — In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (6), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap_6_t_c_b8 | main | T able B8, col “Can GPT-4 answer [this question] correctly?” (6), row GenAI Treatment Assigned (Trt) | Linear regression comparing post experiment estimated confidence scores. |  | 67.14 |  |  |  |  | 431 | 9.653 ∗∗∗ | 9.653 | regression_coefficient | Percentage | 2.48 |  |  | ∗∗∗ |  |  | p. 26 ✗ “9.653 ∗∗∗” |  |

*Why cap_6_t_c_b8 is the main estimate:* Main regression table evaluating confidence in GPT-4 for question 6.

### cap_7_t_c — In Predicting ChatGPT's capabilities, treatment versus control on Confidence that GPT-4 can answer question (7), for full sample, at post-experiment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap_7_t_c_b8 | main | T able B8, col “Can GPT-4 answer [this question] correctly?” (7), row GenAI Treatment Assigned (Trt) | Linear regression comparing post experiment estimated confidence scores. |  | 64.93 |  |  |  |  | 451 | 5.370∗∗ | 5.37 | regression_coefficient | Percentage | 2.576 |  |  | ∗∗ |  |  | p. 26 ✗ “5.370∗∗” |  |

*Why cap_7_t_c_b8 is the main estimate:* Main regression table evaluating confidence in GPT-4 for question 7.

### Effect estimates in the exhibits that belong to no estimand

- T able B11, Coding basics x Trt: Interaction of treatment assignment with basic coding experience, part of the same subgroup as 'competent coder'.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 3 |
| period_end_year | 2024 (p. 4 ✓) |
| period_end_month | 4 |
| sample_size | 531 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Sample size includes 487 consultants in the main analysis sample and 44 data scientists serving as a benchmark." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "coding task" |
| task_label | "programming" (p. 4 ✗) |
| soc_major_group | "15" (p. 4 ✓) |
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
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✓) |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null (p. 2 ✓) |
| ai_measure | null (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Data scientists benchmark" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "complete the tasks used in the experiment without using AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "statistical understanding task" |
| task_label | "data_analysis" (p. 16 ✓) |
| soc_major_group | "15" (p. 4 ✗) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✓) |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null (p. 2 ✓) |
| ai_measure | null (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Data scientists benchmark" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "complete the tasks used in the experiment without using AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "prediction task" |
| task_label | "forecasting" (p. 5 ✗) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "open_ended" (p. 17 ✗) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✓) |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null (p. 2 ✓) |
| ai_measure | null (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Data scientists benchmark" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "BCG data scientists" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "complete the tasks used in the experiment without using AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "completing the first or second data science task" |
| task_label | "other" [proposed: task completion] (p. 6 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✓) |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null (p. 2 ✓) |
| ai_measure | null (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "post-experiment knowledge survey" |
| task_label | "problem_solving_reasoning" (p. 4 ✗) |
| soc_major_group | "15" (p. 25 ✓) |
| task_structure | "closed" (p. 8 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✓) |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null (p. 2 ✓) |
| ai_measure | null (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "predicting ChatGPT's capabilities" |
| task_label | "forecasting" (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✗) |
| task_structure | "closed" (p. 8 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✓) |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null (p. 2 ✓) |
| ai_measure | null (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "consultants at the BCG" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 2 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

6 task(s), 15 arm(s), 110 result row(s) (52 reference-arm rows, 107 marked main). Quotes found: 390/410.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Submitted the coding task | full sample |  | reference | ✓ |  | 0.78 |  |  |  |  | T able B4, col Coding Submitted (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Submitted the coding task | full sample |  | main | ✓ |  |  |  | 0.069 ∗ | 0.04 | ∗ | T able B4, col Coding Submitted (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Submitted the coding task | full sample |  | supporting |  | 167 |  |  |  |  | 0.01 | T able 1, panel Effect of treatment on submitting each task, col Treatment (N), row ,→ completed coding task |
| T1 | C |  | Minutes to complete coding task | full sample |  | reference | ✓ |  | 78.48 |  |  |  |  | T able B6, col Mins on Coding (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Minutes to complete coding task | full sample |  | main | ✓ |  |  |  | -8.884∗∗∗ | 2.521 | ∗∗∗ | T able B6, col Mins on Coding (3), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Coding Task Score | full sample |  | reference | ✓ |  | -0.63 |  |  |  |  | T able B3, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | full sample |  | main | ✓ |  |  |  | 0.490 ∗∗∗ | 0.036 | ∗∗∗ | T able B3, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Coding Task Score | full sample |  | robustness |  |  |  |  | 0.491*** | 0.038 | *** | T able B15, col Treatment effect, row Coding Task Score |
| T1 | T2 |  | Coding Task Score | full sample |  | reference | ✓ |  | 0 |  |  |  |  | T able B9, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | T2 | Coding Task Score | full sample |  | main | ✓ |  |  |  | -0.140* | 0.0833 | * | T able B9, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | C | T2 | Coding Task Score | full sample |  | main | ✓ |  |  |  | -0.629*** | 0.0809 | *** | T able B9, col Coding Task Score (1), row Control Assigned |
| T1 | C |  | Coding Task Score | prior coding experience |  | reference | ✓ |  | -0.63 |  |  |  |  | T able B11, col Coding Task Score (1), row Competent coder x Trt |
| T1 | T1 | C | Coding Task Score | prior coding experience |  | main | ✓ |  |  |  | -0.038 | 0.085 |  | T able B11, col Coding Task Score (1), row Competent coder x Trt |
| T1 | T1 | C | Coding Task Score | prior coding experience |  | supporting |  |  |  |  | -0.131 | 0.08 |  | T able B11, col Coding Task Score (1), row Coding basics x Trt |
| T1 | C |  | Coding Task Score | knowledge of GPT's strengths |  | reference | ✓ |  | -0.63 |  |  |  |  | T able B12, col Coding Task Score (1), row Knowledge of GPT’s strengths x Trt |
| T1 | T1 | C | Coding Task Score | knowledge of GPT's strengths |  | main | ✓ |  |  |  | -0.062 | 0.088 |  | T able B12, col Coding Task Score (1), row Knowledge of GPT’s strengths x Trt |
| T1 | C |  | Coding Task Score | overconfidence |  | reference | ✓ |  | -0.63 |  |  |  |  | T able B13, col Coding Task Score (1), row Overconfident x Trt |
| T1 | T1 | C | Coding Task Score | overconfidence |  | main | ✓ |  |  |  | -0.046 | 0.072 |  | T able B13, col Coding Task Score (1), row Overconfident x Trt |
| T1 | C |  | Coding Task Score | quantitative degree |  | reference | ✓ |  | -0.63 |  |  |  |  | T able B14, col Coding Task Score (1), row Quant Degree x Trt |
| T1 | T1 | C | Coding Task Score | quantitative degree |  | main | ✓ |  |  |  | 0.090 | 0.081 |  | T able B14, col Coding Task Score (1), row Quant Degree x Trt |
| T1 | C |  | Correctly cleans the data | full sample |  | reference | ✓ |  | -0.26 |  |  |  |  | T able B19, col Data Cleaning (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Correctly cleans the data | full sample |  | main | ✓ |  |  |  | 0.204 ∗∗∗ | 0.032 | ∗∗∗ | T able B19, col Data Cleaning (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Correctly handles nulls and duplicates | full sample |  | reference | ✓ |  | -0.64 |  |  |  |  | T able B19, col Data Correct (2), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Correctly handles nulls and duplicates | full sample |  | main | ✓ |  |  |  | 0.440∗∗∗ | 0.059 | ∗∗∗ | T able B19, col Data Correct (2), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | Correctly merges and filters a dataset | full sample |  | reference | ✓ |  | -0.82 |  |  |  |  | T able B19, col Merge & Filter (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | Correctly merges and filters a dataset | full sample |  | main | ✓ |  |  |  | 0.738∗∗∗ | 0.061 | ∗∗∗ | T able B19, col Merge & Filter (3), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Submitted the statistics task | full sample |  | reference | ✓ |  | 0.85 |  |  |  |  | T able B4, col Stats Submitted (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Submitted the statistics task | full sample |  | main | ✓ |  |  |  | 0.062 ∗ | 0.033 | ∗ | T able B4, col Stats Submitted (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Minutes to complete stats task | full sample |  | reference | ✓ |  | 63.34 |  |  |  |  | T able B6, col Mins on Stats (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Minutes to complete stats task | full sample |  | main | ✓ |  |  |  | 2.312 | 2.407 |  | T able B6, col Mins on Stats (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Statistics Task Score | full sample |  | reference | ✓ |  | -0.32 |  |  |  |  | T able B3, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Statistics Task Score | full sample |  | main | ✓ |  |  |  | 0.201∗∗∗ | 0.026 | ∗∗∗ | T able B3, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T2 |  | Statistics Task Score | full sample |  | reference | ✓ |  | 0 |  |  |  |  | T able B9, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | T2 | Statistics Task Score | full sample |  | main | ✓ |  |  |  | -0.123*** | 0.0439 | *** | T able B9, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | C | T2 | Statistics Task Score | full sample |  | main | ✓ |  |  |  | -0.323*** | 0.0437 | *** | T able B9, col Stats Task Score (2), row Control Assigned |
| T2 | C |  | Statistics Task Score | prior coding experience |  | reference | ✓ |  | -0.32 |  |  |  |  | T able B11, col Stats Task Score (2), row Competent coder x Trt |
| T2 | T1 | C | Statistics Task Score | prior coding experience |  | main | ✓ |  |  |  | -0.154∗∗ | 0.062 | ∗∗ | T able B11, col Stats Task Score (2), row Competent coder x Trt |
| T2 | C |  | Statistics Task Score | knowledge of GPT's strengths |  | reference | ✓ |  | -0.32 |  |  |  |  | T able B12, col Stats Task Score (2), row Knowledge of GPT’s strengths x Trt |
| T2 | T1 | C | Statistics Task Score | knowledge of GPT's strengths |  | main | ✓ |  |  |  | 0.080 | 0.063 |  | T able B12, col Stats Task Score (2), row Knowledge of GPT’s strengths x Trt |
| T2 | C |  | Statistics Task Score | overconfidence |  | reference | ✓ |  | -0.32 |  |  |  |  | T able B13, col Stats Task Score (2), row Overconfident x Trt |
| T2 | T1 | C | Statistics Task Score | overconfidence |  | main | ✓ |  |  |  | -0.094∗ | 0.052 | ∗ | T able B13, col Stats Task Score (2), row Overconfident x Trt |
| T2 | C |  | Statistics Task Score | quantitative degree |  | reference | ✓ |  | -0.32 |  |  |  |  | T able B14, col Stats Task Score (2), row Quant Degree x Trt |
| T2 | T1 | C | Statistics Task Score | quantitative degree |  | main | ✓ |  |  |  | 0.089 | 0.057 |  | T able B14, col Stats Task Score (2), row Quant Degree x Trt |
| T2 | C |  | Score on identifying errors in statistical reasoning | full sample |  | reference | ✓ |  | -0.42 |  |  |  |  | T able B20, col Identifying Errors (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Score on identifying errors in statistical reasoning | full sample |  | main | ✓ |  |  |  | 0.389 ∗∗∗ | 0.08 | ∗∗∗ | T able B20, col Identifying Errors (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Score on visual ML questions | full sample |  | reference | ✓ |  | -0.38 |  |  |  |  | T able B20, col Visual ML Questions (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Score on visual ML questions | full sample |  | main | ✓ |  |  |  | 0.187∗∗∗ | 0.029 | ∗∗∗ | T able B20, col Visual ML Questions (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | Score on probability questions | full sample |  | reference | ✓ |  | -0.22 |  |  |  |  | T able B20, col Probability Questions (3), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | Score on probability questions | full sample |  | main | ✓ |  |  |  | 0.068∗∗ | 0.032 | ∗∗ | T able B20, col Probability Questions (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Submitted the prediction task | full sample |  | reference | ✓ |  | 0.87 |  |  |  |  | T able B4, col Prediction Submitted (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Submitted the prediction task | full sample |  | main | ✓ |  |  |  | 0.018 | 0.035 |  | T able B4, col Prediction Submitted (2), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Minutes to complete prediction task | full sample |  | reference | ✓ |  | 68.48 |  |  |  |  | T able B6, col Mins on Prediction (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Minutes to complete prediction task | full sample |  | main | ✓ |  |  |  | -14.450∗∗∗ | 2.946 | ∗∗∗ | T able B6, col Mins on Prediction (2), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Prediction Task Score | full sample |  | reference | ✓ |  | -0.43 |  |  |  |  | T able B3, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Prediction Task Score | full sample |  | main | ✓ |  |  |  | 0.172∗∗∗ | 0.042 | ∗∗∗ | T able B3, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T2 |  | Prediction Task Score | full sample |  | reference | ✓ |  | 0 |  |  |  |  | T able B9, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | T2 | Prediction Task Score | full sample |  | main | ✓ |  |  |  | 0.260*** | 0.0238 | *** | T able B9, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C | T2 | Prediction Task Score | full sample |  | main | ✓ |  |  |  | 0.432*** | 0.0345 | *** | T able B9, col Prediction Task Score (3), row Control Assigned |
| T3 | C |  | Prediction Task Score | prior coding experience |  | reference | ✓ |  | -0.43 |  |  |  |  | T able B11, col Prediction Task Score (3), row Competent coder x Trt |
| T3 | T1 | C | Prediction Task Score | prior coding experience |  | main | ✓ |  |  |  | 0.175 | 0.112 |  | T able B11, col Prediction Task Score (3), row Competent coder x Trt |
| T3 | C |  | Mean Absolute Error on prediction task | prior coding experience |  | reference | ✓ |  |  |  |  |  |  | T able B18, col Mean Absolute Error (4), row Competent coder x Trt |
| T3 | T1 | C | Mean Absolute Error on prediction task | prior coding experience |  | main | ✓ |  |  |  | 0.173 | 0.107 |  | T able B18, col Mean Absolute Error (4), row Competent coder x Trt |
| T3 | C |  | Prediction Task Score | knowledge of GPT's strengths |  | reference | ✓ |  | -0.43 |  |  |  |  | T able B12, col Prediction Task Score (3), row Knowledge of GPT’s strengths x Trt |
| T3 | T1 | C | Prediction Task Score | knowledge of GPT's strengths |  | main | ✓ |  |  |  | 0.195 ∗∗ | 0.098 | ∗∗ | T able B12, col Prediction Task Score (3), row Knowledge of GPT’s strengths x Trt |
| T3 | C |  | Prediction Task Score | overconfidence |  | reference | ✓ |  | -0.43 |  |  |  |  | T able B13, col Prediction Task Score (3), row Overconfident x Trt |
| T3 | T1 | C | Prediction Task Score | overconfidence |  | main | ✓ |  |  |  | -0.087 | 0.083 |  | T able B13, col Prediction Task Score (3), row Overconfident x Trt |
| T3 | C |  | Prediction Task Score | quantitative degree |  | reference | ✓ |  | -0.43 |  |  |  |  | T able B14, col Prediction Task Score (3), row Quant Degree x Trt |
| T3 | T1 | C | Prediction Task Score | quantitative degree |  | main | ✓ |  |  |  | -0.070 | 0.093 |  | T able B14, col Prediction Task Score (3), row Quant Degree x Trt |
| T3 | C |  | Mean Absolute Error on prediction task | full sample |  | reference | ✓ |  | -0.43 |  |  |  |  | T able B21, col Mean Absolute Error (1), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Mean Absolute Error on prediction task | full sample |  | main | ✓ |  |  |  | 0.182 ∗∗∗ | 0.041 | ∗∗∗ | T able B21, col Mean Absolute Error (1), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | Process Score on prediction task | full sample |  | reference | ✓ |  | -0.38 |  |  |  |  | T able B21, col Process Score (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | Process Score on prediction task | full sample |  | main | ✓ |  |  |  | 0.127∗∗∗ | 0.045 | ∗∗∗ | T able B21, col Process Score (2), row GenAI Treatment Assigned (Trt) |
| T4 | C |  | Submitted any answer on the assigned task | full sample | first task | reference | ✓ |  | 0.88 |  |  |  |  | T able B5, col Task 1 Submitted (1), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | Submitted any answer on the assigned task | full sample | first task | main | ✓ |  |  |  | 0.026 | 0.026 |  | T able B5, col Task 1 Submitted (1), row GenAI Treatment Assigned (Trt) |
| T4 | C |  | Submitted any answer on the assigned task | full sample | second task | reference | ✓ |  | 0.83 |  |  |  |  | T able B5, col Task 2 Submitted (2), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | Submitted any answer on the assigned task | full sample | second task | main | ✓ |  |  |  | 0.043 | 0.03 |  | T able B5, col Task 2 Submitted (2), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Correctly answer data science or coding question (1) | full sample |  | reference | ✓ |  | 0.35 |  |  |  |  | T able B7, col Data science or coding question (1), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Correctly answer data science or coding question (1) | full sample |  | main | ✓ |  |  |  | 0.001 | 0.039 |  | T able B7, col Data science or coding question (1), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Correctly answer data science or coding question (2) | full sample |  | reference | ✓ |  | 0.91 |  |  |  |  | T able B7, col Data science or coding question (2), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Correctly answer data science or coding question (2) | full sample |  | main | ✓ |  |  |  | 0.025 | 0.027 |  | T able B7, col Data science or coding question (2), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Correctly answer data science or coding question (3) | full sample |  | reference | ✓ |  | 0.73 |  |  |  |  | T able B7, col Data science or coding question (3), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Correctly answer data science or coding question (3) | full sample |  | main | ✓ |  |  |  | 0.049 ∗ | 0.027 | ∗ | T able B7, col Data science or coding question (3), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Correctly answer data science or coding question (4) | full sample |  | reference | ✓ |  | 0.8 |  |  |  |  | T able B7, col Data science or coding question (4), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Correctly answer data science or coding question (4) | full sample |  | main | ✓ |  |  |  | -0.004 | 0.052 |  | T able B7, col Data science or coding question (4), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Correctly answer data science or coding question (5) | full sample |  | reference | ✓ |  | 0.78 |  |  |  |  | T able B7, col Data science or coding question (5), row GenAI Treatment Assigned (Trt) |
| T5 | T1 | C | Correctly answer data science or coding question (5) | full sample |  | main | ✓ |  |  |  | -0.075∗ | 0.04 | ∗ | T able B7, col Data science or coding question (5), row GenAI Treatment Assigned (Trt) |
| T5 | C |  | Correctly answer data science or coding question (1) | assigned relevant task |  | reference | ✓ |  |  |  |  |  |  | T able B10, col Data science or coding question (1), row Assigned Coding Task x Trt |
| T5 | T1 | C | Correctly answer data science or coding question (1) | assigned relevant task |  | main | ✓ |  |  |  | 0.040 | 0.088 |  | T able B10, col Data science or coding question (1), row Assigned Coding Task x Trt |
| T5 | C |  | Correctly answer data science or coding question (2) | assigned relevant task |  | reference | ✓ |  |  |  |  |  |  | T able B10, col Data science or coding question (2), row Assigned Stats Task x Trt |
| T5 | T1 | C | Correctly answer data science or coding question (2) | assigned relevant task |  | main | ✓ |  |  |  | -0.012 | 0.057 |  | T able B10, col Data science or coding question (2), row Assigned Stats Task x Trt |
| T5 | C |  | Correctly answer data science or coding question (3) | assigned relevant task |  | reference | ✓ |  |  |  |  |  |  | T able B10, col Data science or coding question (3), row Assigned Prediction Task x Trt |
| T5 | T1 | C | Correctly answer data science or coding question (3) | assigned relevant task |  | main | ✓ |  |  |  | 0.090 ∗ | 0.055 | ∗ | T able B10, col Data science or coding question (3), row Assigned Prediction Task x Trt |
| T5 | C |  | Correctly answer data science or coding question (4) | assigned relevant task |  | reference | ✓ |  |  |  |  |  |  | T able B10, col Data science or coding question (4), row Assigned Prediction Task x Trt |
| T5 | T1 | C | Correctly answer data science or coding question (4) | assigned relevant task |  | main | ✓ |  |  |  | -0.152 | 0.101 |  | T able B10, col Data science or coding question (4), row Assigned Prediction Task x Trt |
| T5 | C |  | Correctly answer data science or coding question (5) | assigned relevant task |  | reference | ✓ |  |  |  |  |  |  | T able B10, col Data science or coding question (5), row Assigned Prediction Task x Trt |
| T5 | T1 | C | Correctly answer data science or coding question (5) | assigned relevant task |  | main | ✓ |  |  |  | -0.207∗∗ | 0.086 | ∗∗ | T able B10, col Data science or coding question (5), row Assigned Prediction Task x Trt |
| T6 | C |  | Confidence that GPT-4 can answer question (1) | full sample | post-experiment | reference | ✓ |  | 75.82 |  |  |  |  | T able B8, col “Can GPT-4 answer [this question] correctly?” (1), row GenAI Treatment Assigned (Trt) |
| T6 | T1 | C | Confidence that GPT-4 can answer question (1) | full sample | post-experiment | main | ✓ |  |  |  | 1.424 | 2.001 |  | T able B8, col “Can GPT-4 answer [this question] correctly?” (1), row GenAI Treatment Assigned (Trt) |
| T6 | C |  | Confidence that GPT-4 can answer question (2) | full sample | post-experiment | reference | ✓ |  | 73.66 |  |  |  |  | T able B8, col “Can GPT-4 answer [this question] correctly?” (2), row GenAI Treatment Assigned (Trt) |
| T6 | T1 | C | Confidence that GPT-4 can answer question (2) | full sample | post-experiment | main | ✓ |  |  |  | 6.070 ∗∗ | 2.352 | ∗∗ | T able B8, col “Can GPT-4 answer [this question] correctly?” (2), row GenAI Treatment Assigned (Trt) |
| T6 | C |  | Confidence that GPT-4 can answer question (3) | full sample | post-experiment | reference | ✓ |  | 74.75 |  |  |  |  | T able B8, col “Can GPT-4 answer [this question] correctly?” (3), row GenAI Treatment Assigned (Trt) |
| T6 | T1 | C | Confidence that GPT-4 can answer question (3) | full sample | post-experiment | main | ✓ |  |  |  | 5.574∗∗ | 2.427 | ∗∗ | T able B8, col “Can GPT-4 answer [this question] correctly?” (3), row GenAI Treatment Assigned (Trt) |
| T6 | C |  | Confidence that GPT-4 can answer question (4) | full sample | post-experiment | reference | ✓ |  | 69.08 |  |  |  |  | T able B8, col “Can GPT-4 answer [this question] correctly?” (4), row GenAI Treatment Assigned (Trt) |
| T6 | T1 | C | Confidence that GPT-4 can answer question (4) | full sample | post-experiment | main | ✓ |  |  |  | 6.293∗∗∗ | 2.286 | ∗∗∗ | T able B8, col “Can GPT-4 answer [this question] correctly?” (4), row GenAI Treatment Assigned (Trt) |
| T6 | C |  | Confidence that GPT-4 can answer question (5) | full sample | post-experiment | reference | ✓ |  | 77.93 |  |  |  |  | T able B8, col “Can GPT-4 answer [this question] correctly?” (5), row GenAI Treatment Assigned (Trt) |
| T6 | T1 | C | Confidence that GPT-4 can answer question (5) | full sample | post-experiment | main | ✓ |  |  |  | 0.287 | 2.348 |  | T able B8, col “Can GPT-4 answer [this question] correctly?” (5), row GenAI Treatment Assigned (Trt) |
| T6 | C |  | Confidence that GPT-4 can answer question (6) | full sample | post-experiment | reference | ✓ |  | 67.14 |  |  |  |  | T able B8, col “Can GPT-4 answer [this question] correctly?” (6), row GenAI Treatment Assigned (Trt) |
| T6 | T1 | C | Confidence that GPT-4 can answer question (6) | full sample | post-experiment | main | ✓ |  |  |  | 9.653 ∗∗∗ | 2.48 | ∗∗∗ | T able B8, col “Can GPT-4 answer [this question] correctly?” (6), row GenAI Treatment Assigned (Trt) |
| T6 | C |  | Confidence that GPT-4 can answer question (7) | full sample | post-experiment | reference | ✓ |  | 64.93 |  |  |  |  | T able B8, col “Can GPT-4 answer [this question] correctly?” (7), row GenAI Treatment Assigned (Trt) |
| T6 | T1 | C | Confidence that GPT-4 can answer question (7) | full sample | post-experiment | main | ✓ |  |  |  | 5.370∗∗ | 2.576 | ∗∗ | T able B8, col “Can GPT-4 answer [this question] correctly?” (7), row GenAI Treatment Assigned (Trt) |

### Checks: 75 failing, 236 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 4): "write Python code to clean and answer questions about two datasets."
- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 4): "Fact-check statistical recommendations and interpret machine learning model outputs."
- **fail** `tasks[2].task_label` quote_not_found: quote not found in the PDF text (p. 5): "predictive model... quantify match predictability"
- **fail** `tasks[2].task_structure` quote_not_found: quote not found in the PDF text (p. 17): "more “open ended”, requiring participants to choose their method to build the model"
- **fail** `tasks[3].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 5): "submitting answers"
- **fail** `tasks[4].task_label` quote_not_found: quote not found in the PDF text (p. 4): "Answer technical data science and coding questions without GenAI assistance."
- **fail** `tasks[5].soc_major_group` quote_not_found: quote not found in the PDF text (p. 4): "report confidence on the likelihood"
- **fail** `tasks[5].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 4): "report confidence on the likelihood"
- **fail** `tasks[0].results[1].effect` quote_not_found: quote not found in the PDF text (p. 23): "0.069 ∗ | Treated workers are more likely to submit answers for the three tasks"
- **fail** `tasks[0].results[4].effect` quote_not_found: quote not found in the PDF text (p. 24): "-8.884∗∗∗ | take less time to submit answers for the prediction and coding problems than do those workers in the control"
- **fail** `tasks[0].results[8].stats` quote_not_found: quote not found in the PDF text (p. 27): "-0.140* | while treatment group workers were only 14 percentage points away."
- **fail** `tasks[0].results[10].effect` quote_not_found: quote not found in the PDF text (p. 27): "-0.629*** | On average, control group workers were 63 percentage points away from the performance of data scientists"
- **fail** `tasks[1].results[1].effect` quote_not_found: quote not found in the PDF text (p. 23): "0.062 ∗ | Treated workers are more likely to submit answers for the three tasks"
- **fail** `tasks[1].results[5].effect` quote_not_found: quote not found in the PDF text (p. 23): "0.201∗∗∗ | treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, st"
- **fail** `tasks[1].results[6].stats` quote_not_found: quote not found in the PDF text (p. 27): "-0.123*** | On the statistical understanding problem, the treatment group performed only 12 percentage points lower than"
- **fail** `tasks[1].results[7].effect` quote_not_found: quote not found in the PDF text (p. 27): "-0.123*** | On the statistical understanding problem, the treatment group performed only 12 percentage points lower than"
- **fail** `tasks[2].results[1].effect` quote_not_found: quote not found in the PDF text (p. 23): "0.018 | Treated workers are more likely to submit answers for the three tasks"
- **fail** `tasks[2].results[3].effect` quote_not_found: quote not found in the PDF text (p. 24): "-14.450∗∗∗ | take less time to submit answers for the prediction and coding problems than do those workers in the contro"
- **fail** `tasks[2].results[5].effect` quote_not_found: quote not found in the PDF text (p. 23): "0.172∗∗∗ | treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, st"
- **fail** `tasks[2].results[10].effect` quote_not_found: quote not found in the PDF text (p. 29): "0.175 | On the prediction task, competent coders in the treatment group performed 27 percentage points better than did t"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 531 does not appear in its quote
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.78 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 78.48 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[6].effect:se` number_not_in_quote: se = 0.036 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = -0.26 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = -0.64 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = -0.82 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.85 does not appear in its quote
- **fail** `tasks[1].results[2].stats:mean` number_not_in_quote: mean = 63.34 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[9].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[11].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[13].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[15].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[17].stats:mean` number_not_in_quote: mean = -0.42 does not appear in its quote
- **fail** `tasks[1].results[19].stats:mean` number_not_in_quote: mean = -0.38 does not appear in its quote
- **fail** `tasks[1].results[21].stats:mean` number_not_in_quote: mean = -0.22 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 0.87 does not appear in its quote
- **fail** `tasks[2].results[2].stats:mean` number_not_in_quote: mean = 68.48 does not appear in its quote
- **fail** `tasks[2].results[4].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[9].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[13].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[15].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[17].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[19].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[21].stats:mean` number_not_in_quote: mean = -0.38 does not appear in its quote
- **fail** `tasks[3].results[0].stats:mean` number_not_in_quote: mean = 0.88 does not appear in its quote
- **fail** `tasks[3].results[2].stats:mean` number_not_in_quote: mean = 0.83 does not appear in its quote
- **fail** `tasks[4].results[0].stats:mean` number_not_in_quote: mean = 0.35 does not appear in its quote
- **fail** `tasks[4].results[2].stats:mean` number_not_in_quote: mean = 0.91 does not appear in its quote
- **fail** `tasks[4].results[4].stats:mean` number_not_in_quote: mean = 0.73 does not appear in its quote
- **fail** `tasks[4].results[6].stats:mean` number_not_in_quote: mean = 0.8 does not appear in its quote
- **fail** `tasks[4].results[8].stats:mean` number_not_in_quote: mean = 0.78 does not appear in its quote
- **fail** `tasks[5].results[0].stats:mean` number_not_in_quote: mean = 75.82 does not appear in its quote
- **fail** `tasks[5].results[2].stats:mean` number_not_in_quote: mean = 73.66 does not appear in its quote
- **fail** `tasks[5].results[4].stats:mean` number_not_in_quote: mean = 74.75 does not appear in its quote
- **fail** `tasks[5].results[6].stats:mean` number_not_in_quote: mean = 69.08 does not appear in its quote
- **fail** `tasks[5].results[8].stats:mean` number_not_in_quote: mean = 77.93 does not appear in its quote
- **fail** `tasks[5].results[10].stats:mean` number_not_in_quote: mean = 67.14 does not appear in its quote
- **fail** `tasks[5].results[12].stats:mean` number_not_in_quote: mean = 64.93 does not appear in its quote
- **fail** `tasks[0].arms` several_baselines: more than one baseline arm
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 531
- **fail** `tasks[1].arms` several_baselines: more than one baseline arm
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 531
- **fail** `tasks[2].arms` several_baselines: more than one baseline arm
- **fail** `tasks[2].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 531
- **fail** `tasks[3].arms` n_arm_exceeds_sample: sum of n_arm 986 exceeds sample_size 531
- **fail** `tasks[4].arms` n_arm_exceeds_sample: sum of n_arm 986 exceeds sample_size 531
- **fail** `tasks[5].arms` n_arm_exceeds_sample: sum of n_arm 986 exceeds sample_size 531
- **fail** `estimates[cod_sco_t_c_lee]` source_cell_mismatch: effect 0.491 is not printed in the cited cell “Coding Task Score” (T able B15, row “Coding Task Score”, column “Treatment effect”)
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 369 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 303 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 2.521 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.471 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.556 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 331 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.0833 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 331 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.0809 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.072 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.059 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.061 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 369 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 327 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 2.407 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 357 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.0439 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 357 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = 0.0437 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:se` number_on_page_not_in_quote: se = 0.057 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 333 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:se` number_on_page_not_in_quote: se = 0.029 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 364 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:se` number_on_page_not_in_quote: se = 0.035 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 318 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:se` number_on_page_not_in_quote: se = 2.946 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 298 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:se` number_on_page_not_in_quote: se = 0.042 is on the cited page but not in the quote
- …
