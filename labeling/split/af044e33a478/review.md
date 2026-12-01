# Split extraction, a trial — AI Can Help Workers Gain New Technical Capabilities Without Gaining Knowledge (af044e33a478)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 212,966 input and 143,421 output tokens, about $2.15. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Coding task | Participants were required to write Python code to clean, merge, filter, and extract metrics from two customer datasets. | consultants at the BCG, a global management consulting firm | p. 4 ✓ “The first task was a coding task testing workers’ ability to write code in Python. Workers were required to write and submit Python code to clean and answer questions about two datasets.” |
| T2 | Statistical understanding task | Participants reviewed potential GenAI outputs for predicting mortgage applications, interpreted residual plots, and calculated probabilities. | consultants at the BCG, a global management consulting firm | p. 5 ✓ “The second task measured statistical understanding, the ability to fact-check GenAI’s statistical analysis recommendations, and the ability to interpret the output of machine learning models.” |
| T3 | Prediction task | Participants analyzed historical football data to evaluate the predictability of matches and built a model to guide investment decisions. | consultants at the BCG, a global management consulting firm | p. 5 ✓ “The third task was a prediction task, which required workers to create a predictive model using historical data on international football games to develop an investment strategy.” |
| T4 | Pooled tasks | Pooled over the coding, statistical understanding, and prediction tasks. Note: post-experiment, participants also answered a set of data science knowledge questions and predictions about GPT-4's capabilities without AI assistance. | consultants at the BCG, a global management consulting firm | p. 5 ✓ “Each task was intended to take 90 minutes to complete, and thus, to avoid fatigue, we assigned each participant two of the three tasks randomly” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4 | yes | placebo_tool | Control group | training on leveraging Google and commonly used websites such as Stack Overflow and Khan Academy | consultants at the BCG, a global management consulting firm | 493 | p. 6 ✓ “Total workers allocated 983 493 493” | p. 2 ✓ “a control group, which receives training on using Stack Overflow and other resources commonly used by data scientists.” |
| T1 | T1, T2, T3, T4 |  |  | Treatment group | access to and training in ChatGPT’s latest model, GPT-4, encouraged to be used while solving tasks | consultants at the BCG, a global management consulting firm | 493 | p. 6 ✓ “Total workers allocated 983 493 493” | p. 4 ✓ “The treatment group received training on ChatGPT prompting for technical problems” |
| C2 | T1, T2, T3 | yes | expert_benchmark | Data scientists | completion of the experimental tasks independently without generative AI tools | BCG data scientists | 44 | p. 4 ✓ “The output from the 44 data scientists who participated served as the benchmark” | p. 4 ✓ “BCG data scientists were invited to participate in a similar exercise, where they would simply complete the tasks used in the experiment without using AI.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| coding_submitted | whether or not they submit any answer on the coding task | probability | up | performance | completion_share | productivity_time | worker | binary measure of task submission | p. 6 ✓ “completed coding task” |
| stats_submitted | whether or not they submit any answer on the statistics task | probability | up | performance | completion_share | productivity_time | worker | binary measure of task submission | p. 6 ✓ “completed statistics task” |
| pred_submitted | whether or not they submit any answer on the prediction task | probability | up | performance | completion_share | productivity_time | worker | binary measure of task submission | p. 6 ✓ “completed predictions task” |
| task_submitted | likelihood of submitting an answer across tasks | probability | up | performance | completion_share | productivity_time | worker | binary measure of task submission | p. 24 ✓ “whether or not they get submit any answer on each task” |
| coding_mins | minutes spent on the coding task | minutes | down | performance | duration | productivity_time | worker | time recorded to complete the task | p. 24 ✓ “number of minutes to complete each task” |
| stats_mins | minutes spent on the statistics task | minutes | down | performance | duration | productivity_time | worker | time recorded to complete the task | p. 24 ✓ “Mins on Stats” |
| pred_mins | minutes spent on the prediction task | minutes | down | performance | duration | productivity_time | worker | time recorded to complete the task | p. 24 ✓ “Mins on Prediction” |
| coding_score | performance score on the coding task | score | up | performance | rating | productivity_quality | output | weighted correctness score across rubric steps | p. 5 ✓ “percentage of the correct steps taken by the worker” |
| stats_score | performance score on the statistics task | score | up | performance | rating | productivity_quality | output | weighted sum of scores assigned by data scientists' rubric | p. 8 ✓ “sum of the workers’ scores on each statistics question, divided by the total number of possible points” |
| pred_score | performance score on the prediction task | score | up | performance | rating | productivity_quality | output | derived from the mean absolute distance between the worker's predictability vectors and the data scientists' benchmarks | p. 8 ✓ “score they received on the prediction problem, which is 1 minus their mean absolute error” |
| coding_cleaning | data cleaning grade | probability | up | performance | pass_rate | productivity_quality | output | binary score for correctness of the data cleaning steps | p. 37 ✓ “whether or not the worker correctly cleaned the data” |
| coding_correct | data correction grade | probability | up | performance | pass_rate | productivity_quality | output | binary score for correctly handling missing or incorrect data | p. 37 ✓ “whether or not they correctly handle nulls and duplicates” |
| coding_merge | merging and filtering grade | probability | up | performance | pass_rate | productivity_quality | output | binary score for correctness of join and filter steps | p. 37 ✓ “whether or not they correctly merge and then filter a dataset” |
| stats_identifying | identifying errors grade | score | up | performance | rating | productivity_quality | output | score bounded by rubric | p. 39 ✓ “score on a problem where they must identify errors in statistical reasoning” |
| stats_visual | visual ML questions grade | score | up | performance | rating | productivity_quality | output | score bounded by rubric | p. 39 ✓ “score on questions where they look at data plotted and decide what types of classifier to use on it” |
| stats_prob | probability questions grade | score | up | performance | rating | productivity_quality | output | score bounded by rubric | p. 39 ✓ “score on probability questions” |
| pred_process | prediction process score | percentage | up | performance | rating | productivity_quality | output | point based rubric on methodology and choices | p. 39 ✓ “percentage of “correct” steps they took” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_t1_c1 | T1 | T1 vs C | coding_score | full sample |  | ai_vs_no_ai |  | Table B3, Table B9, Table B15, Table B16, Figure 1 | In coding, T1 versus C1 on coding_score, for full sample | p. 3 ✓ “Treated workers performed better on all three tasks than the control group” |
| coding_score_t1_c2 | T1 | T1 vs C2 | coding_score | full sample |  | vs_benchmark |  | Table B9, Figure 1 | In coding, T1 versus C2 on coding_score, for full sample | p. 27 ✓ “Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| coding_score_c1_c2 | T1 | C vs C2 | coding_score | full sample |  | vs_benchmark |  | Table B9, Figure 1 | In coding, C1 versus C2 on coding_score, for full sample | p. 27 ✓ “Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| coding_score_never_coded_t1_c1 | T1 | T1 vs C | coding_score | Never coded |  | ai_vs_no_ai |  | Table B11, Table B16, Figure 2 | In coding, T1 versus C1 on coding_score, for Never coded | p. 29 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| coding_score_basic_t1_c1 | T1 | T1 vs C | coding_score | Basic coding |  | ai_vs_no_ai |  | Figure 2 | In coding, T1 versus C1 on coding_score, for Basic coding | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| coding_score_competent_t1_c1 | T1 | T1 vs C | coding_score | Competent coder |  | ai_vs_no_ai |  | Figure 2 | In coding, T1 versus C1 on coding_score, for Competent coder | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| coding_score_basic_vs_never_t1_c1 | T1 | T1 vs C | coding_score | Basic coding vs Never coded |  | interaction |  | Table B11, Table B16 | In coding, T1 versus C1 on coding_score, for Basic coding vs Never coded | p. 29 ✓ “Coding basics x Trt” |
| coding_score_competent_vs_never_t1_c1 | T1 | T1 vs C | coding_score | Competent coder vs Never coded |  | interaction |  | Table B11, Table B16 | In coding, T1 versus C1 on coding_score, for Competent coder vs Never coded | p. 29 ✓ “Competent coder x Trt” |
| coding_score_never_t1_c2 | T1 | T1 vs C2 | coding_score | Never coded |  | vs_benchmark |  | Figure 2 | In coding, T1 versus C2 on coding_score, for Never coded | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| coding_score_never_c1_c2 | T1 | C vs C2 | coding_score | Never coded |  | vs_benchmark |  | Figure 2 | In coding, C1 versus C2 on coding_score, for Never coded | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| coding_score_basic_t1_c2 | T1 | T1 vs C2 | coding_score | Basic coding |  | vs_benchmark |  | Figure 2 | In coding, T1 versus C2 on coding_score, for Basic coding | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| coding_score_basic_c1_c2 | T1 | C vs C2 | coding_score | Basic coding |  | vs_benchmark |  | Figure 2 | In coding, C1 versus C2 on coding_score, for Basic coding | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| coding_score_competent_t1_c2 | T1 | T1 vs C2 | coding_score | Competent coder |  | vs_benchmark |  | Figure 2 | In coding, T1 versus C2 on coding_score, for Competent coder | p. 7 ✓ “the treated workers scored a mere 5 percentage points less than the data scientists.” |
| coding_score_competent_c1_c2 | T1 | C vs C2 | coding_score | Competent coder |  | vs_benchmark |  | Figure 2 | In coding, C1 versus C2 on coding_score, for Competent coder | p. 7 ✓ “the control group’s average score on the coding task was 56 percentage points away from the data scientists’ benchmark” |
| coding_score_lack_know_t1_c1 | T1 | T1 vs C | coding_score | Lack of knowledge of GPT's strengths |  | ai_vs_no_ai |  | Table B12 | In coding, T1 versus C1 on coding_score, for Lack of knowledge of GPT's strengths | p. 30 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| coding_score_know_vs_lack_t1_c1 | T1 | T1 vs C | coding_score | Knowledge of GPT's strengths vs lack thereof |  | interaction |  | Table B12 | In coding, T1 versus C1 on coding_score, for Knowledge of GPT's strengths vs lack thereof | p. 30 ✓ “Knowledge of GPT’s strengths x Trt” |
| coding_score_not_overconf_t1_c1 | T1 | T1 vs C | coding_score | Not overconfident |  | ai_vs_no_ai |  | Table B13 | In coding, T1 versus C1 on coding_score, for Not overconfident | p. 31 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| coding_score_overconf_vs_not_t1_c1 | T1 | T1 vs C | coding_score | Overconfident vs not overconfident |  | interaction |  | Table B13 | In coding, T1 versus C1 on coding_score, for Overconfident vs not overconfident | p. 31 ✓ “Overconfident x Trt” |
| coding_score_no_quant_t1_c1 | T1 | T1 vs C | coding_score | No Quant Degree |  | ai_vs_no_ai |  | Table B14 | In coding, T1 versus C1 on coding_score, for No Quant Degree | p. 32 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| coding_score_quant_vs_no_t1_c1 | T1 | T1 vs C | coding_score | Quant Degree vs no Quant Degree |  | interaction |  | Table B14 | In coding, T1 versus C1 on coding_score, for Quant Degree vs no Quant Degree | p. 32 ✓ “Quant Degree x Trt” |
| stats_score_t1_c1 | T2 | T1 vs C | stats_score | full sample |  | ai_vs_no_ai |  | Table B3, Table B9, Table B15, Table B17, Figure 1 | In statistics, T1 versus C1 on stats_score, for full sample | p. 3 ✓ “Treated workers performed better on all three tasks than the control group” |
| stats_score_t1_c2 | T2 | T1 vs C2 | stats_score | full sample |  | vs_benchmark |  | Table B9, Figure 1 | In statistics, T1 versus C2 on stats_score, for full sample | p. 27 ✓ “Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| stats_score_c1_c2 | T2 | C vs C2 | stats_score | full sample |  | vs_benchmark |  | Table B9, Figure 1 | In statistics, C1 versus C2 on stats_score, for full sample | p. 27 ✓ “Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| stats_score_never_coded_t1_c1 | T2 | T1 vs C | stats_score | Never coded |  | ai_vs_no_ai |  | Table B11, Table B17, Figure 2 | In statistics, T1 versus C1 on stats_score, for Never coded | p. 29 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| stats_score_basic_t1_c1 | T2 | T1 vs C | stats_score | Basic coding |  | ai_vs_no_ai |  | Figure 2 | In statistics, T1 versus C1 on stats_score, for Basic coding | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| stats_score_competent_t1_c1 | T2 | T1 vs C | stats_score | Competent coder |  | ai_vs_no_ai |  | Figure 2 | In statistics, T1 versus C1 on stats_score, for Competent coder | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| stats_score_basic_vs_never_t1_c1 | T2 | T1 vs C | stats_score | Basic coding vs Never coded |  | interaction |  | Table B11, Table B17 | In statistics, T1 versus C1 on stats_score, for Basic coding vs Never coded | p. 29 ✓ “Coding basics x Trt” |
| stats_score_competent_vs_never_t1_c1 | T2 | T1 vs C | stats_score | Competent coder vs Never coded |  | interaction |  | Table B11, Table B17 | In statistics, T1 versus C1 on stats_score, for Competent coder vs Never coded | p. 29 ✓ “Competent coder x Trt” |
| stats_score_never_t1_c2 | T2 | T1 vs C2 | stats_score | Never coded |  | vs_benchmark |  | Figure 2 | In statistics, T1 versus C2 on stats_score, for Never coded | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| stats_score_never_c1_c2 | T2 | C vs C2 | stats_score | Never coded |  | vs_benchmark |  | Figure 2 | In statistics, C1 versus C2 on stats_score, for Never coded | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| stats_score_basic_t1_c2 | T2 | T1 vs C2 | stats_score | Basic coding |  | vs_benchmark |  | Figure 2 | In statistics, T1 versus C2 on stats_score, for Basic coding | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| stats_score_basic_c1_c2 | T2 | C vs C2 | stats_score | Basic coding |  | vs_benchmark |  | Figure 2 | In statistics, C1 versus C2 on stats_score, for Basic coding | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| stats_score_competent_t1_c2 | T2 | T1 vs C2 | stats_score | Competent coder |  | vs_benchmark |  | Figure 2 | In statistics, T1 versus C2 on stats_score, for Competent coder | p. 7 ✓ “while the treated workers scored 5 percentage points away.” |
| stats_score_competent_c1_c2 | T2 | C vs C2 | stats_score | Competent coder |  | vs_benchmark |  | Figure 2 | In statistics, C1 versus C2 on stats_score, for Competent coder | p. 7 ✓ “the control group’s competent coders performed 21 percentage points away from the benchmark” |
| stats_score_lack_know_t1_c1 | T2 | T1 vs C | stats_score | Lack of knowledge of GPT's strengths |  | ai_vs_no_ai |  | Table B12 | In statistics, T1 versus C1 on stats_score, for Lack of knowledge of GPT's strengths | p. 30 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| stats_score_know_vs_lack_t1_c1 | T2 | T1 vs C | stats_score | Knowledge of GPT's strengths vs lack thereof |  | interaction |  | Table B12 | In statistics, T1 versus C1 on stats_score, for Knowledge of GPT's strengths vs lack thereof | p. 30 ✓ “Knowledge of GPT’s strengths x Trt” |
| stats_score_not_overconf_t1_c1 | T2 | T1 vs C | stats_score | Not overconfident |  | ai_vs_no_ai |  | Table B13 | In statistics, T1 versus C1 on stats_score, for Not overconfident | p. 31 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| stats_score_overconf_vs_not_t1_c1 | T2 | T1 vs C | stats_score | Overconfident vs not overconfident |  | interaction |  | Table B13 | In statistics, T1 versus C1 on stats_score, for Overconfident vs not overconfident | p. 31 ✓ “Overconfident x Trt” |
| stats_score_no_quant_t1_c1 | T2 | T1 vs C | stats_score | No Quant Degree |  | ai_vs_no_ai |  | Table B14 | In statistics, T1 versus C1 on stats_score, for No Quant Degree | p. 32 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| stats_score_quant_vs_no_t1_c1 | T2 | T1 vs C | stats_score | Quant Degree vs no Quant Degree |  | interaction |  | Table B14 | In statistics, T1 versus C1 on stats_score, for Quant Degree vs no Quant Degree | p. 32 ✓ “Quant Degree x Trt” |
| pred_score_t1_c1 | T3 | T1 vs C | pred_score | full sample |  | ai_vs_no_ai |  | Table B3, Table B9, Table B15, Table B18, Table B21, Figure 1 | In prediction, T1 versus C1 on pred_score, for full sample | p. 3 ✓ “Treated workers performed better on all three tasks than the control group” |
| pred_score_t1_c2 | T3 | T1 vs C2 | pred_score | full sample |  | vs_benchmark |  | Table B9, Figure 1 | In prediction, T1 versus C2 on pred_score, for full sample | p. 27 ✓ “Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| pred_score_c1_c2 | T3 | C vs C2 | pred_score | full sample |  | vs_benchmark |  | Table B9, Figure 1 | In prediction, C1 versus C2 on pred_score, for full sample | p. 27 ✓ “Performance of workers in treatment and control groups on the 3 tasks compared to data scientists’” |
| pred_score_never_coded_t1_c1 | T3 | T1 vs C | pred_score | Never coded |  | ai_vs_no_ai |  | Table B11, Table B18, Figure 2 | In prediction, T1 versus C1 on pred_score, for Never coded | p. 29 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| pred_score_basic_t1_c1 | T3 | T1 vs C | pred_score | Basic coding |  | ai_vs_no_ai |  | Figure 2 | In prediction, T1 versus C1 on pred_score, for Basic coding | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| pred_score_competent_t1_c1 | T3 | T1 vs C | pred_score | Competent coder |  | ai_vs_no_ai |  | Figure 2 | In prediction, T1 versus C1 on pred_score, for Competent coder | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| pred_score_basic_vs_never_t1_c1 | T3 | T1 vs C | pred_score | Basic coding vs Never coded |  | interaction |  | Table B11, Table B18 | In prediction, T1 versus C1 on pred_score, for Basic coding vs Never coded | p. 29 ✓ “Coding basics x Trt” |
| pred_score_competent_vs_never_t1_c1 | T3 | T1 vs C | pred_score | Competent coder vs Never coded |  | interaction |  | Table B11, Table B18 | In prediction, T1 versus C1 on pred_score, for Competent coder vs Never coded | p. 29 ✓ “Competent coder x Trt” |
| pred_score_never_t1_c2 | T3 | T1 vs C2 | pred_score | Never coded |  | vs_benchmark |  | Figure 2 | In prediction, T1 versus C2 on pred_score, for Never coded | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| pred_score_never_c1_c2 | T3 | C vs C2 | pred_score | Never coded |  | vs_benchmark |  | Figure 2 | In prediction, C1 versus C2 on pred_score, for Never coded | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| pred_score_basic_t1_c2 | T3 | T1 vs C2 | pred_score | Basic coding |  | vs_benchmark |  | Figure 2 | In prediction, T1 versus C2 on pred_score, for Basic coding | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| pred_score_basic_c1_c2 | T3 | C vs C2 | pred_score | Basic coding |  | vs_benchmark |  | Figure 2 | In prediction, C1 versus C2 on pred_score, for Basic coding | p. 9 ✓ “Effect of AI treatment on workers’ ability to solve data science problems according to their prior coding experience” |
| pred_score_competent_t1_c2 | T3 | T1 vs C2 | pred_score | Competent coder |  | vs_benchmark |  | Figure 2 | In prediction, T1 versus C2 on pred_score, for Competent coder | p. 7 ✓ “competent coders in the treatment group performed 27 percentage points better... but remained 20 percentage points away” |
| pred_score_lack_know_t1_c1 | T3 | T1 vs C | pred_score | Lack of knowledge of GPT's strengths |  | ai_vs_no_ai |  | Table B12 | In prediction, T1 versus C1 on pred_score, for Lack of knowledge of GPT's strengths | p. 30 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| pred_score_know_vs_lack_t1_c1 | T3 | T1 vs C | pred_score | Knowledge of GPT's strengths vs lack thereof |  | interaction |  | Table B12 | In prediction, T1 versus C1 on pred_score, for Knowledge of GPT's strengths vs lack thereof | p. 30 ✓ “Knowledge of GPT’s strengths x Trt” |
| pred_score_not_overconf_t1_c1 | T3 | T1 vs C | pred_score | Not overconfident |  | ai_vs_no_ai |  | Table B13 | In prediction, T1 versus C1 on pred_score, for Not overconfident | p. 31 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| pred_score_overconf_vs_not_t1_c1 | T3 | T1 vs C | pred_score | Overconfident vs not overconfident |  | interaction |  | Table B13 | In prediction, T1 versus C1 on pred_score, for Overconfident vs not overconfident | p. 31 ✓ “Overconfident x Trt” |
| pred_score_no_quant_t1_c1 | T3 | T1 vs C | pred_score | No Quant Degree |  | ai_vs_no_ai |  | Table B14 | In prediction, T1 versus C1 on pred_score, for No Quant Degree | p. 32 ✓ “Effects of AI to workers performance on data science tasks, relative to data scientists” |
| pred_score_quant_vs_no_t1_c1 | T3 | T1 vs C | pred_score | Quant Degree vs no Quant Degree |  | interaction |  | Table B14 | In prediction, T1 versus C1 on pred_score, for Quant Degree vs no Quant Degree | p. 32 ✓ “Quant Degree x Trt” |
| coding_submitted_t1_c1 | T1 | T1 vs C | coding_submitted | full sample |  | ai_vs_no_ai |  | Table 1, Table B4 | In coding, T1 versus C1 on coding_submitted, for full sample | p. 6 ✓ “Effect of treatment on submitting each task” |
| stats_submitted_t1_c1 | T2 | T1 vs C | stats_submitted | full sample |  | ai_vs_no_ai |  | Table 1, Table B4 | In statistics, T1 versus C1 on stats_submitted, for full sample | p. 6 ✓ “Effect of treatment on submitting each task” |
| pred_submitted_t1_c1 | T3 | T1 vs C | pred_submitted | full sample |  | ai_vs_no_ai |  | Table 1, Table B4 | In prediction, T1 versus C1 on pred_submitted, for full sample | p. 6 ✓ “Effect of treatment on submitting each task” |
| task_submitted_t1_c1 | T4 | T1 vs C | task_submitted | full sample |  | ai_vs_no_ai |  | Table B5 | In pooled_tasks, T1 versus C1 on task_submitted, for full sample | p. 24 ✓ “Effects of AI to whether or not they get submit any answer on each task” |
| coding_mins_t1_c1 | T1 | T1 vs C | coding_mins | full sample |  | ai_vs_no_ai |  | Table B6 | In coding, T1 versus C1 on coding_mins, for full sample | p. 24 ✓ “Effects of AI on number of minutes to complete each task” |
| stats_mins_t1_c1 | T2 | T1 vs C | stats_mins | full sample |  | ai_vs_no_ai |  | Table B6 | In statistics, T1 versus C1 on stats_mins, for full sample | p. 24 ✓ “Effects of AI on number of minutes to complete each task” |
| pred_mins_t1_c1 | T3 | T1 vs C | pred_mins | full sample |  | ai_vs_no_ai |  | Table B6 | In prediction, T1 versus C1 on pred_mins, for full sample | p. 24 ✓ “Effects of AI on number of minutes to complete each task” |
| coding_cleaning_t1_c1 | T1 | T1 vs C | coding_cleaning | full sample |  | ai_vs_no_ai |  | Table B19, Figure B3 | In coding, T1 versus C1 on coding_cleaning, for full sample | p. 37 ✓ “Effect of AI treatment on workers’ coding performance, relative to data scientists” |
| coding_cleaning_t1_c2 | T1 | T1 vs C2 | coding_cleaning | full sample |  | vs_benchmark |  | Figure B3 | In coding, T1 versus C2 on coding_cleaning, for full sample | p. 38 ✓ “Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| coding_cleaning_c1_c2 | T1 | C vs C2 | coding_cleaning | full sample |  | vs_benchmark |  | Figure B3 | In coding, C1 versus C2 on coding_cleaning, for full sample | p. 38 ✓ “Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| coding_correct_t1_c1 | T1 | T1 vs C | coding_correct | full sample |  | ai_vs_no_ai |  | Table B19, Figure B3 | In coding, T1 versus C1 on coding_correct, for full sample | p. 37 ✓ “Effect of AI treatment on workers’ coding performance, relative to data scientists” |
| coding_correct_t1_c2 | T1 | T1 vs C2 | coding_correct | full sample |  | vs_benchmark |  | Figure B3 | In coding, T1 versus C2 on coding_correct, for full sample | p. 38 ✓ “Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| coding_correct_c1_c2 | T1 | C vs C2 | coding_correct | full sample |  | vs_benchmark |  | Figure B3 | In coding, C1 versus C2 on coding_correct, for full sample | p. 38 ✓ “Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| coding_merge_t1_c1 | T1 | T1 vs C | coding_merge | full sample |  | ai_vs_no_ai |  | Table B19, Figure B3 | In coding, T1 versus C1 on coding_merge, for full sample | p. 37 ✓ “Effect of AI treatment on workers’ coding performance, relative to data scientists” |
| coding_merge_t1_c2 | T1 | T1 vs C2 | coding_merge | full sample |  | vs_benchmark |  | Figure B3 | In coding, T1 versus C2 on coding_merge, for full sample | p. 38 ✓ “Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| coding_merge_c1_c2 | T1 | C vs C2 | coding_merge | full sample |  | vs_benchmark |  | Figure B3 | In coding, C1 versus C2 on coding_merge, for full sample | p. 38 ✓ “Effect of AI treatment on workers’ coding performance relative to that of data scientists” |
| stats_identifying_t1_c1 | T2 | T1 vs C | stats_identifying | full sample |  | ai_vs_no_ai |  | Table B20, Figure B4 | In statistics, T1 versus C1 on stats_identifying, for full sample | p. 39 ✓ “Effect of AI treatment on workers’ statistics performance, relative to data scientists” |
| stats_identifying_t1_c2 | T2 | T1 vs C2 | stats_identifying | full sample |  | vs_benchmark |  | Figure B4 | In statistics, T1 versus C2 on stats_identifying, for full sample | p. 40 ✓ “Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| stats_identifying_c1_c2 | T2 | C vs C2 | stats_identifying | full sample |  | vs_benchmark |  | Figure B4 | In statistics, C1 versus C2 on stats_identifying, for full sample | p. 40 ✓ “Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| stats_visual_t1_c1 | T2 | T1 vs C | stats_visual | full sample |  | ai_vs_no_ai |  | Table B20, Figure B4 | In statistics, T1 versus C1 on stats_visual, for full sample | p. 39 ✓ “Effect of AI treatment on workers’ statistics performance, relative to data scientists” |
| stats_visual_t1_c2 | T2 | T1 vs C2 | stats_visual | full sample |  | vs_benchmark |  | Figure B4 | In statistics, T1 versus C2 on stats_visual, for full sample | p. 40 ✓ “Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| stats_visual_c1_c2 | T2 | C vs C2 | stats_visual | full sample |  | vs_benchmark |  | Figure B4 | In statistics, C1 versus C2 on stats_visual, for full sample | p. 40 ✓ “Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| stats_prob_t1_c1 | T2 | T1 vs C | stats_prob | full sample |  | ai_vs_no_ai |  | Table B20, Figure B4 | In statistics, T1 versus C1 on stats_prob, for full sample | p. 39 ✓ “Effect of AI treatment on workers’ statistics performance, relative to data scientists” |
| stats_prob_t1_c2 | T2 | T1 vs C2 | stats_prob | full sample |  | vs_benchmark |  | Figure B4 | In statistics, T1 versus C2 on stats_prob, for full sample | p. 40 ✓ “Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| stats_prob_c1_c2 | T2 | C vs C2 | stats_prob | full sample |  | vs_benchmark |  | Figure B4 | In statistics, C1 versus C2 on stats_prob, for full sample | p. 40 ✓ “Effect of AI treatment on workers’ statistical performance relative to that of data scientists” |
| pred_process_t1_c1 | T3 | T1 vs C | pred_process | full sample |  | ai_vs_no_ai |  | Table B21, Figure B5 | In prediction, T1 versus C1 on pred_process, for full sample | p. 39 ✓ “Effect of AI treatment on workers’ prediction scores, relative to data scientists” |
| pred_process_t1_c2 | T3 | T1 vs C2 | pred_process | full sample |  | vs_benchmark |  | Figure B5 | In prediction, T1 versus C2 on pred_process, for full sample | p. 41 ✓ “Effect of AI treatment on workers’ prediction performance relative to that of data scientists” |
| pred_process_c1_c2 | T3 | C vs C2 | pred_process | full sample |  | vs_benchmark |  | Figure B5 | In prediction, C1 versus C2 on pred_process, for full sample | p. 41 ✓ “Effect of AI treatment on workers’ prediction performance relative to that of data scientists” |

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

### coding_score_t1_c1 — In coding, T1 versus C1 on coding_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_t1_c1_main | main | Table B3, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | No controls. Printed as a proportion, stated in text as percentage points. |  | -0.63 |  |  |  |  | 300 | 0.490 *** | 0.49 | regression_coefficient | score | 0.036 |  |  | *** |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.201∗∗∗ \| 0.172∗∗∗ \|” | p. 6 ✓ “On the coding task, treated workers performed 49 percentage points better than did workers in the control group.” |
| coding_score_t1_c1_b16_1 | supporting | Table B16, col (1), row GenAI Treatment Assigned (Trt) | No controls |  | -0.629 |  |  |  |  | 300 | 0.490 *** | 0.49 | regression_coefficient | score | 0.038 |  |  | *** |  |  | p. 34 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.491∗∗∗ \| 0.487∗∗∗ \| 0.559∗∗∗ \| 0.564∗∗∗ \|” |  |
| coding_score_t1_c1_b16_2 | robustness | Table B16, col (2), row GenAI Treatment Assigned (Trt) | Controls for gender, office location, native english status, and prior coding ability |  |  |  |  |  |  | 300 | 0.491*** | 0.491 | regression_coefficient | score | 0.038 |  |  | *** |  |  | p. 34 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.491∗∗∗ \| 0.487∗∗∗ \| 0.559∗∗∗ \| 0.564∗∗∗ \|” |  |
| coding_score_t1_c1_b16_3 | robustness | Table B16, col (3), row GenAI Treatment Assigned (Trt) | Additional controls for different measures of the workers prior technical experience |  |  |  |  |  |  | 300 | 0.487*** | 0.487 | regression_coefficient | score | 0.038 |  |  | *** |  |  | p. 34 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.491∗∗∗ \| 0.487∗∗∗ \| 0.559∗∗∗ \| 0.564∗∗∗ \|” |  |
| coding_score_t1_c1_lee_lower | robustness | Table B15, col Lee Lower Bound, row Coding Task Score | Lee Lower Bound |  |  |  |  |  |  |  | 0.471*** | 0.471 | regression_coefficient | score | 0.052 |  |  | *** |  |  | p. 33 ✓ “Coding Task Score \| 0.491*** \| 0.471*** \| 0.556*** \|” |  |
| coding_score_t1_c1_lee_upper | robustness | Table B15, col Lee Upper Bound, row Coding Task Score | Lee Upper Bound |  |  |  |  |  |  |  | 0.556*** | 0.556 | regression_coefficient | score | 0.054 |  |  | *** |  |  | p. 33 ✓ “Coding Task Score \| 0.491*** \| 0.471*** \| 0.556*** \|” |  |

*Why coding_score_t1_c1_main is the main estimate:* First column of the main appendix table without controls, quoted in text.

### coding_score_t1_c2 — In coding, T1 versus C2 on coding_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_t1_c2_main | main | Table B9, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | Regression against data scientist benchmark |  | 0 |  |  |  |  | 331 | -0.140* | -0.14 | regression_coefficient | score | 0.0833 |  |  | * |  |  | p. 27 ✓ “GenAI Treatment Assigned (Trt) \| -0.140* \| -0.123*** \| 0.260*** \|” | p. 7 ✓ “On average, control group workers were 63 percentage points away from the performance of data scientists, while treatment group workers were only 14 percentage points away.” |

*Why coding_score_t1_c2_main is the main estimate:* Main table comparing treatments to data scientists.

### coding_score_c1_c2 — In coding, C1 versus C2 on coding_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_c1_c2_main | main | Table B9, col Coding Task Score (1), row Control Assigned | Regression against data scientist benchmark |  | 0 |  |  |  |  | 331 | -0.629*** | -0.629 | regression_coefficient | score | 0.0809 |  |  | *** |  |  | p. 27 ✓ “Control Assigned \| -0.629*** \| -0.323*** \| 0.432*** \|” | p. 7 ✓ “On average, control group workers were 63 percentage points away from the performance of data scientists, while treatment group workers were only 14 percentage points away.” |

*Why coding_score_c1_c2_main is the main estimate:* Main table comparing control to data scientists.

### coding_score_never_coded_t1_c1 — In coding, T1 versus C1 on coding_score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_never_coded_t1_c1_main | main | Table B11, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | Base effect in interacted model |  | -0.63 |  |  |  |  | 300 | 0.547 *** | 0.547 | regression_coefficient | score | 0.052 |  |  | *** |  |  | p. 29 ✓ “GenAI Treatment Assigned (Trt) \| 0.547 ∗∗∗ \| 0.311∗∗∗ \| 0.091 \|” |  |
| coding_score_never_coded_t1_c1_b16_4 | robustness | Table B16, col (4), row GenAI Treatment Assigned (Trt) | Interacted model with basic covariates |  |  |  |  |  |  | 300 | 0.559*** | 0.559 | regression_coefficient | score | 0.069 |  |  | *** |  |  | p. 34 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.491∗∗∗ \| 0.487∗∗∗ \| 0.559∗∗∗ \| 0.564∗∗∗ \|” |  |
| coding_score_never_coded_t1_c1_b16_5 | robustness | Table B16, col (5), row GenAI Treatment Assigned (Trt) | Interacted model with additional covariates |  |  |  |  |  |  | 300 | 0.564*** | 0.564 | regression_coefficient | score | 0.069 |  |  | *** |  |  | p. 34 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.491∗∗∗ \| 0.487∗∗∗ \| 0.559∗∗∗ \| 0.564∗∗∗ \|” |  |

*Why coding_score_never_coded_t1_c1_main is the main estimate:* Main table for interactions with prior coding knowledge.

### coding_score_basic_t1_c1 — In coding, T1 versus C1 on coding_score, for Basic coding

*No estimate mapped.*

### coding_score_competent_t1_c1 — In coding, T1 versus C1 on coding_score, for Competent coder

*No estimate mapped.*

### coding_score_basic_vs_never_t1_c1 — In coding, T1 versus C1 on coding_score, for Basic coding vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_basic_vs_never_t1_c1_main | main | Table B11, col Coding Task Score (1), row Coding basics x Trt | Interaction model |  |  |  |  |  |  | 300 | -0.131 | -0.131 | regression_coefficient | score | 0.08 |  |  |  |  |  | p. 29 ✓ “Coding basics x Trt \| −0.131 \| −0.143∗∗ \| 0.052 \|” |  |
| coding_score_basic_vs_never_t1_c1_b16_4 | robustness | Table B16, col (4), row Coding basics x Trt | Interaction with basic covariates |  |  |  |  |  |  | 300 | -0.162* | -0.162 | regression_coefficient | score | 0.094 |  |  | * |  |  | p. 34 ✓ “Coding basics x Trt \|  \|  \|  \| −0.162∗ \| −0.160∗ \|” |  |
| coding_score_basic_vs_never_t1_c1_b16_5 | robustness | Table B16, col (5), row Coding basics x Trt | Interaction with full covariates |  |  |  |  |  |  | 300 | -0.160* | -0.16 | regression_coefficient | score | 0.095 |  |  | * |  |  | p. 34 ✓ “Coding basics x Trt \|  \|  \|  \| −0.162∗ \| −0.160∗ \|” |  |

*Why coding_score_basic_vs_never_t1_c1_main is the main estimate:* Main interaction table

### coding_score_competent_vs_never_t1_c1 — In coding, T1 versus C1 on coding_score, for Competent coder vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_competent_vs_never_t1_c1_main | main | Table B11, col Coding Task Score (1), row Competent coder x Trt | Interaction model |  |  |  |  |  |  | 300 | -0.038 | -0.038 | regression_coefficient | score | 0.085 |  |  |  |  |  | p. 29 ✓ “Competent coder x Trt \| −0.038 \| −0.154∗∗ \| 0.175 \|” |  |
| coding_score_competent_vs_never_t1_c1_b16_4 | robustness | Table B16, col (4), row Competent coder x Trt | Interaction with basic covariates |  |  |  |  |  |  | 300 | -0.042 | -0.042 | regression_coefficient | score | 0.094 |  |  |  |  |  | p. 34 ✓ “Competent coder x Trt \|  \|  \|  \| −0.042 \| −0.056 \|” |  |
| coding_score_competent_vs_never_t1_c1_b16_5 | robustness | Table B16, col (5), row Competent coder x Trt | Interaction with full covariates |  |  |  |  |  |  | 300 | -0.056 | -0.056 | regression_coefficient | score | 0.094 |  |  |  |  |  | p. 34 ✓ “Competent coder x Trt \|  \|  \|  \| −0.042 \| −0.056 \|” |  |

*Why coding_score_competent_vs_never_t1_c1_main is the main estimate:* Main interaction table

### coding_score_never_t1_c2 — In coding, T1 versus C2 on coding_score, for Never coded

*No estimate mapped.*

### coding_score_never_c1_c2 — In coding, C1 versus C2 on coding_score, for Never coded

*No estimate mapped.*

### coding_score_basic_t1_c2 — In coding, T1 versus C2 on coding_score, for Basic coding

*No estimate mapped.*

### coding_score_basic_c1_c2 — In coding, C1 versus C2 on coding_score, for Basic coding

*No estimate mapped.*

### coding_score_competent_t1_c2 — In coding, T1 versus C2 on coding_score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_competent_t1_c2_main | main | text | Comparison of subgroup treated vs benchmark |  |  |  |  |  |  |  |  | -0.05 | mean_difference | score |  |  |  |  |  |  | p. 7 ✓ “while the treated workers scored a mere 5 percentage points less than the data scientists.” |  |

*Why coding_score_competent_t1_c2_main is the main estimate:* Reported in text

### coding_score_competent_c1_c2 — In coding, C1 versus C2 on coding_score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_competent_c1_c2_main | main | text | Comparison of subgroup control vs benchmark |  |  |  |  |  |  |  |  | -0.56 | mean_difference | score |  |  |  |  |  |  | p. 7 ✓ “the control group’s average score on the coding task was 56 percentage points away from the data scientists’ benchmark” |  |

*Why coding_score_competent_c1_c2_main is the main estimate:* Reported in text

### coding_score_lack_know_t1_c1 — In coding, T1 versus C1 on coding_score, for Lack of knowledge of GPT's strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_lack_know_t1_c1_main | main | Table B12, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | Base effect for lack of knowledge |  | -0.63 |  |  |  |  | 300 | 0.503 *** | 0.503 | regression_coefficient | score | 0.041 |  |  | *** |  |  | p. 30 ✓ “GenAI Treatment Assigned (Trt) \| 0.503 ∗∗∗ \| 0.183∗∗∗ \| 0.128∗∗∗ \|” |  |

*Why coding_score_lack_know_t1_c1_main is the main estimate:* Main interaction table for GPT knowledge

### coding_score_know_vs_lack_t1_c1 — In coding, T1 versus C1 on coding_score, for Knowledge of GPT's strengths vs lack thereof

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_know_vs_lack_t1_c1_main | main | Table B12, col Coding Task Score (1), row Knowledge of GPT’s strengths x Trt | Interaction with knowledge |  |  |  |  |  |  | 300 | -0.062 | -0.062 | regression_coefficient | score | 0.088 |  |  |  |  |  | p. 30 ✓ “Knowledge of GPT’s strengths x Trt \| −0.062 \| 0.080 \| 0.195 ∗∗ \|” |  |

*Why coding_score_know_vs_lack_t1_c1_main is the main estimate:* Main interaction table for GPT knowledge

### coding_score_not_overconf_t1_c1 — In coding, T1 versus C1 on coding_score, for Not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_not_overconf_t1_c1_main | main | Table B13, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | Base effect for not overconfident |  | -0.63 |  |  |  |  | 300 | 0.512 *** | 0.512 | regression_coefficient | score | 0.048 |  |  | *** |  |  | p. 31 ✓ “GenAI Treatment Assigned (Trt) \| 0.512 ∗∗∗ \| 0.250∗∗∗ \| 0.214∗∗∗ \|” |  |

*Why coding_score_not_overconf_t1_c1_main is the main estimate:* Main interaction table for overconfidence

### coding_score_overconf_vs_not_t1_c1 — In coding, T1 versus C1 on coding_score, for Overconfident vs not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_overconf_vs_not_t1_c1_main | main | Table B13, col Coding Task Score (1), row Overconfident x Trt | Interaction with overconfidence |  |  |  |  |  |  | 300 | -0.046 | -0.046 | regression_coefficient | score | 0.072 |  |  |  |  |  | p. 31 ✓ “Overconfident x Trt \| −0.046 \| −0.094∗ \| −0.087 \|” |  |

*Why coding_score_overconf_vs_not_t1_c1_main is the main estimate:* Main interaction table for overconfidence

### coding_score_no_quant_t1_c1 — In coding, T1 versus C1 on coding_score, for No Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_no_quant_t1_c1_main | main | Table B14, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) | Base effect for no quant degree |  | -0.63 |  |  |  |  | 300 | 0.468 *** | 0.468 | regression_coefficient | score | 0.041 |  |  | *** |  |  | p. 32 ✓ “GenAI Treatment Assigned (Trt) \| 0.468 ∗∗∗ \| 0.184∗∗∗ \| 0.193∗∗∗ \|” |  |

*Why coding_score_no_quant_t1_c1_main is the main estimate:* Main interaction table for quant degree

### coding_score_quant_vs_no_t1_c1 — In coding, T1 versus C1 on coding_score, for Quant Degree vs no Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_score_quant_vs_no_t1_c1_main | main | Table B14, col Coding Task Score (1), row Quant Degree x Trt | Interaction with quant degree |  |  |  |  |  |  | 300 | 0.090 | 0.09 | regression_coefficient | score | 0.081 |  |  |  |  |  | p. 32 ✓ “Quant Degree x Trt \| 0.090 \| 0.089 \| −0.070 \|” |  |

*Why coding_score_quant_vs_no_t1_c1_main is the main estimate:* Main interaction table for quant degree

### stats_score_t1_c1 — In statistics, T1 versus C1 on stats_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_t1_c1_main | main | Table B3, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | No controls |  | -0.32 |  |  |  |  | 330 | 0.201*** | 0.201 | regression_coefficient | score | 0.026 |  |  | *** |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.201∗∗∗ \| 0.172∗∗∗ \|” | p. 3 ✓ “treated workers perform 49, 20, and 18 percentage points better than those in the control group on coding, statistics, and prediction problems, respectively.” |
| stats_score_t1_c1_b17_1 | supporting | Table B17, col (1), row GenAI Treatment Assigned (Trt) | No controls |  | -0.323 |  |  |  |  | 330 | 0.201 *** | 0.201 | regression_coefficient | score | 0.026 |  |  | *** |  |  | p. 35 ✓ “GenAI Treatment Assigned (Trt) \| 0.201 ∗∗∗ \| 0.201∗∗∗ \| 0.206∗∗∗ \| 0.308∗∗∗ \| 0.309∗∗∗ \|” |  |
| stats_score_t1_c1_b17_2 | robustness | Table B17, col (2), row GenAI Treatment Assigned (Trt) | Basic controls |  |  |  |  |  |  | 330 | 0.201*** | 0.201 | regression_coefficient | score | 0.026 |  |  | *** |  |  | p. 35 ✓ “GenAI Treatment Assigned (Trt) \| 0.201 ∗∗∗ \| 0.201∗∗∗ \| 0.206∗∗∗ \| 0.308∗∗∗ \| 0.309∗∗∗ \|” |  |
| stats_score_t1_c1_b17_3 | robustness | Table B17, col (3), row GenAI Treatment Assigned (Trt) | Full controls |  |  |  |  |  |  | 330 | 0.206*** | 0.206 | regression_coefficient | score | 0.026 |  |  | *** |  |  | p. 35 ✓ “GenAI Treatment Assigned (Trt) \| 0.201 ∗∗∗ \| 0.201∗∗∗ \| 0.206∗∗∗ \| 0.308∗∗∗ \| 0.309∗∗∗ \|” |  |
| stats_score_t1_c1_lee_lower | robustness | Table B15, col Lee Lower Bound, row Statistics Task Score | Lee Lower Bound |  |  |  |  |  |  |  | 0.194** | 0.194 | regression_coefficient | score | 0.043 |  |  | ** |  |  | p. 33 ✓ “Statistics Task Score \| 0.200*** \| 0.194** \| 0.201*** \|” |  |
| stats_score_t1_c1_lee_upper | robustness | Table B15, col Lee Upper Bound, row Statistics Task Score | Lee Upper Bound |  |  |  |  |  |  |  | 0.201*** | 0.201 | regression_coefficient | score | 0.043 |  |  | *** |  |  | p. 33 ✓ “Statistics Task Score \| 0.200*** \| 0.194** \| 0.201*** \|” |  |

*Why stats_score_t1_c1_main is the main estimate:* Main table without controls

### stats_score_t1_c2 — In statistics, T1 versus C2 on stats_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_t1_c2_main | main | Table B9, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | Regression against data scientist benchmark |  | 0 |  |  |  |  | 357 | -0.123*** | -0.123 | regression_coefficient | score | 0.0439 |  |  | *** |  |  | p. 27 ✓ “GenAI Treatment Assigned (Trt) \| -0.140* \| -0.123*** \| 0.260*** \|” | p. 7 ✓ “On the statistical understanding problem, the treatment group performed only 12 percentage points lower than the benchmark” |

*Why stats_score_t1_c2_main is the main estimate:* Main comparison against data scientists

### stats_score_c1_c2 — In statistics, C1 versus C2 on stats_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_c1_c2_main | main | Table B9, col Stats Task Score (2), row Control Assigned | Regression against data scientist benchmark |  | 0 |  |  |  |  | 357 | -0.323*** | -0.323 | regression_coefficient | score | 0.0437 |  |  | *** |  |  | p. 27 ✓ “Control Assigned \| -0.629*** \| -0.323*** \| 0.432*** \|” | p. 7 ✓ “In the control group, workers’ performance was on average 32 percentage points lower than that of the data scientists.” |

*Why stats_score_c1_c2_main is the main estimate:* Main comparison against data scientists

### stats_score_never_coded_t1_c1 — In statistics, T1 versus C1 on stats_score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_never_coded_t1_c1_main | main | Table B11, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | Base effect in interacted model |  | -0.32 |  |  |  |  | 330 | 0.311*** | 0.311 | regression_coefficient | score | 0.048 |  |  | *** |  |  | p. 29 ✓ “GenAI Treatment Assigned (Trt) \| 0.547 ∗∗∗ \| 0.311∗∗∗ \| 0.091 \|” |  |
| stats_score_never_coded_t1_c1_b17_4 | robustness | Table B17, col (4), row GenAI Treatment Assigned (Trt) | Interacted model with basic controls |  |  |  |  |  |  | 330 | 0.308*** | 0.308 | regression_coefficient | score | 0.045 |  |  | *** |  |  | p. 35 ✓ “GenAI Treatment Assigned (Trt) \| 0.201 ∗∗∗ \| 0.201∗∗∗ \| 0.206∗∗∗ \| 0.308∗∗∗ \| 0.309∗∗∗ \|” |  |
| stats_score_never_coded_t1_c1_b17_5 | robustness | Table B17, col (5), row GenAI Treatment Assigned (Trt) | Interacted model with full controls |  |  |  |  |  |  | 330 | 0.309*** | 0.309 | regression_coefficient | score | 0.045 |  |  | *** |  |  | p. 35 ✓ “GenAI Treatment Assigned (Trt) \| 0.201 ∗∗∗ \| 0.201∗∗∗ \| 0.206∗∗∗ \| 0.308∗∗∗ \| 0.309∗∗∗ \|” |  |

*Why stats_score_never_coded_t1_c1_main is the main estimate:* Main interaction table base effect

### stats_score_basic_t1_c1 — In statistics, T1 versus C1 on stats_score, for Basic coding

*No estimate mapped.*

### stats_score_competent_t1_c1 — In statistics, T1 versus C1 on stats_score, for Competent coder

*No estimate mapped.*

### stats_score_basic_vs_never_t1_c1 — In statistics, T1 versus C1 on stats_score, for Basic coding vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_basic_vs_never_t1_c1_main | main | Table B11, col Stats Task Score (2), row Coding basics x Trt | Interaction model |  |  |  |  |  |  | 330 | -0.143** | -0.143 | regression_coefficient | score | 0.063 |  |  | ** |  |  | p. 29 ✓ “Coding basics x Trt \| −0.131 \| −0.143∗∗ \| 0.052 \|” |  |
| stats_score_basic_vs_never_t1_c1_b17_4 | robustness | Table B17, col (4), row Coding basics x Trt | Interaction model with controls |  |  |  |  |  |  | 330 | -0.137** | -0.137 | regression_coefficient | score | 0.063 |  |  | ** |  |  | p. 35 ✓ “Coding basics x Trt \|  \|  \|  \| −0.137∗∗ \| −0.130∗∗ \|” |  |
| stats_score_basic_vs_never_t1_c1_b17_5 | robustness | Table B17, col (5), row Coding basics x Trt | Interaction model with full controls |  |  |  |  |  |  | 330 | -0.130** | -0.13 | regression_coefficient | score | 0.063 |  |  | ** |  |  | p. 35 ✓ “Coding basics x Trt \|  \|  \|  \| −0.137∗∗ \| −0.130∗∗ \|” |  |

*Why stats_score_basic_vs_never_t1_c1_main is the main estimate:* Main interaction table

### stats_score_competent_vs_never_t1_c1 — In statistics, T1 versus C1 on stats_score, for Competent coder vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_competent_vs_never_t1_c1_main | main | Table B11, col Stats Task Score (2), row Competent coder x Trt | Interaction model |  |  |  |  |  |  | 330 | -0.154** | -0.154 | regression_coefficient | score | 0.062 |  |  | ** |  |  | p. 29 ✓ “Competent coder x Trt \| −0.038 \| −0.154∗∗ \| 0.175 \|” |  |
| stats_score_competent_vs_never_t1_c1_b17_4 | robustness | Table B17, col (4), row Competent coder x Trt | Interaction model with controls |  |  |  |  |  |  | 330 | -0.147** | -0.147 | regression_coefficient | score | 0.061 |  |  | ** |  |  | p. 35 ✓ “Competent coder x Trt \|  \|  \|  \| −0.147∗∗ \| −0.153∗∗ \|” |  |
| stats_score_competent_vs_never_t1_c1_b17_5 | robustness | Table B17, col (5), row Competent coder x Trt | Interaction model with full controls |  |  |  |  |  |  | 330 | -0.153** | -0.153 | regression_coefficient | score | 0.062 |  |  | ** |  |  | p. 35 ✓ “Competent coder x Trt \|  \|  \|  \| −0.147∗∗ \| −0.153∗∗ \|” |  |

*Why stats_score_competent_vs_never_t1_c1_main is the main estimate:* Main interaction table

### stats_score_never_t1_c2 — In statistics, T1 versus C2 on stats_score, for Never coded

*No estimate mapped.*

### stats_score_never_c1_c2 — In statistics, C1 versus C2 on stats_score, for Never coded

*No estimate mapped.*

### stats_score_basic_t1_c2 — In statistics, T1 versus C2 on stats_score, for Basic coding

*No estimate mapped.*

### stats_score_basic_c1_c2 — In statistics, C1 versus C2 on stats_score, for Basic coding

*No estimate mapped.*

### stats_score_competent_t1_c2 — In statistics, T1 versus C2 on stats_score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_competent_t1_c2_main | main | text | Comparison of subgroup treated vs benchmark |  |  |  |  |  |  |  |  | -0.05 | mean_difference | score |  |  |  |  |  |  | p. 7 ✓ “while the treated workers scored 5 percentage points away.” |  |

*Why stats_score_competent_t1_c2_main is the main estimate:* Reported in text

### stats_score_competent_c1_c2 — In statistics, C1 versus C2 on stats_score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_competent_c1_c2_main | main | text | Comparison of subgroup control vs benchmark |  |  |  |  |  |  |  |  | -0.21 | mean_difference | score |  |  |  |  |  |  | p. 7 ✓ “On the statistics task, the control group’s competent coders performed 21 percentage points away from the benchmark” |  |

*Why stats_score_competent_c1_c2_main is the main estimate:* Reported in text

### stats_score_lack_know_t1_c1 — In statistics, T1 versus C1 on stats_score, for Lack of knowledge of GPT's strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_lack_know_t1_c1_main | main | Table B12, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | Base effect for lack of knowledge |  | -0.32 |  |  |  |  | 330 | 0.183*** | 0.183 | regression_coefficient | score | 0.03 |  |  | *** |  |  | p. 30 ✓ “GenAI Treatment Assigned (Trt) \| 0.503 ∗∗∗ \| 0.183∗∗∗ \| 0.128∗∗∗ \|” |  |

*Why stats_score_lack_know_t1_c1_main is the main estimate:* Main interaction table for GPT knowledge

### stats_score_know_vs_lack_t1_c1 — In statistics, T1 versus C1 on stats_score, for Knowledge of GPT's strengths vs lack thereof

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_know_vs_lack_t1_c1_main | main | Table B12, col Stats Task Score (2), row Knowledge of GPT’s strengths x Trt | Interaction with knowledge |  |  |  |  |  |  | 330 | 0.080 | 0.08 | regression_coefficient | score | 0.063 |  |  |  |  |  | p. 30 ✓ “Knowledge of GPT’s strengths x Trt \| −0.062 \| 0.080 \| 0.195 ∗∗ \|” |  |

*Why stats_score_know_vs_lack_t1_c1_main is the main estimate:* Main interaction table for GPT knowledge

### stats_score_not_overconf_t1_c1 — In statistics, T1 versus C1 on stats_score, for Not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_not_overconf_t1_c1_main | main | Table B13, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | Base effect for not overconfident |  | -0.32 |  |  |  |  | 330 | 0.250*** | 0.25 | regression_coefficient | score | 0.038 |  |  | *** |  |  | p. 31 ✓ “GenAI Treatment Assigned (Trt) \| 0.512 ∗∗∗ \| 0.250∗∗∗ \| 0.214∗∗∗ \|” |  |

*Why stats_score_not_overconf_t1_c1_main is the main estimate:* Main interaction table for overconfidence

### stats_score_overconf_vs_not_t1_c1 — In statistics, T1 versus C1 on stats_score, for Overconfident vs not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_overconf_vs_not_t1_c1_main | main | Table B13, col Stats Task Score (2), row Overconfident x Trt | Interaction with overconfidence |  |  |  |  |  |  | 330 | -0.094* | -0.094 | regression_coefficient | score | 0.052 |  |  | * |  |  | p. 31 ✓ “Overconfident x Trt \| −0.046 \| −0.094∗ \| −0.087 \|” |  |

*Why stats_score_overconf_vs_not_t1_c1_main is the main estimate:* Main interaction table for overconfidence

### stats_score_no_quant_t1_c1 — In statistics, T1 versus C1 on stats_score, for No Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_no_quant_t1_c1_main | main | Table B14, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) | Base effect for no quant degree |  | -0.32 |  |  |  |  | 330 | 0.184*** | 0.184 | regression_coefficient | score | 0.03 |  |  | *** |  |  | p. 32 ✓ “GenAI Treatment Assigned (Trt) \| 0.468 ∗∗∗ \| 0.184∗∗∗ \| 0.193∗∗∗ \|” |  |

*Why stats_score_no_quant_t1_c1_main is the main estimate:* Main interaction table for quant degree

### stats_score_quant_vs_no_t1_c1 — In statistics, T1 versus C1 on stats_score, for Quant Degree vs no Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_score_quant_vs_no_t1_c1_main | main | Table B14, col Stats Task Score (2), row Quant Degree x Trt | Interaction with quant degree |  |  |  |  |  |  | 330 | 0.089 | 0.089 | regression_coefficient | score | 0.057 |  |  |  |  |  | p. 32 ✓ “Quant Degree x Trt \| 0.090 \| 0.089 \| −0.070 \|” |  |

*Why stats_score_quant_vs_no_t1_c1_main is the main estimate:* Main interaction table for quant degree

### pred_score_t1_c1 — In prediction, T1 versus C1 on pred_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_t1_c1_tabB3 | main | Table B3, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | No controls |  | -0.43 |  |  |  |  | 298 | 0.172*** | 0.172 | mean_difference | score | 0.042 |  |  |  |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.490 ∗∗∗ \| 0.201∗∗∗ \| 0.172∗∗∗ \|” | p. 7 ✓ “On the prediction problem, compared with control group workers, treated workers obtain results 17 percentage points closer to those of data scientists.” |
| pred_score_t1_c1_tabB18_c1 | supporting | Table B18, col Mean Absolute Error (1), row GenAI Treatment Assigned (Trt) | No controls |  | -0.432 |  |  |  |  | 298 | 0.172*** | 0.172 | mean_difference | score | 0.041 |  |  |  |  |  | p. 36 ✓ “GenAI Treatment Assigned (Trt) \| 0.172 ∗∗∗ \| 0.182∗∗∗ \| 0.168∗∗∗ \| 0.103 \| 0.086 \|” |  |
| pred_score_t1_c1_tabB18_c2 | supporting | Table B18, col (2), row GenAI Treatment Assigned (Trt) | With basic controls |  | -0.491 |  |  |  |  | 298 | 0.182*** | 0.182 | mean_difference | score | 0.041 |  |  |  |  |  | p. 36 ✓ “GenAI Treatment Assigned (Trt) \| 0.172 ∗∗∗ \| 0.182∗∗∗ \| 0.168∗∗∗ \| 0.103 \| 0.086 \|” |  |
| pred_score_t1_c1_tabB18_c3 | supporting | Table B18, col (3), row GenAI Treatment Assigned (Trt) | With technical controls |  | -0.516 |  |  |  |  | 298 | 0.168*** | 0.168 | mean_difference | score | 0.042 |  |  |  |  |  | p. 36 ✓ “GenAI Treatment Assigned (Trt) \| 0.172 ∗∗∗ \| 0.182∗∗∗ \| 0.168∗∗∗ \| 0.103 \| 0.086 \|” |  |
| pred_score_t1_c1_tabB15 | robustness | Table B15, col Treatment effect, row Prediction Task Score | Lee Bounds |  |  |  |  |  |  |  | 0.182*** | 0.182 | mean_difference | score | 0.041 |  |  |  |  |  | p. 33 ✓ “Prediction Task Score \| 0.182*** \| 0.157*** \| 0.201*** \|” |  |
| pred_score_t1_c1_tabB21 | robustness | Table B21, col Mean Absolute Error (1), row GenAI Treatment Assigned (Trt) | No controls |  | -0.43 |  |  |  |  | 298 | 0.182*** | 0.182 | mean_difference | score | 0.041 |  |  |  |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) \| 0.182 ∗∗∗ \| 0.127∗∗∗ \|” |  |

*Why pred_score_t1_c1_tabB3 is the main estimate:* Main summary table and matched text quote

### pred_score_t1_c2 — In prediction, T1 versus C2 on pred_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_t1_c2_tabB9 | main | Table B9, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | Compared to data scientists |  | 0 |  |  |  |  | 342 | 0.260*** | 0.26 | mean_difference | score | 0.0238 |  |  |  |  |  | p. 27 ✓ “GenAI Treatment Assigned (Trt) \| -0.140* \| -0.123*** \| 0.260*** \|” |  |

*Why pred_score_t1_c2_tabB9 is the main estimate:* Only printed estimate for this comparison

### pred_score_c1_c2 — In prediction, C1 versus C2 on pred_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_c1_c2_tabB9 | main | Table B9, col Prediction Task Score (3), row Control Assigned | Compared to data scientists |  | 0 |  |  |  |  | 342 | 0.432*** | 0.432 | mean_difference | score | 0.0345 |  |  |  |  |  | p. 27 ✓ “Control Assigned \| -0.629*** \| -0.323*** \| 0.432*** \|” |  |

*Why pred_score_c1_c2_tabB9 is the main estimate:* Only printed estimate for this comparison

### pred_score_never_coded_t1_c1 — In prediction, T1 versus C1 on pred_score, for Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_never_coded_t1_c1_tabB11 | main | Table B11, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | Subgroup main effect for Never coded |  | -0.43 |  |  |  |  | 298 | 0.091 | 0.091 | mean_difference | score | 0.087 |  |  |  |  |  | p. 29 ✓ “GenAI Treatment Assigned (Trt) \| 0.547 ∗∗∗ \| 0.311∗∗∗ \| 0.091 \|” |  |

*Why pred_score_never_coded_t1_c1_tabB11 is the main estimate:* Only tabular estimate for this subgroup

### pred_score_basic_t1_c1 — In prediction, T1 versus C1 on pred_score, for Basic coding

*No estimate mapped.*

### pred_score_competent_t1_c1 — In prediction, T1 versus C1 on pred_score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_competent_t1_c1_text | main | text | Competent coder subgroup difference |  |  |  |  |  |  |  | 27 | 0.27 | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “On the prediction task, competent coders in the treatment group performed 27 percentage points better than did those in the control group” |  |

*Why pred_score_competent_t1_c1_text is the main estimate:* Only printed estimate for this subgroup

### pred_score_basic_vs_never_t1_c1 — In prediction, T1 versus C1 on pred_score, for Basic coding vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_basic_vs_never_t1_c1_tabB11 | main | Table B11, col Prediction Task Score (3), row Coding basics x Trt | Interaction of treatment and basic coding |  | -0.43 |  |  |  |  | 298 | 0.052 | 0.052 | interaction | score | 0.109 |  |  |  |  |  | p. 29 ✓ “Coding basics x Trt \| −0.131 \| −0.143∗∗ \| 0.052 \|” |  |
| pred_score_basic_vs_never_t1_c1_tabB18_c4 | supporting | Table B18, col (4), row Coding basics x Trt | Interaction with demographic controls |  | -0.494 |  |  |  |  | 298 | 0.051 | 0.051 | interaction | score | 0.101 |  |  |  |  |  | p. 36 ✓ “Coding basics x Trt \|  \|  \|  \| 0.051 \| 0.058 \|” |  |
| pred_score_basic_vs_never_t1_c1_tabB18_c5 | supporting | Table B18, col (5), row Coding basics x Trt | Interaction with technical controls |  | -0.515 |  |  |  |  | 298 | 0.058 | 0.058 | interaction | score | 0.101 |  |  |  |  |  | p. 36 ✓ “Coding basics x Trt \|  \|  \|  \| 0.051 \| 0.058 \|” |  |

*Why pred_score_basic_vs_never_t1_c1_tabB11 is the main estimate:* Main table for interactions

### pred_score_competent_vs_never_t1_c1 — In prediction, T1 versus C1 on pred_score, for Competent coder vs Never coded

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_competent_vs_never_t1_c1_tabB11 | main | Table B11, col Prediction Task Score (3), row Competent coder x Trt | Interaction of treatment and competent coder |  | -0.43 |  |  |  |  | 298 | 0.175 | 0.175 | interaction | score | 0.112 |  |  |  |  |  | p. 29 ✓ “Competent coder x Trt \| −0.038 \| −0.154∗∗ \| 0.175 \|” |  |
| pred_score_competent_vs_never_t1_c1_tabB18_c4 | supporting | Table B18, col (4), row Competent coder x Trt | Interaction with demographic controls |  | -0.494 |  |  |  |  | 298 | 0.173 | 0.173 | interaction | score | 0.107 |  |  |  |  |  | p. 36 ✓ “Competent coder x Trt \|  \|  \|  \| 0.173 \| 0.176 ∗ \|” |  |
| pred_score_competent_vs_never_t1_c1_tabB18_c5 | supporting | Table B18, col (5), row Competent coder x Trt | Interaction with technical controls |  | -0.515 |  |  |  |  | 298 | 0.176* | 0.176 | interaction | score | 0.107 |  |  |  |  |  | p. 36 ✓ “Competent coder x Trt \|  \|  \|  \| 0.173 \| 0.176 ∗ \|” |  |

*Why pred_score_competent_vs_never_t1_c1_tabB11 is the main estimate:* Main table for interactions

### pred_score_never_t1_c2 — In prediction, T1 versus C2 on pred_score, for Never coded

*No estimate mapped.*

### pred_score_never_c1_c2 — In prediction, C1 versus C2 on pred_score, for Never coded

*No estimate mapped.*

### pred_score_basic_t1_c2 — In prediction, T1 versus C2 on pred_score, for Basic coding

*No estimate mapped.*

### pred_score_basic_c1_c2 — In prediction, C1 versus C2 on pred_score, for Basic coding

*No estimate mapped.*

### pred_score_competent_t1_c2 — In prediction, T1 versus C2 on pred_score, for Competent coder

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_competent_t1_c2_text | main | text | Difference compared to data scientists |  |  |  |  |  |  |  | 20 | -0.2 | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “remained 20 percentage points away from the data scientists’ benchmark” |  |

*Why pred_score_competent_t1_c2_text is the main estimate:* Only printed estimate for this subgroup comparison

### pred_score_lack_know_t1_c1 — In prediction, T1 versus C1 on pred_score, for Lack of knowledge of GPT's strengths

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_lack_know_t1_c1_tabB12 | main | Table B12, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | Subgroup main effect for lacking knowledge |  | -0.43 |  |  |  |  | 298 | 0.128*** | 0.128 | mean_difference | score | 0.047 |  |  |  |  |  | p. 30 ✓ “GenAI Treatment Assigned (Trt) \| 0.503 ∗∗∗ \| 0.183∗∗∗ \| 0.128∗∗∗ \|” |  |

*Why pred_score_lack_know_t1_c1_tabB12 is the main estimate:* Only table for this interaction

### pred_score_know_vs_lack_t1_c1 — In prediction, T1 versus C1 on pred_score, for Knowledge of GPT's strengths vs lack thereof

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_know_vs_lack_t1_c1_tabB12 | main | Table B12, col Prediction Task Score (3), row Knowledge of GPT’s strengths x Trt | Interaction with knowledge |  | -0.43 |  |  |  |  | 298 | 0.195** | 0.195 | interaction | score | 0.098 |  |  |  |  |  | p. 30 ✓ “Knowledge of GPT’s strengths x Trt \| −0.062 \| 0.080 \| 0.195 ∗∗ \|” |  |

*Why pred_score_know_vs_lack_t1_c1_tabB12 is the main estimate:* Only estimate for this interaction

### pred_score_not_overconf_t1_c1 — In prediction, T1 versus C1 on pred_score, for Not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_not_overconf_t1_c1_tabB13 | main | Table B13, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | Subgroup main effect for not overconfident |  | -0.43 |  |  |  |  | 298 | 0.214*** | 0.214 | mean_difference | score | 0.061 |  |  |  |  |  | p. 31 ✓ “GenAI Treatment Assigned (Trt) \| 0.512 ∗∗∗ \| 0.250∗∗∗ \| 0.214∗∗∗ \|” |  |

*Why pred_score_not_overconf_t1_c1_tabB13 is the main estimate:* Only table for this interaction

### pred_score_overconf_vs_not_t1_c1 — In prediction, T1 versus C1 on pred_score, for Overconfident vs not overconfident

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_overconf_vs_not_t1_c1_tabB13 | main | Table B13, col Prediction Task Score (3), row Overconfident x Trt | Interaction with overconfidence |  | -0.43 |  |  |  |  | 298 | -0.087 | -0.087 | interaction | score | 0.083 |  |  |  |  |  | p. 31 ✓ “Overconfident x Trt \| −0.046 \| −0.094∗ \| −0.087 \|” |  |

*Why pred_score_overconf_vs_not_t1_c1_tabB13 is the main estimate:* Only estimate for this interaction

### pred_score_no_quant_t1_c1 — In prediction, T1 versus C1 on pred_score, for No Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_no_quant_t1_c1_tabB14 | main | Table B14, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) | Subgroup main effect for no quant degree |  | -0.43 |  |  |  |  | 298 | 0.193*** | 0.193 | mean_difference | score | 0.049 |  |  |  |  |  | p. 32 ✓ “GenAI Treatment Assigned (Trt) \| 0.468 ∗∗∗ \| 0.184∗∗∗ \| 0.193∗∗∗ \|” |  |

*Why pred_score_no_quant_t1_c1_tabB14 is the main estimate:* Only table for this interaction

### pred_score_quant_vs_no_t1_c1 — In prediction, T1 versus C1 on pred_score, for Quant Degree vs no Quant Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_score_quant_vs_no_t1_c1_tabB14 | main | Table B14, col Prediction Task Score (3), row Quant Degree x Trt | Interaction with quant degree |  | -0.43 |  |  |  |  | 298 | -0.070 | -0.07 | interaction | score | 0.093 |  |  |  |  |  | p. 32 ✓ “Quant Degree x Trt \| 0.090 \| 0.089 \| −0.070 \|” |  |

*Why pred_score_quant_vs_no_t1_c1_tabB14 is the main estimate:* Only estimate for this interaction

### coding_submitted_t1_c1 — In coding, T1 versus C1 on coding_submitted, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_submitted_t1_c1_tabB4 | main | Table B4, col Coding Submitted (3), row GenAI Treatment Assigned (Trt) | No controls |  | 0.78 |  |  |  |  | 369 | 0.069* | 0.069 | mean_difference | probability | 0.04 |  |  |  |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.062 ∗ \| 0.018 \| 0.069 ∗ \|” |  |

*Why coding_submitted_t1_c1_tabB4 is the main estimate:* Explicit probability difference estimate

### stats_submitted_t1_c1 — In statistics, T1 versus C1 on stats_submitted, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_submitted_t1_c1_tabB4 | main | Table B4, col Stats Submitted (1), row GenAI Treatment Assigned (Trt) | No controls |  | 0.85 |  |  |  |  | 369 | 0.062* | 0.062 | mean_difference | probability | 0.033 |  |  |  |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.062 ∗ \| 0.018 \| 0.069 ∗ \|” |  |

*Why stats_submitted_t1_c1_tabB4 is the main estimate:* Explicit probability difference estimate

### pred_submitted_t1_c1 — In prediction, T1 versus C1 on pred_submitted, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_submitted_t1_c1_tabB4 | main | Table B4, col Prediction Submitted (2), row GenAI Treatment Assigned (Trt) | No controls |  | 0.87 |  |  |  |  | 364 | 0.018 | 0.018 | mean_difference | probability | 0.035 |  |  |  |  |  | p. 23 ✓ “GenAI Treatment Assigned (Trt) \| 0.062 ∗ \| 0.018 \| 0.069 ∗ \|” |  |

*Why pred_submitted_t1_c1_tabB4 is the main estimate:* Explicit probability difference estimate

### task_submitted_t1_c1 — In pooled_tasks, T1 versus C1 on task_submitted, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| task_submitted_t1_c1_tabB5_c1 | main | Table B5, col Task 1 Submitted (1), row GenAI Treatment Assigned (Trt) | Submission of first assigned task |  | 0.88 |  |  |  |  | 573 | 0.026 | 0.026 | mean_difference | probability | 0.026 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) \| 0.026 \| 0.043 \|” |  |
| task_submitted_t1_c1_tabB5_c2 | supporting | Table B5, col Task 2 Submitted (2), row GenAI Treatment Assigned (Trt) | Submission of second assigned task |  | 0.83 |  |  |  |  | 573 | 0.043 | 0.043 | mean_difference | probability | 0.03 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) \| 0.026 \| 0.043 \|” |  |

*Why task_submitted_t1_c1_tabB5_c1 is the main estimate:* First column of specific table for this estimand

### coding_mins_t1_c1 — In coding, T1 versus C1 on coding_mins, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_mins_t1_c1_tabB6 | main | Table B6, col Mins on Coding (3), row GenAI Treatment Assigned (Trt) | No controls |  | 78.48 |  |  |  |  | 303 | -8.884*** | -8.884 | mean_difference | minutes | 2.521 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) \| 2.312 \| −14.450∗∗∗ \| −8.884∗∗∗ \|” |  |

*Why coding_mins_t1_c1_tabB6 is the main estimate:* Only estimate for this outcome

### stats_mins_t1_c1 — In statistics, T1 versus C1 on stats_mins, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_mins_t1_c1_tabB6 | main | Table B6, col Mins on Stats (1), row GenAI Treatment Assigned (Trt) | No controls |  | 63.34 |  |  |  |  | 327 | 2.312 | 2.312 | mean_difference | minutes | 2.407 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) \| 2.312 \| −14.450∗∗∗ \| −8.884∗∗∗ \|” |  |

*Why stats_mins_t1_c1_tabB6 is the main estimate:* Only estimate for this outcome

### pred_mins_t1_c1 — In prediction, T1 versus C1 on pred_mins, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_mins_t1_c1_tabB6 | main | Table B6, col Mins on Prediction (2), row GenAI Treatment Assigned (Trt) | No controls |  | 68.48 |  |  |  |  | 318 | -14.450*** | -14.45 | mean_difference | minutes | 2.946 |  |  |  |  |  | p. 24 ✓ “GenAI Treatment Assigned (Trt) \| 2.312 \| −14.450∗∗∗ \| −8.884∗∗∗ \|” |  |

*Why pred_mins_t1_c1_tabB6 is the main estimate:* Only estimate for this outcome

### coding_cleaning_t1_c1 — In coding, T1 versus C1 on coding_cleaning, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_cleaning_t1_c1_tabB19 | main | Table B19, col Data Cleaning (1), row GenAI Treatment Assigned (Trt) | With basic controls |  | -0.26 |  |  |  |  | 300 | 0.204*** | 0.204 | mean_difference | score | 0.032 |  |  |  |  |  | p. 37 ✓ “GenAI Treatment Assigned (Trt) \| 0.204 ∗∗∗ \| 0.440∗∗∗ \| 0.738∗∗∗ \|” |  |

*Why coding_cleaning_t1_c1_tabB19 is the main estimate:* Only tabular estimate for this outcome

### coding_cleaning_t1_c2 — In coding, T1 versus C2 on coding_cleaning, for full sample

*No estimate mapped.*

### coding_cleaning_c1_c2 — In coding, C1 versus C2 on coding_cleaning, for full sample

*No estimate mapped.*

### coding_correct_t1_c1 — In coding, T1 versus C1 on coding_correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_correct_t1_c1_tabB19 | main | Table B19, col Data Correct (2), row GenAI Treatment Assigned (Trt) | With basic controls |  | -0.64 |  |  |  |  | 300 | 0.440*** | 0.44 | mean_difference | score | 0.059 |  |  |  |  |  | p. 37 ✓ “GenAI Treatment Assigned (Trt) \| 0.204 ∗∗∗ \| 0.440∗∗∗ \| 0.738∗∗∗ \|” |  |

*Why coding_correct_t1_c1_tabB19 is the main estimate:* Only tabular estimate for this outcome

### coding_correct_t1_c2 — In coding, T1 versus C2 on coding_correct, for full sample

*No estimate mapped.*

### coding_correct_c1_c2 — In coding, C1 versus C2 on coding_correct, for full sample

*No estimate mapped.*

### coding_merge_t1_c1 — In coding, T1 versus C1 on coding_merge, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coding_merge_t1_c1_tabB19 | main | Table B19, col Merge & Filter (3), row GenAI Treatment Assigned (Trt) | With basic controls |  | -0.82 |  |  |  |  | 300 | 0.738*** | 0.738 | mean_difference | score | 0.061 |  |  |  |  |  | p. 37 ✓ “GenAI Treatment Assigned (Trt) \| 0.204 ∗∗∗ \| 0.440∗∗∗ \| 0.738∗∗∗ \|” |  |

*Why coding_merge_t1_c1_tabB19 is the main estimate:* Only tabular estimate for this outcome

### coding_merge_t1_c2 — In coding, T1 versus C2 on coding_merge, for full sample

*No estimate mapped.*

### coding_merge_c1_c2 — In coding, C1 versus C2 on coding_merge, for full sample

*No estimate mapped.*

### stats_identifying_t1_c1 — In statistics, T1 versus C1 on stats_identifying, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_identifying_t1_c1_tabB20 | main | Table B20, col Identifying Errors (1), row GenAI Treatment Assigned (Trt) | With basic controls |  | -0.42 |  |  |  |  | 333 | 0.389*** | 0.389 | mean_difference | score | 0.08 |  |  |  |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) \| 0.389 ∗∗∗ \| 0.187∗∗∗ \| 0.068∗∗ \|” |  |

*Why stats_identifying_t1_c1_tabB20 is the main estimate:* Only tabular estimate for this outcome

### stats_identifying_t1_c2 — In statistics, T1 versus C2 on stats_identifying, for full sample

*No estimate mapped.*

### stats_identifying_c1_c2 — In statistics, C1 versus C2 on stats_identifying, for full sample

*No estimate mapped.*

### stats_visual_t1_c1 — In statistics, T1 versus C1 on stats_visual, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_visual_t1_c1_tabB20 | main | Table B20, col Visual ML Questions (2), row GenAI Treatment Assigned (Trt) | With basic controls |  | -0.38 |  |  |  |  | 329 | 0.187*** | 0.187 | mean_difference | score | 0.029 |  |  |  |  |  | p. 39 ✓ “GenAI Treatment Assigned (Trt) \| 0.389 ∗∗∗ \| 0.187∗∗∗ \| 0.068∗∗ \|” |  |

*Why stats_visual_t1_c1_tabB20 is the main estimate:* Only tabular estimate for this outcome

### stats_visual_t1_c2 — In statistics, T1 versus C2 on stats_visual, for full sample

*No estimate mapped.*

### stats_visual_c1_c2 — In statistics, C1 versus C2 on stats_visual, for full sample

*No estimate mapped.*

### stats_prob_t1_c1 — In statistics, T1 versus C1 on stats_prob, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stats_prob_t1_c1_tabB20 | main | Table B20, col Probability Questions (3), row GenAI Treatment Assigned (Trt) | OLS regression with controls for gender, location, native english status, and low tenure |  | -0.22 |  |  |  |  | 329 | 0.068∗∗ | 0.068 | regression_coefficient | score | 0.032 |  |  |  |  |  | p. 39 ✓ “0.068∗∗” |  |

*Why stats_prob_t1_c1_tabB20 is the main estimate:* This is the only estimate of this effect in the text or tables.

### stats_prob_t1_c2 — In statistics, T1 versus C2 on stats_prob, for full sample

*No estimate mapped.*

### stats_prob_c1_c2 — In statistics, C1 versus C2 on stats_prob, for full sample

*No estimate mapped.*

### pred_process_t1_c1 — In prediction, T1 versus C1 on pred_process, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pred_process_t1_c1_tabB21 | main | Table B21, col Process Score (2), row GenAI Treatment Assigned (Trt) | OLS regression with controls for gender, location, native english status, and low tenure |  | -0.38 |  |  |  |  | 281 | 0.127∗∗∗ | 0.127 | regression_coefficient | score | 0.045 |  |  |  |  |  | p. 39 ✓ “0.127∗∗∗” |  |

*Why pred_process_t1_c1_tabB21 is the main estimate:* This is the only estimate of this effect in the text or tables.

### pred_process_t1_c2 — In prediction, T1 versus C2 on pred_process, for full sample

*No estimate mapped.*

### pred_process_c1_c2 — In prediction, C1 versus C2 on pred_process, for full sample

*No estimate mapped.*

### Estimands without a number

- coding_score_basic_t1_c1: Effect for Basic coding is plotted in Figure 2 but no numbers are printed in the figure or tables.
- coding_score_competent_t1_c1: Effect for Competent coder is plotted in Figure 2 but no exact numbers are printed.
- coding_score_never_t1_c2: Compared to data scientists in Figure 2 without printed numbers.
- coding_score_never_c1_c2: Compared to data scientists in Figure 2 without printed numbers.
- coding_score_basic_t1_c2: Compared to data scientists in Figure 2 without printed numbers.
- coding_score_basic_c1_c2: Compared to data scientists in Figure 2 without printed numbers.
- stats_score_basic_t1_c1: Effect for Basic coding is plotted in Figure 2 but no numbers are printed.
- stats_score_competent_t1_c1: Effect for Competent coder is plotted in Figure 2 but no numbers are printed.
- stats_score_never_t1_c2: Compared to data scientists in Figure 2 without printed numbers.
- stats_score_never_c1_c2: Compared to data scientists in Figure 2 without printed numbers.
- stats_score_basic_t1_c2: Compared to data scientists in Figure 2 without printed numbers.
- stats_score_basic_c1_c2: Compared to data scientists in Figure 2 without printed numbers.
- pred_score_basic_t1_c1: Plotted in Figure 2 without numbers printed.
- pred_score_never_t1_c2: Plotted in Figure 2 without numbers printed.
- pred_score_never_c1_c2: Plotted in Figure 2 without numbers printed.
- pred_score_basic_t1_c2: Plotted in Figure 2 without numbers printed.
- pred_score_basic_c1_c2: Plotted in Figure 2 without numbers printed.
- coding_cleaning_t1_c2: Plotted in Figure B3 without numbers printed.
- coding_cleaning_c1_c2: Plotted in Figure B3 without numbers printed.
- coding_correct_t1_c2: Plotted in Figure B3 without numbers printed.
- coding_correct_c1_c2: Plotted in Figure B3 without numbers printed.
- coding_merge_t1_c2: Plotted in Figure B3 without numbers printed.
- coding_merge_c1_c2: Plotted in Figure B3 without numbers printed.
- stats_identifying_t1_c2: Plotted in Figure B4 without numbers printed.
- stats_identifying_c1_c2: Plotted in Figure B4 without numbers printed.
- stats_visual_t1_c2: Plotted in Figure B4 without numbers printed.
- stats_visual_c1_c2: Figure B4 plots this comparison but prints no numbers for it, and no table reports it.
- stats_prob_t1_c2: Figure B4 plots this comparison but prints no numbers for it, and no table reports it.
- stats_prob_c1_c2: Figure B4 plots this comparison but prints no numbers for it, and no table reports it.
- pred_process_t1_c2: Figure B5 plots this comparison but prints no numbers for it, and no table reports it.
- pred_process_c1_c2: Figure B5 plots this comparison but prints no numbers for it, and no table reports it.

### Effect estimates in the exhibits that belong to no estimand

- Table B11, rows Coding basics, Competent coder: Observational association of prior coding knowledge with performance
- Table B12, row Knowledge of GPT's strengths: Observational association of GPT knowledge with performance
- Table B13, row Overconfident: Observational association of overconfidence with performance
- Table B14, row Quant Degree: Observational association of having a quantitative degree with performance
- Table B16, rows with covariates: Observational associations of covariates with coding performance
- Table B17, rows with covariates: Observational associations of covariates with statistics performance
- Table B18, rows with covariates: Observational associations of covariates with prediction performance

*Pass c was asked in 3 request(s) of 40, 40, 7 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 3 |
| period_end_year | 2024 (p. 4 ✓) |
| period_end_month | 4 |
| sample_size | 487 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["other"] [proposed: reskilling] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Coding task" |
| task_label | "programming" (p. 4 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow and Khan Academy" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT’s latest model, GPT-4, encouraged to be used while solving tasks" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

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
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "completion of the experimental tasks independently without generative AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Statistical understanding task" |
| task_label | "analytical_problem_solving" (p. 16 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow and Khan Academy" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT’s latest model, GPT-4, encouraged to be used while solving tasks" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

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
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "completion of the experimental tasks independently without generative AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Prediction task" |
| task_label | "data_analysis" (p. 5 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow and Khan Academy" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT’s latest model, GPT-4, encouraged to be used while solving tasks" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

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
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 44 (p. 4 ✓) |
| arm_description | "completion of the experimental tasks independently without generative AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Pooled tasks" |
| task_label | null (p. 6 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | null (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "training on leveraging Google and commonly used websites such as Stack Overflow and Khan Academy" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "consultants at the BCG, a global management consulting firm" (p. 2 ✓) |
| sample_population_type | "professionals_out_of_domain" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 493 (p. 6 ✓) |
| arm_description | "access to and training in ChatGPT’s latest model, GPT-4, encouraged to be used while solving tasks" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

4 task(s), 11 arm(s), 139 result row(s) (51 reference-arm rows, 107 marked main). Quotes found: 386/388.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | performance score on the coding task | full sample |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B3, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | performance score on the coding task | full sample |  | main | ✓ |  |  |  | 0.490 *** | 0.036 | *** | Table B3, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | performance score on the coding task | full sample |  | supporting |  |  |  |  | 0.490 *** | 0.038 | *** | Table B16, col (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | performance score on the coding task | full sample |  | robustness |  |  |  |  | 0.491*** | 0.038 | *** | Table B16, col (2), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | performance score on the coding task | full sample |  | robustness |  |  |  |  | 0.487*** | 0.038 | *** | Table B16, col (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | performance score on the coding task | full sample |  | robustness |  |  |  |  | 0.471*** | 0.052 | *** | Table B15, col Lee Lower Bound, row Coding Task Score |
| T1 | T1 | C | performance score on the coding task | full sample |  | robustness |  |  |  |  | 0.556*** | 0.054 | *** | Table B15, col Lee Upper Bound, row Coding Task Score |
| T1 | C2 |  | performance score on the coding task | full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C2 | performance score on the coding task | full sample |  | main | ✓ |  |  |  | -0.140* | 0.0833 | * | Table B9, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | C | C2 | performance score on the coding task | full sample |  | main | ✓ |  |  |  | -0.629*** | 0.0809 | *** | Table B9, col Coding Task Score (1), row Control Assigned |
| T1 | C |  | performance score on the coding task | Never coded |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B11, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | performance score on the coding task | Never coded |  | main | ✓ |  |  |  | 0.547 *** | 0.052 | *** | Table B11, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | performance score on the coding task | Never coded |  | robustness |  |  |  |  | 0.559*** | 0.069 | *** | Table B16, col (4), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | performance score on the coding task | Never coded |  | robustness |  |  |  |  | 0.564*** | 0.069 | *** | Table B16, col (5), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | performance score on the coding task | Basic coding vs Never coded |  | reference | ✓ |  |  |  |  |  |  | Table B11, col Coding Task Score (1), row Coding basics x Trt |
| T1 | T1 | C | performance score on the coding task | Basic coding vs Never coded |  | main | ✓ |  |  |  | -0.131 | 0.08 |  | Table B11, col Coding Task Score (1), row Coding basics x Trt |
| T1 | T1 | C | performance score on the coding task | Basic coding vs Never coded |  | robustness |  |  |  |  | -0.162* | 0.094 | * | Table B16, col (4), row Coding basics x Trt |
| T1 | T1 | C | performance score on the coding task | Basic coding vs Never coded |  | robustness |  |  |  |  | -0.160* | 0.095 | * | Table B16, col (5), row Coding basics x Trt |
| T1 | C |  | performance score on the coding task | Competent coder vs Never coded |  | reference | ✓ |  |  |  |  |  |  | Table B11, col Coding Task Score (1), row Competent coder x Trt |
| T1 | T1 | C | performance score on the coding task | Competent coder vs Never coded |  | main | ✓ |  |  |  | -0.038 | 0.085 |  | Table B11, col Coding Task Score (1), row Competent coder x Trt |
| T1 | T1 | C | performance score on the coding task | Competent coder vs Never coded |  | robustness |  |  |  |  | -0.042 | 0.094 |  | Table B16, col (4), row Competent coder x Trt |
| T1 | T1 | C | performance score on the coding task | Competent coder vs Never coded |  | robustness |  |  |  |  | -0.056 | 0.094 |  | Table B16, col (5), row Competent coder x Trt |
| T1 | C2 |  | performance score on the coding task | Competent coder |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | performance score on the coding task | Competent coder |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C | C2 | performance score on the coding task | Competent coder |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C |  | performance score on the coding task | Lack of knowledge of GPT's strengths |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B12, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | performance score on the coding task | Lack of knowledge of GPT's strengths |  | main | ✓ |  |  |  | 0.503 *** | 0.041 | *** | Table B12, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | performance score on the coding task | Knowledge of GPT's strengths vs lack thereof |  | reference | ✓ |  |  |  |  |  |  | Table B12, col Coding Task Score (1), row Knowledge of GPT’s strengths x Trt |
| T1 | T1 | C | performance score on the coding task | Knowledge of GPT's strengths vs lack thereof |  | main | ✓ |  |  |  | -0.062 | 0.088 |  | Table B12, col Coding Task Score (1), row Knowledge of GPT’s strengths x Trt |
| T1 | C |  | performance score on the coding task | Not overconfident |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B13, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | performance score on the coding task | Not overconfident |  | main | ✓ |  |  |  | 0.512 *** | 0.048 | *** | Table B13, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | performance score on the coding task | Overconfident vs not overconfident |  | reference | ✓ |  |  |  |  |  |  | Table B13, col Coding Task Score (1), row Overconfident x Trt |
| T1 | T1 | C | performance score on the coding task | Overconfident vs not overconfident |  | main | ✓ |  |  |  | -0.046 | 0.072 |  | Table B13, col Coding Task Score (1), row Overconfident x Trt |
| T1 | C |  | performance score on the coding task | No Quant Degree |  | reference | ✓ |  | -0.63 |  |  |  |  | Table B14, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | performance score on the coding task | No Quant Degree |  | main | ✓ |  |  |  | 0.468 *** | 0.041 | *** | Table B14, col Coding Task Score (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | performance score on the coding task | Quant Degree vs no Quant Degree |  | reference | ✓ |  |  |  |  |  |  | Table B14, col Coding Task Score (1), row Quant Degree x Trt |
| T1 | T1 | C | performance score on the coding task | Quant Degree vs no Quant Degree |  | main | ✓ |  |  |  | 0.090 | 0.081 |  | Table B14, col Coding Task Score (1), row Quant Degree x Trt |
| T1 | C |  | whether or not they submit any answer on the coding task | full sample |  | reference | ✓ |  | 0.78 |  |  |  |  | Table B4, col Coding Submitted (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | whether or not they submit any answer on the coding task | full sample |  | main | ✓ |  |  |  | 0.069* | 0.04 |  | Table B4, col Coding Submitted (3), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | minutes spent on the coding task | full sample |  | reference | ✓ |  | 78.48 |  |  |  |  | Table B6, col Mins on Coding (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | minutes spent on the coding task | full sample |  | main | ✓ |  |  |  | -8.884*** | 2.521 |  | Table B6, col Mins on Coding (3), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | data cleaning grade | full sample |  | reference | ✓ |  | -0.26 |  |  |  |  | Table B19, col Data Cleaning (1), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | data cleaning grade | full sample |  | main | ✓ |  |  |  | 0.204*** | 0.032 |  | Table B19, col Data Cleaning (1), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | data correction grade | full sample |  | reference | ✓ |  | -0.64 |  |  |  |  | Table B19, col Data Correct (2), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | data correction grade | full sample |  | main | ✓ |  |  |  | 0.440*** | 0.059 |  | Table B19, col Data Correct (2), row GenAI Treatment Assigned (Trt) |
| T1 | C |  | merging and filtering grade | full sample |  | reference | ✓ |  | -0.82 |  |  |  |  | Table B19, col Merge & Filter (3), row GenAI Treatment Assigned (Trt) |
| T1 | T1 | C | merging and filtering grade | full sample |  | main | ✓ |  |  |  | 0.738*** | 0.061 |  | Table B19, col Merge & Filter (3), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | performance score on the statistics task | full sample |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B3, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | performance score on the statistics task | full sample |  | main | ✓ |  |  |  | 0.201*** | 0.026 | *** | Table B3, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | performance score on the statistics task | full sample |  | supporting |  |  |  |  | 0.201 *** | 0.026 | *** | Table B17, col (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | performance score on the statistics task | full sample |  | robustness |  |  |  |  | 0.201*** | 0.026 | *** | Table B17, col (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | performance score on the statistics task | full sample |  | robustness |  |  |  |  | 0.206*** | 0.026 | *** | Table B17, col (3), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | performance score on the statistics task | full sample |  | robustness |  |  |  |  | 0.194** | 0.043 | ** | Table B15, col Lee Lower Bound, row Statistics Task Score |
| T2 | T1 | C | performance score on the statistics task | full sample |  | robustness |  |  |  |  | 0.201*** | 0.043 | *** | Table B15, col Lee Upper Bound, row Statistics Task Score |
| T2 | C2 |  | performance score on the statistics task | full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C2 | performance score on the statistics task | full sample |  | main | ✓ |  |  |  | -0.123*** | 0.0439 | *** | Table B9, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | C | C2 | performance score on the statistics task | full sample |  | main | ✓ |  |  |  | -0.323*** | 0.0437 | *** | Table B9, col Stats Task Score (2), row Control Assigned |
| T2 | C |  | performance score on the statistics task | Never coded |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B11, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | performance score on the statistics task | Never coded |  | main | ✓ |  |  |  | 0.311*** | 0.048 | *** | Table B11, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | performance score on the statistics task | Never coded |  | robustness |  |  |  |  | 0.308*** | 0.045 | *** | Table B17, col (4), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | performance score on the statistics task | Never coded |  | robustness |  |  |  |  | 0.309*** | 0.045 | *** | Table B17, col (5), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | performance score on the statistics task | Basic coding vs Never coded |  | reference | ✓ |  |  |  |  |  |  | Table B11, col Stats Task Score (2), row Coding basics x Trt |
| T2 | T1 | C | performance score on the statistics task | Basic coding vs Never coded |  | main | ✓ |  |  |  | -0.143** | 0.063 | ** | Table B11, col Stats Task Score (2), row Coding basics x Trt |
| T2 | T1 | C | performance score on the statistics task | Basic coding vs Never coded |  | robustness |  |  |  |  | -0.137** | 0.063 | ** | Table B17, col (4), row Coding basics x Trt |
| T2 | T1 | C | performance score on the statistics task | Basic coding vs Never coded |  | robustness |  |  |  |  | -0.130** | 0.063 | ** | Table B17, col (5), row Coding basics x Trt |
| T2 | C |  | performance score on the statistics task | Competent coder vs Never coded |  | reference | ✓ |  |  |  |  |  |  | Table B11, col Stats Task Score (2), row Competent coder x Trt |
| T2 | T1 | C | performance score on the statistics task | Competent coder vs Never coded |  | main | ✓ |  |  |  | -0.154** | 0.062 | ** | Table B11, col Stats Task Score (2), row Competent coder x Trt |
| T2 | T1 | C | performance score on the statistics task | Competent coder vs Never coded |  | robustness |  |  |  |  | -0.147** | 0.061 | ** | Table B17, col (4), row Competent coder x Trt |
| T2 | T1 | C | performance score on the statistics task | Competent coder vs Never coded |  | robustness |  |  |  |  | -0.153** | 0.062 | ** | Table B17, col (5), row Competent coder x Trt |
| T2 | C2 |  | performance score on the statistics task | Competent coder |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C2 | performance score on the statistics task | Competent coder |  | main | ✓ |  |  |  |  |  |  | text |
| T2 | C | C2 | performance score on the statistics task | Competent coder |  | main | ✓ |  |  |  |  |  |  | text |
| T2 | C |  | performance score on the statistics task | Lack of knowledge of GPT's strengths |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B12, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | performance score on the statistics task | Lack of knowledge of GPT's strengths |  | main | ✓ |  |  |  | 0.183*** | 0.03 | *** | Table B12, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | performance score on the statistics task | Knowledge of GPT's strengths vs lack thereof |  | reference | ✓ |  |  |  |  |  |  | Table B12, col Stats Task Score (2), row Knowledge of GPT’s strengths x Trt |
| T2 | T1 | C | performance score on the statistics task | Knowledge of GPT's strengths vs lack thereof |  | main | ✓ |  |  |  | 0.080 | 0.063 |  | Table B12, col Stats Task Score (2), row Knowledge of GPT’s strengths x Trt |
| T2 | C |  | performance score on the statistics task | Not overconfident |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B13, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | performance score on the statistics task | Not overconfident |  | main | ✓ |  |  |  | 0.250*** | 0.038 | *** | Table B13, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | performance score on the statistics task | Overconfident vs not overconfident |  | reference | ✓ |  |  |  |  |  |  | Table B13, col Stats Task Score (2), row Overconfident x Trt |
| T2 | T1 | C | performance score on the statistics task | Overconfident vs not overconfident |  | main | ✓ |  |  |  | -0.094* | 0.052 | * | Table B13, col Stats Task Score (2), row Overconfident x Trt |
| T2 | C |  | performance score on the statistics task | No Quant Degree |  | reference | ✓ |  | -0.32 |  |  |  |  | Table B14, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | performance score on the statistics task | No Quant Degree |  | main | ✓ |  |  |  | 0.184*** | 0.03 | *** | Table B14, col Stats Task Score (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | performance score on the statistics task | Quant Degree vs no Quant Degree |  | reference | ✓ |  |  |  |  |  |  | Table B14, col Stats Task Score (2), row Quant Degree x Trt |
| T2 | T1 | C | performance score on the statistics task | Quant Degree vs no Quant Degree |  | main | ✓ |  |  |  | 0.089 | 0.057 |  | Table B14, col Stats Task Score (2), row Quant Degree x Trt |
| T2 | C |  | whether or not they submit any answer on the statistics task | full sample |  | reference | ✓ |  | 0.85 |  |  |  |  | Table B4, col Stats Submitted (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | whether or not they submit any answer on the statistics task | full sample |  | main | ✓ |  |  |  | 0.062* | 0.033 |  | Table B4, col Stats Submitted (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | minutes spent on the statistics task | full sample |  | reference | ✓ |  | 63.34 |  |  |  |  | Table B6, col Mins on Stats (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | minutes spent on the statistics task | full sample |  | main | ✓ |  |  |  | 2.312 | 2.407 |  | Table B6, col Mins on Stats (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | identifying errors grade | full sample |  | reference | ✓ |  | -0.42 |  |  |  |  | Table B20, col Identifying Errors (1), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | identifying errors grade | full sample |  | main | ✓ |  |  |  | 0.389*** | 0.08 |  | Table B20, col Identifying Errors (1), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | visual ML questions grade | full sample |  | reference | ✓ |  | -0.38 |  |  |  |  | Table B20, col Visual ML Questions (2), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | visual ML questions grade | full sample |  | main | ✓ |  |  |  | 0.187*** | 0.029 |  | Table B20, col Visual ML Questions (2), row GenAI Treatment Assigned (Trt) |
| T2 | C |  | probability questions grade | full sample |  | reference | ✓ |  | -0.22 |  |  |  |  | Table B20, col Probability Questions (3), row GenAI Treatment Assigned (Trt) |
| T2 | T1 | C | probability questions grade | full sample |  | main | ✓ |  |  |  | 0.068∗∗ | 0.032 |  | Table B20, col Probability Questions (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | performance score on the prediction task | full sample |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B3, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | performance score on the prediction task | full sample |  | main | ✓ |  |  |  | 0.172*** | 0.042 |  | Table B3, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | performance score on the prediction task | full sample |  | supporting |  |  |  |  | 0.172*** | 0.041 |  | Table B18, col Mean Absolute Error (1), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | performance score on the prediction task | full sample |  | supporting |  |  |  |  | 0.182*** | 0.041 |  | Table B18, col (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | performance score on the prediction task | full sample |  | supporting |  |  |  |  | 0.168*** | 0.042 |  | Table B18, col (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | performance score on the prediction task | full sample |  | robustness |  |  |  |  | 0.182*** | 0.041 |  | Table B15, col Treatment effect, row Prediction Task Score |
| T3 | T1 | C | performance score on the prediction task | full sample |  | robustness |  |  |  |  | 0.182*** | 0.041 |  | Table B21, col Mean Absolute Error (1), row GenAI Treatment Assigned (Trt) |
| T3 | C2 |  | performance score on the prediction task | full sample |  | reference | ✓ |  | 0 |  |  |  |  | Table B9, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C2 | performance score on the prediction task | full sample |  | main | ✓ |  |  |  | 0.260*** | 0.0238 |  | Table B9, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C | C2 | performance score on the prediction task | full sample |  | main | ✓ |  |  |  | 0.432*** | 0.0345 |  | Table B9, col Prediction Task Score (3), row Control Assigned |
| T3 | C |  | performance score on the prediction task | Never coded |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B11, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | performance score on the prediction task | Never coded |  | main | ✓ |  |  |  | 0.091 | 0.087 |  | Table B11, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | performance score on the prediction task | Competent coder |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C | performance score on the prediction task | Competent coder |  | main | ✓ |  |  |  | 27 |  |  | text |
| T3 | C |  | performance score on the prediction task | Basic coding vs Never coded |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B11, col Prediction Task Score (3), row Coding basics x Trt |
| T3 | T1 | C | performance score on the prediction task | Basic coding vs Never coded |  | main | ✓ |  |  |  | 0.052 | 0.109 |  | Table B11, col Prediction Task Score (3), row Coding basics x Trt |
| T3 | T1 | C | performance score on the prediction task | Basic coding vs Never coded |  | supporting |  |  |  |  | 0.051 | 0.101 |  | Table B18, col (4), row Coding basics x Trt |
| T3 | T1 | C | performance score on the prediction task | Basic coding vs Never coded |  | supporting |  |  |  |  | 0.058 | 0.101 |  | Table B18, col (5), row Coding basics x Trt |
| T3 | C |  | performance score on the prediction task | Competent coder vs Never coded |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B11, col Prediction Task Score (3), row Competent coder x Trt |
| T3 | T1 | C | performance score on the prediction task | Competent coder vs Never coded |  | main | ✓ |  |  |  | 0.175 | 0.112 |  | Table B11, col Prediction Task Score (3), row Competent coder x Trt |
| T3 | T1 | C | performance score on the prediction task | Competent coder vs Never coded |  | supporting |  |  |  |  | 0.173 | 0.107 |  | Table B18, col (4), row Competent coder x Trt |
| T3 | T1 | C | performance score on the prediction task | Competent coder vs Never coded |  | supporting |  |  |  |  | 0.176* | 0.107 |  | Table B18, col (5), row Competent coder x Trt |
| T3 | C2 |  | performance score on the prediction task | Competent coder |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C2 | performance score on the prediction task | Competent coder |  | main | ✓ |  |  |  | 20 |  |  | text |
| T3 | C |  | performance score on the prediction task | Lack of knowledge of GPT's strengths |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B12, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | performance score on the prediction task | Lack of knowledge of GPT's strengths |  | main | ✓ |  |  |  | 0.128*** | 0.047 |  | Table B12, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | performance score on the prediction task | Knowledge of GPT's strengths vs lack thereof |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B12, col Prediction Task Score (3), row Knowledge of GPT’s strengths x Trt |
| T3 | T1 | C | performance score on the prediction task | Knowledge of GPT's strengths vs lack thereof |  | main | ✓ |  |  |  | 0.195** | 0.098 |  | Table B12, col Prediction Task Score (3), row Knowledge of GPT’s strengths x Trt |
| T3 | C |  | performance score on the prediction task | Not overconfident |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B13, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | performance score on the prediction task | Not overconfident |  | main | ✓ |  |  |  | 0.214*** | 0.061 |  | Table B13, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | performance score on the prediction task | Overconfident vs not overconfident |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B13, col Prediction Task Score (3), row Overconfident x Trt |
| T3 | T1 | C | performance score on the prediction task | Overconfident vs not overconfident |  | main | ✓ |  |  |  | -0.087 | 0.083 |  | Table B13, col Prediction Task Score (3), row Overconfident x Trt |
| T3 | C |  | performance score on the prediction task | No Quant Degree |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B14, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | performance score on the prediction task | No Quant Degree |  | main | ✓ |  |  |  | 0.193*** | 0.049 |  | Table B14, col Prediction Task Score (3), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | performance score on the prediction task | Quant Degree vs no Quant Degree |  | reference | ✓ |  | -0.43 |  |  |  |  | Table B14, col Prediction Task Score (3), row Quant Degree x Trt |
| T3 | T1 | C | performance score on the prediction task | Quant Degree vs no Quant Degree |  | main | ✓ |  |  |  | -0.070 | 0.093 |  | Table B14, col Prediction Task Score (3), row Quant Degree x Trt |
| T3 | C |  | whether or not they submit any answer on the prediction task | full sample |  | reference | ✓ |  | 0.87 |  |  |  |  | Table B4, col Prediction Submitted (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | whether or not they submit any answer on the prediction task | full sample |  | main | ✓ |  |  |  | 0.018 | 0.035 |  | Table B4, col Prediction Submitted (2), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | minutes spent on the prediction task | full sample |  | reference | ✓ |  | 68.48 |  |  |  |  | Table B6, col Mins on Prediction (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | minutes spent on the prediction task | full sample |  | main | ✓ |  |  |  | -14.450*** | 2.946 |  | Table B6, col Mins on Prediction (2), row GenAI Treatment Assigned (Trt) |
| T3 | C |  | prediction process score | full sample |  | reference | ✓ |  | -0.38 |  |  |  |  | Table B21, col Process Score (2), row GenAI Treatment Assigned (Trt) |
| T3 | T1 | C | prediction process score | full sample |  | main | ✓ |  |  |  | 0.127∗∗∗ | 0.045 |  | Table B21, col Process Score (2), row GenAI Treatment Assigned (Trt) |
| T4 | C |  | likelihood of submitting an answer across tasks | full sample |  | reference | ✓ |  | 0.88 |  |  |  |  | Table B5, col Task 1 Submitted (1), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | likelihood of submitting an answer across tasks | full sample |  | main | ✓ |  |  |  | 0.026 | 0.026 |  | Table B5, col Task 1 Submitted (1), row GenAI Treatment Assigned (Trt) |
| T4 | T1 | C | likelihood of submitting an answer across tasks | full sample |  | supporting |  |  |  |  | 0.043 | 0.03 |  | Table B5, col Task 2 Submitted (2), row GenAI Treatment Assigned (Trt) |

### Checks: 44 failing, 347 warnings

- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 4): "Workers were required to write and submit Python code to clean and answer questions about two datasets. These workers we"
- **fail** `tasks[3].resources_context` quote_not_found: quote not found in the PDF text (p. 4): "survey"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 0 does not appear in its quote
- **fail** `tasks[0].results[8].effect:se` number_not_in_quote: se = 0.0833 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = -0.63 does not appear in its quote
- **fail** `tasks[0].results[37].stats:mean` number_not_in_quote: mean = 0.78 does not appear in its quote
- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 78.48 does not appear in its quote
- **fail** `tasks[0].results[41].stats:mean` number_not_in_quote: mean = -0.26 does not appear in its quote
- **fail** `tasks[0].results[43].stats:mean` number_not_in_quote: mean = -0.64 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = -0.82 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[7].stats:mean` number_not_in_quote: mean = 0 does not appear in its quote
- **fail** `tasks[1].results[10].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[25].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[29].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[33].stats:mean` number_not_in_quote: mean = -0.32 does not appear in its quote
- **fail** `tasks[1].results[37].stats:mean` number_not_in_quote: mean = 0.85 does not appear in its quote
- **fail** `tasks[1].results[39].stats:mean` number_not_in_quote: mean = 63.34 does not appear in its quote
- **fail** `tasks[1].results[41].stats:mean` number_not_in_quote: mean = -0.42 does not appear in its quote
- **fail** `tasks[1].results[43].stats:mean` number_not_in_quote: mean = -0.38 does not appear in its quote
- **fail** `tasks[1].results[45].stats:mean` number_not_in_quote: mean = -0.22 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[7].stats:mean` number_not_in_quote: mean = 0 does not appear in its quote
- **fail** `tasks[2].results[10].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[14].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[18].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[24].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[26].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[28].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[30].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[32].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[34].stats:mean` number_not_in_quote: mean = -0.43 does not appear in its quote
- **fail** `tasks[2].results[36].stats:mean` number_not_in_quote: mean = 0.87 does not appear in its quote
- **fail** `tasks[2].results[38].stats:mean` number_not_in_quote: mean = 68.48 does not appear in its quote
- **fail** `tasks[2].results[40].stats:mean` number_not_in_quote: mean = -0.38 does not appear in its quote
- **fail** `tasks[3].results[0].stats:mean` number_not_in_quote: mean = 0.88 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[2].arms` n_arm_exceeds_sample: sum of n_arm 1030 exceeds sample_size 487
- **fail** `tasks[3].arms` n_arm_exceeds_sample: sum of n_arm 986 exceeds sample_size 487
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` n_not_in_quote: n_obs = 331 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 331 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.0809 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.069 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.069 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.094 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.095 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.094 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.094 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.048 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.072 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 369 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 303 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 2.521 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.059 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.061 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 330 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 3 of 3; outcomes 17 of 17
- estimands: 87 in both runs, 0 only here, 0 only in r2
- estimates: 88 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 14/16, arms 84/88
- design cells over 0 runs and the primary: 114 agree, 3 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('other',) by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[3].soc_major_group`: 3 readings, no majority: 15 (1), not_applicable (1), None (1)
- `tasks[3].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[3].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
