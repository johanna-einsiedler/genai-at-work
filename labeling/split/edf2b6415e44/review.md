# Split extraction, a trial — When Advanced AI Isn't Enough: Human Factors as Drivers of Success in Generative AI-Human Collaborations (edf2b6415e44)

Four passes run 2026-11-17 23:46 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 249,310 input and 137,025 output tokens, about $2.14. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment I tasks | Participants completed four professional tasks varying in complexity and creativity requirements, evaluated by human judges. | 130 working professionals from various industries and college students | p. 9 ✗ “These tasks included writing a job search cover letter, creating and rationalizing new product names, formulating resolutions for team conflict scenarios, and designing an AI-integrated college course curriculum.” |
| T2 | Experiment II tasks | Participants completed two tasks involving realistic business problem-solving scenarios, evaluated by human judges. | diverse group of 326 participants to our behavior lab | p. 14 ✗ “The first task presented participants with a scenario involving a public crisis faced by a chain restaurant. The second task demanded the development of a novel marketing campaign for a product” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human (Experiment I) | completing tasks independently | working professionals and students | 152 | p. 45 ✓ “Human (N=152) Mean (SD)” | p. 10 ✓ “In one of these conditions (HWHW), participants started with independent work... The other condition (WHWH) reversed this order” |
| T1 | T1 |  |  | ChatGPT (pooled) | collaborating with generative AI (either ChatGPT 3.5 or 4.0) | working professionals and students | 368 | p. 45 ✓ “ChatGPT4.0 (N=191) ... ChatGPT3.5 (N=177)” | p. 21 ✓ “Table 2 provides a detailed analysis of the effects of generative AI on task performance in Experiment I.” |
| C2 | T1 | yes | other_ai | ChatGPT 3.5 | collaborating with a less advanced AI (ChatGPT 3.5) | working professionals and students | 177 | p. 45 ✓ “ChatGPT3.5 (N=177)” | p. 10 ✓ “collaborating with a less advanced AI (ChatGPT 3.5)” |
| T2 | T1 |  |  | ChatGPT 4.0 | used the advanced AI model, ChatGPT 4.0, to assist them in performing all four tasks | working professionals and students | 191 | p. 45 ✓ “ChatGPT4.0 (N=191)” | p. 10 ✓ “participants used the advanced AI model, ChatGPT 4.0, to assist them in performing all four tasks” |
| C3 | T2 | yes | no_ai_concurrent | Human (Experiment II) | completed the same tasks independently | participants in behavior lab | 107 | p. 46 ✓ “Human (N=107)” | p. 14 ✓ “The third condition (“Human”) did not include any AI assistance, where participants completed the same tasks independently” |
| C4 | T2 | yes | other_ai | ChatGPT Only | use AI for task completion without any prior training | participants in behavior lab | 104 | p. 46 ✓ “ChatGPT Only (N=104)” | p. 14 ✓ “The second condition (“ChatGPT Only”) offered a direct comparison by having participants use AI for task completion without any prior training” |
| T3 | T2 |  |  | ChatGPT+Training | receiving an hour of focused AI training before working with AI to perform two tasks | participants in behavior lab | 115 | p. 46 ✓ “ChatGPT+Training (N=115)” | p. 14 ✓ “The first condition (“ChatGPT+Training”), which we termed “One-Shot Training and Collaboration”, began with participants receiving an hour of focused AI training before working with AI” |
| C5 | T2 | yes | other_ai | ChatGPT 3.5 (Exp II) | work with the less advanced model (GPT-3.5) | participants in AI conditions |  |  | p. 16 ✓ “For all conditions involving AI, participants were randomly assigned to work with either the advanced model (GPT-4.0) or the less advanced model (GPT-3.5).” |
| T4 | T2 |  |  | ChatGPT 4.0 (Exp II) | work with the advanced model (GPT-4.0) | participants in AI conditions |  |  | p. 16 ✓ “For all conditions involving AI, participants were randomly assigned to work with either the advanced model (GPT-4.0) or the less advanced model (GPT-3.5).” |
| C6 | T2 | yes | other_ai | ChatGPT+Training (Ref) | receiving an hour of focused AI training before working with AI to perform two tasks | participants in behavior lab | 115 | p. 46 ✓ “ChatGPT+Training (N=115)” | p. 14 ✓ “The first condition (“ChatGPT+Training”), which we termed “One-Shot Training and Collaboration”, began with participants receiving an hour of focused AI training before working with AI” |
| T5 | T2 |  |  | Human-first then AI refinement | initially completed tasks independently and then were received AI training and introduced to AI tools to refine their outputs | participants initially in Human condition |  |  | p. 16 ✓ “in one of these additional structures, participants initially completed tasks independently and then were received AI training and introduced to AI tools to refine their outputs.” |
| T6 | T2 |  |  | AI-first then further AI refinement | first collaborate with AI to complete tasks. Following this, they received training... after which they revisited and improved | participants initially in ChatGPT Only condition |  |  | p. 16 ✓ “The other new structure had participants first collaborate with AI to complete tasks. Following this, they received training... after which they revisited and improved” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_overall | Overall quality | 1 to 10 scale | up | performance | rating | productivity_quality | output | Evaluated by independent human raters | p. 12 ✓ “Each task output was evaluated based on three dimensions: overall quality, novelty, and usefulness (Amabile, 1983), each rated on a scale from one” |
| out_novelty | Novelty | 1 to 10 scale | up | performance | rating | productivity_quality | output | Evaluated by independent human raters | p. 12 ✓ “Each task output was evaluated based on three dimensions: overall quality, novelty, and usefulness (Amabile, 1983), each rated on a scale from one” |
| out_usefulness | Usefulness | 1 to 10 scale | up | performance | rating | productivity_quality | output | Evaluated by independent human raters | p. 12 ✓ “Each task output was evaluated based on three dimensions: overall quality, novelty, and usefulness (Amabile, 1983), each rated on a scale from one” |
| out_continue | Motivation to continue using AI | scale | up | subjective |  | secondary_outcome | worker | Self-reported survey | p. 12 ✓ “We measured participants’ motivations to continue using AI, their creative self-efficacy in an AI-assisted environment (Tierney & Farmer, 2011), their perceived employability in a job market” |
| out_creative_se | Creative self-efficacy | scale | up | subjective |  | secondary_outcome | worker | Self-reported survey | p. 12 ✓ “We measured participants’ motivations to continue using AI, their creative self-efficacy in an AI-assisted environment (Tierney & Farmer, 2011), their perceived employability in a job market” |
| out_employable | Perceived employability | scale | up | subjective |  | secondary_outcome | worker | Self-reported survey | p. 12 ✓ “We measured participants’ motivations to continue using AI, their creative self-efficacy in an AI-assisted environment (Tierney & Farmer, 2011), their perceived employability in a job market” |
| out_anxiety | Career anxiety | scale | down | subjective |  | secondary_outcome | worker | Self-reported survey | p. 12 ✓ “We measured participants’ motivations to continue using AI, their creative self-efficacy in an AI-assisted environment (Tierney & Farmer, 2011), their perceived employability in a job market” |
| out_fatigue | Fatigue | scale | down | subjective |  | secondary_outcome | worker | Self-reported survey | p. 18 ✓ “the perceived threat of AI potentially replacing human roles, and the level of fatigue experienced while performing tasks.” |
| out_rounds | Interactive rounds | count | neutral | behaviour |  | adoption_usage | worker | Extracted from interaction logs | p. 33 ✓ “interaction, such as the number of interactive rounds, total prompt length, the first prompt length, and question diversity” |
| out_tot_prompt | Total prompt length | words or characters | neutral | behaviour |  | adoption_usage | worker | Extracted from interaction logs | p. 33 ✓ “interaction, such as the number of interactive rounds, total prompt length, the first prompt length, and question diversity” |
| out_first_prompt | First prompt length | words or characters | neutral | behaviour |  | adoption_usage | worker | Extracted from interaction logs | p. 33 ✓ “interaction, such as the number of interactive rounds, total prompt length, the first prompt length, and question diversity” |
| out_js_div | JS divergence | index | neutral | behaviour |  | adoption_usage | worker | Text analysis of interaction logs | p. 33 ✓ “interaction, such as the number of interactive rounds, total prompt length, the first prompt length, and question diversity (noted as JS divergence” |
| out_q_div | Question diversity | score | neutral | behaviour |  | adoption_usage | worker | Scored by GPT4.0 API | p. 33 ✓ “Notably, we utilized the GPT4.0 API to re-assess and score the question diversity (noted as Question Diversity)” |
| out_q_depth | Question depth | score | neutral | behaviour |  | adoption_usage | worker | Scored by GPT4.0 API | p. 33 ✓ “GPT4.0 API also scored the question depth and question clarity posed by individuals.” |
| out_q_clarity | Question clarity | score | neutral | behaviour |  | adoption_usage | worker | Scored by GPT4.0 API | p. 33 ✓ “GPT4.0 API also scored the question depth and question clarity posed by individuals.” |
| out_feedback | Feedback | score or count | neutral | behaviour |  | adoption_usage | worker | Extracted from interaction logs | p. 33 ✓ “Recognizing the importance of feedback in the interaction process, we captured the extent to which individuals sought feedback from AI” |
| out_consistency | Performance consistency | correlation coefficient | neutral | performance | dispersion | performance_dispersion | worker | Meta-analysis of correlations across tasks | p. 26 ✓ “Our meta-analysis aimed to estimate the consistency of task performance outcomes within HH, Cross, and AA contexts.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_overall | T1 | T1 vs C | out_overall | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Overall quality, for full sample | p. 21 ✓ “Table 2 provides a detailed analysis of the effects of generative AI on task performance in Experiment I.” |
| est_t2_novelty | T1 | T1 vs C | out_novelty | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Novelty, for full sample | p. 21 ✓ “Table 2 provides a detailed analysis of the effects of generative AI on task performance in Experiment I.” |
| est_t2_usefulness | T1 | T1 vs C | out_usefulness | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Usefulness, for full sample | p. 21 ✓ “Table 2 provides a detailed analysis of the effects of generative AI on task performance in Experiment I.” |
| est_t3_overall | T1 | T2 vs C2 | out_overall | full sample |  | ai_vs_ai |  | Table 3 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Overall quality, for full sample | p. 21 ✓ “Table 3 provides an in-depth analysis of how different AI models, specifically the strong AI (i.e., ChatGPT4.0) and weak AI (i.e., ChatGPT3.5), influence task performance” |
| est_t3_novelty | T1 | T2 vs C2 | out_novelty | full sample |  | ai_vs_ai |  | Table 3 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Novelty, for full sample | p. 21 ✓ “Table 3 provides an in-depth analysis of how different AI models, specifically the strong AI (i.e., ChatGPT4.0) and weak AI (i.e., ChatGPT3.5), influence task performance” |
| est_t3_usefulness | T1 | T2 vs C2 | out_usefulness | full sample |  | ai_vs_ai |  | Table 3 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Usefulness, for full sample | p. 21 ✓ “Table 3 provides an in-depth analysis of how different AI models, specifically the strong AI (i.e., ChatGPT4.0) and weak AI (i.e., ChatGPT3.5), influence task performance” |
| est_t4_ai_overall | T2 | C4 vs C3 | out_overall | full sample |  | ai_vs_no_ai |  | Table 4, Figure 4 | In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Overall quality, for full sample | p. 23 ✓ “In line with the findings of Experiment I, AI demonstrates a positive influence on task performance” |
| est_t4_ai_novelty | T2 | C4 vs C3 | out_novelty | full sample |  | ai_vs_no_ai |  | Table 4, Figure 4 | In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Novelty, for full sample | p. 23 ✓ “In line with the findings of Experiment I, AI demonstrates a positive influence on task performance” |
| est_t4_ai_usefulness | T2 | C4 vs C3 | out_usefulness | full sample |  | ai_vs_no_ai |  | Table 4, Figure 4 | In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Usefulness, for full sample | p. 23 ✓ “In line with the findings of Experiment I, AI demonstrates a positive influence on task performance” |
| est_t4_train_overall | T2 | T3 vs C4 | out_overall | full sample |  | ai_vs_ai |  | Table 4, Table 5 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Overall quality, for full sample | p. 23 ✓ “The introduction of Training into the analysis reveals a positive and significant effect on task performance.” |
| est_t4_train_novelty | T2 | T3 vs C4 | out_novelty | full sample |  | ai_vs_ai |  | Table 4, Table 5 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Novelty, for full sample | p. 23 ✓ “The introduction of Training into the analysis reveals a positive and significant effect on task performance.” |
| est_t4_train_usefulness | T2 | T3 vs C4 | out_usefulness | full sample |  | ai_vs_ai |  | Table 4, Table 5 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Usefulness, for full sample | p. 23 ✓ “The introduction of Training into the analysis reveals a positive and significant effect on task performance.” |
| est_t5_ai40_overall | T2 | T4 vs C5 | out_overall | full sample |  | ai_vs_ai |  | Table 5 | In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Overall quality, for full sample | p. 24 ✓ “Table 5 offers a comprehensive analysis of how training influences task performance in task samples that used AI” |
| est_t5_ai40_novelty | T2 | T4 vs C5 | out_novelty | full sample |  | ai_vs_ai |  | Table 5 | In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Novelty, for full sample | p. 24 ✓ “Table 5 offers a comprehensive analysis of how training influences task performance in task samples that used AI” |
| est_t5_ai40_usefulness | T2 | T4 vs C5 | out_usefulness | full sample |  | ai_vs_ai |  | Table 5 | In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Usefulness, for full sample | p. 24 ✓ “Table 5 offers a comprehensive analysis of how training influences task performance in task samples that used AI” |
| est_t6_consistency | T1 | T1 vs C | out_consistency | full sample |  | ai_vs_no_ai |  | Table 6 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Performance consistency, for full sample | p. 26 ✓ “Our meta-analysis aimed to estimate the consistency of task performance outcomes within HH, Cross, and AA contexts.” |
| est_t7_overall_edu | T1 | T1 vs C | out_overall | by Education |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Overall quality, for by Education | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t7_novelty_edu | T1 | T1 vs C | out_novelty | by Education |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Novelty, for by Education | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t7_usefulness_edu | T1 | T1 vs C | out_usefulness | by Education |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Usefulness, for by Education | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t7_overall_we | T1 | T1 vs C | out_overall | by Work Experience |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Overall quality, for by Work Experience | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t7_novelty_we | T1 | T1 vs C | out_novelty | by Work Experience |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Novelty, for by Work Experience | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t7_usefulness_we | T1 | T1 vs C | out_usefulness | by Work Experience |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Usefulness, for by Work Experience | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t7_overall_iq | T1 | T1 vs C | out_overall | by IQ |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Overall quality, for by IQ | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t7_novelty_iq | T1 | T1 vs C | out_novelty | by IQ |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Novelty, for by IQ | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t7_usefulness_iq | T1 | T1 vs C | out_usefulness | by IQ |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Usefulness, for by IQ | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t7_overall_aiuse | T1 | T1 vs C | out_overall | by AI Use Frequency |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Overall quality, for by AI Use Frequency | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t7_novelty_aiuse | T1 | T1 vs C | out_novelty | by AI Use Frequency |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Novelty, for by AI Use Frequency | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t7_usefulness_aiuse | T1 | T1 vs C | out_usefulness | by AI Use Frequency |  | interaction |  | Table 7 | In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Usefulness, for by AI Use Frequency | p. 28 ✓ “Specifically, as shown in Table 7, we observed limited evidence for significant contingent effects associated with human capital variables” |
| est_t8_overall_edu | T1 | T2 vs C2 | out_overall | by Education |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Overall quality, for by Education | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t8_novelty_edu | T1 | T2 vs C2 | out_novelty | by Education |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Novelty, for by Education | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t8_usefulness_edu | T1 | T2 vs C2 | out_usefulness | by Education |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Usefulness, for by Education | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t8_overall_we | T1 | T2 vs C2 | out_overall | by Work Experience |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Overall quality, for by Work Experience | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t8_novelty_we | T1 | T2 vs C2 | out_novelty | by Work Experience |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Novelty, for by Work Experience | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t8_usefulness_we | T1 | T2 vs C2 | out_usefulness | by Work Experience |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Usefulness, for by Work Experience | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t8_overall_iq | T1 | T2 vs C2 | out_overall | by IQ |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Overall quality, for by IQ | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t8_novelty_iq | T1 | T2 vs C2 | out_novelty | by IQ |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Novelty, for by IQ | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t8_usefulness_iq | T1 | T2 vs C2 | out_usefulness | by IQ |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Usefulness, for by IQ | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t8_overall_aiuse | T1 | T2 vs C2 | out_overall | by AI Use Frequency |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Overall quality, for by AI Use Frequency | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t8_novelty_aiuse | T1 | T2 vs C2 | out_novelty | by AI Use Frequency |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Novelty, for by AI Use Frequency | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t8_usefulness_aiuse | T1 | T2 vs C2 | out_usefulness | by AI Use Frequency |  | interaction |  | Table 8 | In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Usefulness, for by AI Use Frequency | p. 28 ✓ “Further exploring in scenarios where AI is consistently used across tasks, as detailed in Table 8, we noted a particularly interesting pattern” |
| est_t9_overall_edu | T2 | T3 vs C4 | out_overall | by Education |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Overall quality, for by Education | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t9_novelty_edu | T2 | T3 vs C4 | out_novelty | by Education |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Novelty, for by Education | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t9_usefulness_edu | T2 | T3 vs C4 | out_usefulness | by Education |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Usefulness, for by Education | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t9_overall_we | T2 | T3 vs C4 | out_overall | by Work Experience |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Overall quality, for by Work Experience | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t9_novelty_we | T2 | T3 vs C4 | out_novelty | by Work Experience |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Novelty, for by Work Experience | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t9_usefulness_we | T2 | T3 vs C4 | out_usefulness | by Work Experience |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Usefulness, for by Work Experience | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t9_overall_iq | T2 | T3 vs C4 | out_overall | by IQ |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Overall quality, for by IQ | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t9_novelty_iq | T2 | T3 vs C4 | out_novelty | by IQ |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Novelty, for by IQ | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t9_usefulness_iq | T2 | T3 vs C4 | out_usefulness | by IQ |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Usefulness, for by IQ | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t9_overall_aiuse | T2 | T3 vs C4 | out_overall | by AI Use Frequency |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Overall quality, for by AI Use Frequency | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t9_novelty_aiuse | T2 | T3 vs C4 | out_novelty | by AI Use Frequency |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Novelty, for by AI Use Frequency | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t9_usefulness_aiuse | T2 | T3 vs C4 | out_usefulness | by AI Use Frequency |  | interaction |  | Table 9, Table 10 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Usefulness, for by AI Use Frequency | p. 29 ✓ “Our research further investigates how training interacts with various human capital factors... as detailed in Table 9.” |
| est_t11_ai_continue | T2 | C4 vs C3 | out_continue | full sample |  | ai_vs_no_ai |  | Table 11 | In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Motivation to continue using AI, for full sample | p. 31 ✓ “Our findings in Table 11 indicate that the use of AI, when compared to completing tasks independently, did not significantly affect the motivation to continue using AI” |
| est_t11_ai_creativese | T2 | C4 vs C3 | out_creative_se | full sample |  | ai_vs_no_ai |  | Table 11 | In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Creative self-efficacy, for full sample | p. 31 ✓ “Our findings in Table 11 indicate that the use of AI, when compared to completing tasks independently, did not significantly affect the motivation to continue using AI” |
| est_t11_ai_employable | T2 | C4 vs C3 | out_employable | full sample |  | ai_vs_no_ai |  | Table 11 | In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Perceived employability, for full sample | p. 31 ✓ “Our findings in Table 11 indicate that the use of AI, when compared to completing tasks independently, did not significantly affect the motivation to continue using AI” |
| est_t11_ai_anxiety | T2 | C4 vs C3 | out_anxiety | full sample |  | ai_vs_no_ai |  | Table 11 | In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Career anxiety, for full sample | p. 31 ✓ “Our findings in Table 11 indicate that the use of AI, when compared to completing tasks independently, did not significantly affect the motivation to continue using AI” |
| est_t11_ai_fatigue | T2 | C4 vs C3 | out_fatigue | full sample |  | ai_vs_no_ai |  | Table 11 | In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Fatigue, for full sample | p. 31 ✓ “However, employing AI was found to significantly reduce the level of fatigue experienced by participants while performing tasks” |
| est_t11_train_continue | T2 | T3 vs C4 | out_continue | full sample |  | ai_vs_ai |  | Table 11, Table 12 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Motivation to continue using AI, for full sample | p. 31 ✓ “Training, on the other hand, exhibited a positive influence on participants’ motivation to continue using AI” |
| est_t11_train_creativese | T2 | T3 vs C4 | out_creative_se | full sample |  | ai_vs_ai |  | Table 11, Table 12 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Creative self-efficacy, for full sample | p. 31 ✓ “Training, on the other hand, exhibited a positive influence on participants’ motivation to continue using AI” |
| est_t11_train_employable | T2 | T3 vs C4 | out_employable | full sample |  | ai_vs_ai |  | Table 11, Table 12 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Perceived employability, for full sample | p. 31 ✓ “Training, on the other hand, exhibited a positive influence on participants’ motivation to continue using AI” |
| est_t11_train_anxiety | T2 | T3 vs C4 | out_anxiety | full sample |  | ai_vs_ai |  | Table 11, Table 12 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Career anxiety, for full sample | p. 31 ✓ “Training, on the other hand, exhibited a positive influence on participants’ motivation to continue using AI” |
| est_t11_train_fatigue | T2 | T3 vs C4 | out_fatigue | full sample |  | ai_vs_ai |  | Table 11, Table 12 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Fatigue, for full sample | p. 31 ✓ “Training, on the other hand, exhibited a positive influence on participants’ motivation to continue using AI” |
| est_t12_ai40_continue | T2 | T4 vs C5 | out_continue | full sample |  | ai_vs_ai |  | Table 12 | In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Motivation to continue using AI, for full sample | p. 32 ✓ “Upon examining the perceptions in situations AI is used in Experiment II, we observed a discernible impact when participants engaged with the advanced AI model, ChatGPT4.0” |
| est_t12_ai40_creativese | T2 | T4 vs C5 | out_creative_se | full sample |  | ai_vs_ai |  | Table 12 | In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Creative self-efficacy, for full sample | p. 32 ✓ “Upon examining the perceptions in situations AI is used in Experiment II, we observed a discernible impact when participants engaged with the advanced AI model, ChatGPT4.0” |
| est_t12_ai40_employable | T2 | T4 vs C5 | out_employable | full sample |  | ai_vs_ai |  | Table 12 | In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Perceived employability, for full sample | p. 32 ✓ “Upon examining the perceptions in situations AI is used in Experiment II, we observed a discernible impact when participants engaged with the advanced AI model, ChatGPT4.0” |
| est_t12_ai40_anxiety | T2 | T4 vs C5 | out_anxiety | full sample |  | ai_vs_ai |  | Table 12 | In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Career anxiety, for full sample | p. 32 ✓ “Upon examining the perceptions in situations AI is used in Experiment II, we observed a discernible impact when participants engaged with the advanced AI model, ChatGPT4.0” |
| est_t12_ai40_fatigue | T2 | T4 vs C5 | out_fatigue | full sample |  | ai_vs_ai |  | Table 12 | In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Fatigue, for full sample | p. 32 ✓ “Upon examining the perceptions in situations AI is used in Experiment II, we observed a discernible impact when participants engaged with the advanced AI model, ChatGPT4.0” |
| est_t14_rounds | T2 | T3 vs C4 | out_rounds | full sample |  | ai_vs_ai |  | Table 14 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Interactive rounds, for full sample | p. 34 ✓ “analysis of Experiment II... revealed significant differences in interaction indicators (see Table 14)” |
| est_t14_tot_prompt | T2 | T3 vs C4 | out_tot_prompt | full sample |  | ai_vs_ai |  | Table 14 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Total prompt length, for full sample | p. 34 ✓ “analysis of Experiment II... revealed significant differences in interaction indicators (see Table 14)” |
| est_t14_first_prompt | T2 | T3 vs C4 | out_first_prompt | full sample |  | ai_vs_ai |  | Table 14 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on First prompt length, for full sample | p. 34 ✓ “analysis of Experiment II... revealed significant differences in interaction indicators (see Table 14)” |
| est_t14_js_div | T2 | T3 vs C4 | out_js_div | full sample |  | ai_vs_ai |  | Table 14 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on JS divergence, for full sample | p. 34 ✓ “analysis of Experiment II... revealed significant differences in interaction indicators (see Table 14)” |
| est_t14_q_div | T2 | T3 vs C4 | out_q_div | full sample |  | ai_vs_ai |  | Table 14 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Question diversity, for full sample | p. 34 ✓ “analysis of Experiment II... revealed significant differences in interaction indicators (see Table 14)” |
| est_t14_q_depth | T2 | T3 vs C4 | out_q_depth | full sample |  | ai_vs_ai |  | Table 14 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Question depth, for full sample | p. 34 ✓ “analysis of Experiment II... revealed significant differences in interaction indicators (see Table 14)” |
| est_t14_q_clarity | T2 | T3 vs C4 | out_q_clarity | full sample |  | ai_vs_ai |  | Table 14 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Question clarity, for full sample | p. 34 ✓ “analysis of Experiment II... revealed significant differences in interaction indicators (see Table 14)” |
| est_t14_feedback | T2 | T3 vs C4 | out_feedback | full sample |  | ai_vs_ai |  | Table 14 | In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Feedback, for full sample | p. 34 ✓ “analysis of Experiment II... revealed significant differences in interaction indicators (see Table 14)” |
| est_fig3_40_overall | T1 | T2 vs C | out_overall | full sample |  | ai_vs_no_ai |  | Figure 3 | In Experiment I tasks, ChatGPT 4.0 versus Human (Experiment I) on Overall quality, for full sample | p. 19 ✓ “Figure 3 reveals the performance disparities between using different levels of AI tools and not using AI tools” |
| est_fig3_40_novelty | T1 | T2 vs C | out_novelty | full sample |  | ai_vs_no_ai |  | Figure 3 | In Experiment I tasks, ChatGPT 4.0 versus Human (Experiment I) on Novelty, for full sample | p. 19 ✓ “Figure 3 reveals the performance disparities between using different levels of AI tools and not using AI tools” |
| est_fig3_40_usefulness | T1 | T2 vs C | out_usefulness | full sample |  | ai_vs_no_ai |  | Figure 3 | In Experiment I tasks, ChatGPT 4.0 versus Human (Experiment I) on Usefulness, for full sample | p. 19 ✓ “Figure 3 reveals the performance disparities between using different levels of AI tools and not using AI tools” |
| est_fig3_35_overall | T1 | C2 vs C | out_overall | full sample |  | ai_vs_no_ai |  | Figure 3 | In Experiment I tasks, ChatGPT 3.5 versus Human (Experiment I) on Overall quality, for full sample | p. 19 ✓ “Figure 3 reveals the performance disparities between using different levels of AI tools and not using AI tools” |
| est_fig3_35_novelty | T1 | C2 vs C | out_novelty | full sample |  | ai_vs_no_ai |  | Figure 3 | In Experiment I tasks, ChatGPT 3.5 versus Human (Experiment I) on Novelty, for full sample | p. 19 ✓ “Figure 3 reveals the performance disparities between using different levels of AI tools and not using AI tools” |
| est_fig3_35_usefulness | T1 | C2 vs C | out_usefulness | full sample |  | ai_vs_no_ai |  | Figure 3 | In Experiment I tasks, ChatGPT 3.5 versus Human (Experiment I) on Usefulness, for full sample | p. 19 ✓ “Figure 3 reveals the performance disparities between using different levels of AI tools and not using AI tools” |
| est_fig6_humanfirst_overall | T2 | T5 vs C6 | out_overall | full sample |  | ai_variant |  | Figure 6 | In Experiment II tasks, Human-first then AI refinement versus ChatGPT+Training (Ref) on Overall quality, for full sample | p. 30 ✓ “As shown in Figure 6, our ANOVA analysis demonstrated that these different task structures, including one-shot human-AI collaboration, did not yield statistically significant disparities in task outcomes.” |
| est_fig6_humanfirst_novelty | T2 | T5 vs C6 | out_novelty | full sample |  | ai_variant |  | Figure 6 | In Experiment II tasks, Human-first then AI refinement versus ChatGPT+Training (Ref) on Novelty, for full sample | p. 30 ✓ “As shown in Figure 6, our ANOVA analysis demonstrated that these different task structures, including one-shot human-AI collaboration, did not yield statistically significant disparities in task outcomes.” |
| est_fig6_humanfirst_usefulness | T2 | T5 vs C6 | out_usefulness | full sample |  | ai_variant |  | Figure 6 | In Experiment II tasks, Human-first then AI refinement versus ChatGPT+Training (Ref) on Usefulness, for full sample | p. 30 ✓ “As shown in Figure 6, our ANOVA analysis demonstrated that these different task structures, including one-shot human-AI collaboration, did not yield statistically significant disparities in task outcomes.” |
| est_fig6_aifirst_overall | T2 | T6 vs C6 | out_overall | full sample |  | ai_variant |  | Figure 6 | In Experiment II tasks, AI-first then further AI refinement versus ChatGPT+Training (Ref) on Overall quality, for full sample | p. 30 ✓ “As shown in Figure 6, our ANOVA analysis demonstrated that these different task structures, including one-shot human-AI collaboration, did not yield statistically significant disparities in task outcomes.” |
| est_fig6_aifirst_novelty | T2 | T6 vs C6 | out_novelty | full sample |  | ai_variant |  | Figure 6 | In Experiment II tasks, AI-first then further AI refinement versus ChatGPT+Training (Ref) on Novelty, for full sample | p. 30 ✓ “As shown in Figure 6, our ANOVA analysis demonstrated that these different task structures, including one-shot human-AI collaboration, did not yield statistically significant disparities in task outcomes.” |
| est_fig6_aifirst_usefulness | T2 | T6 vs C6 | out_usefulness | full sample |  | ai_variant |  | Figure 6 | In Experiment II tasks, AI-first then further AI refinement versus ChatGPT+Training (Ref) on Usefulness, for full sample | p. 30 ✓ “As shown in Figure 6, our ANOVA analysis demonstrated that these different task structures, including one-shot human-AI collaboration, did not yield statistically significant disparities in task outcomes.” |
| est_fig4_train_overall | T2 | T3 vs C3 | out_overall | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment II tasks, ChatGPT+Training versus Human (Experiment II) on Overall quality, for full sample | p. 20 ✓ “Figure 4 - the Performance Distribution chart for Experiment II displays the task performance distributions for the three conditions.” |
| est_fig4_train_novelty | T2 | T3 vs C3 | out_novelty | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment II tasks, ChatGPT+Training versus Human (Experiment II) on Novelty, for full sample | p. 20 ✓ “Figure 4 - the Performance Distribution chart for Experiment II displays the task performance distributions for the three conditions.” |
| est_fig4_train_usefulness | T2 | T3 vs C3 | out_usefulness | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment II tasks, ChatGPT+Training versus Human (Experiment II) on Usefulness, for full sample | p. 20 ✓ “Figure 4 - the Performance Distribution chart for Experiment II displays the task performance distributions for the three conditions.” |

## b. The exhibits as printed

### Table 1-1 (p. 45) — Descriptive Statistics (Experiment I)

Cells found on the page: 60/60 (table_cells).

**Panel Demographic Characteristics**

**Demographic Characteristics**
| Variable | SSSS (N=46) Mean (SD) | HWHW (N=36) Mean (SD) | WHWH (N=42) Mean (SD) |
|---|---|---|---|
| Age | 27.174 (6.567) | 26.528 (7.109) | 26.595 (6.674) |
| Male | 0.413 (0.498) | 0.472 (0.506) | 0.357 (0.485) |
| Education | 3.652 (0.9) | 3.5 (0.737) | 3.405 (0.734) |
| Work Experience | 0.543 (0.504) | 0.444 (0.504) | 0.524 (0.505) |
| IQ | 15.848 (2.582) | 15.556 (3.102) | 15.524 (2.559) |
| Extraversion | 3.402 (0.705) | 3.278 (0.853) | 3.414 (0.661) |
| Agreeableness | 4.011 (0.551) | 4.09 (0.552) | 4.051 (0.564) |
| Conscientiousness | 3.788 (0.606) | 3.701 (0.618) | 3.744 (0.551) |
| Neuroticism | 2.285 (0.608) | 2.194 (0.686) | 2.354 (0.657) |
| Openness | 3.815 (0.623) | 3.83 (0.499) | 3.792 (0.518) |
| AI Use Frequency | 2.435 (1.655) | 2.778 (1.57) | 2.524 (1.811) |

**Panel Task Outcomes**

**Task Outcomes**
|  | ChatGPT4.0 (N=191) Mean (SD) | ChatGPT3.5 (N=177) Mean (SD) | Human (N=152) Mean (SD) |
|---|---|---|---|
| Total Overall | 7.179 (0.87) | 6.938 (1.177) | 5.753 (1.21) |
| Novelty | 6.586 (1.188) | 6.247 (1.389) | 5.128 (1.459) |
| Usefulness | 7.164 (0.904) | 6.896 (1.293) | 5.708 (1.338) |
| Task 1 Overall | 7.122 (1.015) | 6.798 (1.271) | 5.585 (1.323) |
| Novelty | 6.097 (1.344) | 6.054 (1.352) | 4.517 (1.44) |
| Usefulness | 7.128 (1.058) | 6.721 (1.420) | 5.393 (1.513) |
| Task 2 Overall | 7.014 (0.895) | 6.572 (1.05) | 6.095 (1.018) |
| Novelty | 6.681 (1.23) | 5.996 (1.314) | 6.081 (0.975) |
| Usefulness | 6.901 (0.828) | 6.475 (1.114) | 5.833 (1.061) |
| Task 3 Overall | 7.295 (0.788) | 7.213 (1.139) | 5.684 (0.995) |
| Novelty | 6.667 (1.109) | 6.295 (1.332) | 4.85 (1.182) |
| Usefulness | 7.33 (0.859) | 7.14 (1.331) | 5.769 (1.030) |
| Task 4 Overall | 7.281 (0.756) | 7.181 (1.158) | 5.662 (1.429) |
| Novelty | 6.903 (0.911) | 6.641 (1.498) | 5.113 (1.701) |
| Usefulness | 7.292 (0.812) | 7.263 (1.178) | 5.851 (1.64) |

*Notes:* Note: Age is recorded in years. Male is categorized with a binary variable, with males assigned a value of 1. Education is ranged on a scale from 1 to 5, representing high school or below, associate degree, bachelor’s degree, master’s degree, and doctoral degree, respectively. Work Experience, is a dummy variable, which is set to 1 if a participant is working professional and 0 for students. IQ, derived from 18 IQ test items (Sefcek, et al., 2016), were scaled from 0 to 18. The Big Five personality traits (i.e., Extraversion, Agreeableness, Conscientiousness, Neuroticism and Openness) were measured on a 5-point Likert scale (Saucier, 1994), while AI Use Frequency is categorized on a scale from 0 to 5, indicating levels from never used AI to daily usage.

### Table 1-2 (p. 46) — Descriptive Statistics (Experiment II)

Cells found on the page: 60/60 (table_cells).

**Panel Demographic Characteristics**

**Demographic Characteristics**
| Variable | Human (N=107) Mean (SD) | ChatGPT Only (N=104) Mean (SD) | ChatGPT+Training (N=115) Mean (SD) |
|---|---|---|---|
| Age | 25.673 (6.103) | 26.192 (7.351) | 26.713 (7.241) |
| Male | 0.318 (0.468) | 0.365 (0.484) | 0.383 (0.488) |
| Education | 3.766 (0.875) | 3.865 (0.882) | 3.861 (0.877) |
| Work Experience | 0.346 (0.478) | 0.337 (0.475) | 0.409 (0.494) |
| IQ | 15.383 (2.804) | 15.683 (2.278) | 15.626 (2.542) |
| Extraversion | 3.338 (0.653) | 3.412 (0.697) | 3.440 (0.697) |
| Agreeableness | 4.041 (0.539) | 4.099 (0.535) | 4.066 (0.577) |
| Conscientiousness | 3.777 (0.582) | 3.768 (0.622) | 3.824 (0.609) |
| Neuroticism | 2.187 (0.663) | 2.165 (0.608) | 2.138 (0.714) |
| Openness | 3.828 (0.616) | 3.860 (0.579) | 3.914 (0.635) |
| AI Use Frequency | 2.449 (1.711) | 2.115 (1.850) | 2.6 (1.756) |

**Panel Task Outcomes**

**Task Outcomes**
|  | Human (N=212) Mean (SD) | ChatGPT Only (N=205) Mean (SD) | ChatGPT+Training (N=221) Mean (SD) |
|---|---|---|---|
| Total Overall | 5.273 (0.877) | 6.059 (0.817) | 6.273 (0.844) |
| Novelty | 4.827 (0.97) | 5.627 (0.92) | 5.913 (0.952) |
| Usefulness | 5.401 (0.933) | 6.131 (0.817) | 6.332 (0.843) |
| Task1 Overall | 5.4212 (0.855) | 6.182 (0.926) | 6.351 (0.896) |
| Novelty | 4.804 (0.926) | 5.728 (1.039) | 5.970 (1.031) |
| Usefulness | 5.654 (0.902) | 6.248 (0.926) | 6.393 (0.891) |
| Task2 Overall | 5.125 (0.877) | 5.936 (0.673) | 6.195 (0.787) |
| Novelty | 4.850 (1.015) | 5.524 (0.772) | 5.856 (0.868) |
| Usefulness | 5.148 (0.898) | 6.013 (0.675) | 6.272 (0.791) |

### Table 2 (p. 47) — Generative AI and Task Performance (Experiment I, including Human condition)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| ChatGPT |  | 1.232*** |  | 1.206*** |  | 1.251*** |
| ChatGPT (SE) |  | (0.116) |  | (0.136) |  | (0.128) |
| Age | -0.020 | -0.011 | -0.009 | 0.000 | -0.020 | -0.011 |
| Age (SE) | (0.012) | (0.011) | (0.014) | (0.013) | (0.013) | (0.012) |
| Male | 0.165 | 0.129 | 0.091 | 0.056 | 0.212 | 0.175 |
| Male (SE) | (0.130) | (0.113) | (0.149) | (0.136) | (0.143) | (0.126) |
| Education | 0.078 | 0.020 | 0.116 | 0.059 | 0.060 | 0.001 |
| Education (SE) | (0.084) | (0.073) | (0.097) | (0.088) | (0.089) | (0.079) |
| Work Experience | 0.170 | 0.058 | 0.099 | -0.010 | 0.115 | 0.002 |
| Work Experience (SE) | (0.146) | (0.133) | (0.170) | (0.158) | (0.155) | (0.143) |
| IQ | 0.059* | 0.056** | 0.063* | 0.060* | 0.044† | 0.040† |
| IQ (SE) | (0.023) | (0.021) | (0.025) | (0.024) | (0.025) | (0.023) |
| Extraversion | 0.023 | 0.001 | 0.026 | 0.005 | 0.044 | 0.021 |
| Extraversion (SE) | (0.087) | (0.081) | (0.104) | (0.098) | (0.095) | (0.088) |
| Agreeableness | -0.093 | -0.071 | -0.164 | -0.142 | -0.188 | -0.166 |
| Agreeableness (SE) | (0.116) | (0.106) | (0.131) | (0.121) | (0.127) | (0.115) |
| Conscientiousness | 0.059 | 0.010 | 0.100 | 0.052 | 0.052 | 0.002 |
| Conscientiousness (SE) | (0.115) | (0.103) | (0.130) | (0.119) | (0.125) | (0.116) |
| Neuroticism | 0.192* | 0.122 | 0.140 | 0.072 | 0.140 | 0.070 |
| Neuroticism (SE) | (0.088) | (0.079) | (0.109) | (0.101) | (0.094) | (0.086) |
| Openness | 0.117 | 0.080 | 0.249† | 0.213 | 0.130 | 0.093 |
| Openness (SE) | (0.123) | (0.108) | (0.145) | (0.132) | (0.128) | (0.114) |
| AI Use Frequency | 0.031 | 0.055 | 0.028 | 0.052 | 0.029 | 0.054 |
| AI Use Frequency (SE) | (0.037) | (0.034) | (0.043) | (0.040) | (0.039) | (0.037) |
| Intercept | 4.880*** | 4.499*** | 3.269*** | 2.897*** | 5.538*** | 5.152*** |
| Intercept (SE) | (0.854) | (0.774) | (0.937) | (0.847) | (0.933) | (0.850) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 496 | 496 | 496 | 496 | 496 | 496 |
| BIC | 1673.534 | 1559.291 | 1828.725 | 1753.706 | 1738.674 | 1637.335 |
| Log Pseudolikelihood | -790.218 | -729.993 | -867.813 | -827.201 | -822.788 | -769.015 |
| Adj_R2 | 0.028 | 0.236 | 0.050 | 0.192 | 0.031 | 0.218 |
| △R2 |  | 0.208*** |  | 0.142*** |  | 0.187*** |

*Notes:* Note: BIC (Bayesian Information Criterion) is a criterion for model selection among a finite set of models; the model with the lowest BIC is preferred. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 3 (p. 48) — Generative AI and Task Performance (Experiment I, only conditions using AI)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| ChatGPT4.0 |  | 0.246* |  | 0.355** |  | 0.265* |
| ChatGPT4.0 (SE) |  | (0.109) |  | (0.136) |  | (0.116) |
| Age | -0.002 | -0.003 | 0.007 | 0.005 | -0.007 | -0.008 |
| Age (SE) | (0.012) | (0.012) | (0.015) | (0.014) | (0.013) | (0.013) |
| Male | 0.097 | 0.101 | 0.051 | 0.057 | 0.141 | 0.146 |
| Male (SE) | (0.130) | (0.128) | (0.158) | (0.157) | (0.143) | (0.142) |
| Education | -0.062 | -0.078 | 0.012 | -0.012 | -0.077 | -0.095 |
| Education (SE) | (0.078) | (0.078) | (0.099) | (0.099) | (0.086) | (0.086) |
| Work Experience | 0.058 | 0.054 | -0.008 | -0.014 | -0.001 | -0.005 |
| Work Experience (SE) | (0.141) | (0.140) | (0.177) | (0.176) | (0.152) | (0.151) |
| IQ | 0.087*** | 0.085*** | 0.086** | 0.082** | 0.070* | 0.068* |
| IQ (SE) | (0.025) | (0.025) | (0.028) | (0.028) | (0.028) | (0.028) |
| Extraversion | 0.021 | 0.016 | 0.007 | 0.001 | 0.039 | 0.034 |
| Extraversion (SE) | (0.089) | (0.089) | (0.111) | (0.111) | (0.096) | (0.096) |
| Agreeableness | -0.140 | -0.128 | -0.191 | -0.175 | -0.286* | -0.274* |
| Agreeableness (SE) | (0.109) | (0.109) | (0.129) | (0.128) | (0.118) | (0.118) |
| Conscientiousness | 0.044 | 0.030 | 0.099 | 0.080 | 0.079 | 0.065 |
| Conscientiousness (SE) | (0.121) | (0.119) | (0.141) | (0.139) | (0.131) | (0.130) |
| Neuroticism | -0.001 | 0.001 | -0.036 | -0.033 | -0.041 | -0.039 |
| Neuroticism (SE) | (0.085) | (0.086) | (0.113) | (0.114) | (0.094) | (0.094) |
| Openness | 0.152 | 0.164 | 0.295* | 0.312* | 0.134 | 0.147 |
| Openness (SE) | (0.114) | (0.113) | (0.142) | (0.140) | (0.118) | (0.117) |
| AI Use Frequency | 0.083* | 0.086* | 0.081† | 0.084† | 0.094* | 0.096* |
| AI Use Frequency (SE) | (0.039) | (0.039) | (0.046) | (0.046) | (0.041) | (0.041) |
| Intercept | 5.346*** | 5.300*** | 3.656*** | 3.590*** | 6.307*** | 6.258*** |
| Intercept (SE) | (0.810) | (0.801) | (0.927) | (0.913) | (0.899) | (0.889) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 352 | 352 | 352 | 352 | 352 | 352 |
| BIC | 1069.843 | 1070.257 | 1228.733 | 1227.343 | 1116.867 | 1117.169 |
| Log Pseudolikelihood | -490.944 | -488.220 | -570.389 | -566.762 | -514.456 | -511.675 |
| Adj_R2 | 0.079 | 0.091 | 0.076 | 0.092 | 0.085 | 0.097 |
| △R2 |  | 0.012* |  | 0.016** |  | 0.012* |

*Notes:* Note: Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 4 (p. 49) — Training and Task Performance (Experiment II, including Human condition)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Overall | (4) Novelty | (5) Novelty | (6) Novelty | (7) Usefulness | (8) Usefulness | (9) Usefulness |
|---|---|---|---|---|---|---|---|---|---|
| Training |  |  | 0.216** |  |  | 0.282** |  |  | 0.209* |
| Training (SE) |  |  | (0.082) |  |  | (0.091) |  |  | (0.083) |
| ChatGPT |  | 0.888*** | 0.776*** |  | 0.930*** | 0.784*** |  | 0.831*** | 0.722*** |
| ChatGPT (SE) |  | (0.071) | (0.081) |  | (0.081) | (0.091) |  | (0.074) | (0.083) |
| Age | -0.005 | -0.008 | -0.009 | -0.007 | -0.010 | -0.011 | -0.008 | -0.011 | -0.011 |
| Age (SE) | (0.008) | (0.008) | (0.008) | (0.010) | (0.009) | (0.009) | (0.009) | (0.009) | (0.008) |
| Male | 0.053 | -0.005 | -0.002 | 0.085 | 0.024 | 0.029 | 0.008 | -0.046 | -0.043 |
| Male (SE) | (0.080) | (0.070) | (0.070) | (0.090) | (0.081) | (0.081) | (0.080) | (0.070) | (0.070) |
| Education | 0.036 | 0.024 | 0.025 | 0.086 | 0.074 | 0.076 | 0.046 | 0.035 | 0.037 |
| Education (SE) | (0.051) | (0.044) | (0.045) | (0.060) | (0.053) | (0.052) | (0.050) | (0.045) | (0.045) |
| Work Experience | -0.051 | -0.030 | -0.042 | -0.009 | 0.013 | -0.003 | -0.001 | 0.018 | 0.007 |
| Work Experience (SE) | (0.106) | (0.095) | (0.094) | (0.124) | (0.112) | (0.112) | (0.115) | (0.107) | (0.106) |
| IQ | 0.060*** | 0.049*** | 0.049*** | 0.072*** | 0.060*** | 0.060*** | 0.051** | 0.040** | 0.040** |
| IQ (SE) | (0.016) | (0.014) | (0.014) | (0.016) | (0.014) | (0.014) | (0.016) | (0.014) | (0.014) |
| Extraversion | 0.104 | 0.063 | 0.064 | 0.098 | 0.054 | 0.055 | 0.108 | 0.069 | 0.070 |
| Extraversion (SE) | (0.066) | (0.062) | (0.062) | (0.072) | (0.067) | (0.067) | (0.067) | (0.063) | (0.063) |
| Agreeableness | 0.047 | 0.070 | 0.082 | 0.044 | 0.068 | 0.084 | 0.066 | 0.087 | 0.099 |
| Agreeableness (SE) | (0.098) | (0.091) | (0.092) | (0.109) | (0.104) | (0.105) | (0.101) | (0.094) | (0.096) |
| Conscientiousness | -0.053 | -0.024 | -0.035 | -0.109 | -0.080 | -0.093 | -0.010 | 0.016 | 0.006 |
| Conscientiousness (SE) | (0.083) | (0.073) | (0.074) | (0.093) | (0.085) | (0.085) | (0.081) | (0.073) | (0.073) |
| Neuroticism | 0.058 | 0.073 | 0.077 | 0.086 | 0.102 | 0.107 | 0.050 | 0.065 | 0.068 |
| Neuroticism (SE) | (0.084) | (0.080) | (0.079) | (0.094) | (0.090) | (0.090) | (0.086) | (0.082) | (0.082) |
| Openness | 0.034 | 0.017 | 0.013 | 0.090 | 0.072 | 0.067 | -0.031 | -0.047 | -0.051 |
| Openness (SE) | (0.075) | (0.066) | (0.066) | (0.084) | (0.076) | (0.075) | (0.082) | (0.074) | (0.074) |
| AI Use Frequency | 0.037† | 0.048* | 0.043* | 0.052* | 0.063** | 0.057** | 0.024 | 0.034† | 0.029 |
| AI Use Frequency (SE) | (0.021) | (0.019) | (0.019) | (0.023) | (0.021) | (0.021) | (0.021) | (0.019) | (0.019) |
| Intercept | 4.352*** | 4.035*** | 4.047*** | 3.439*** | 3.107*** | 3.122*** | 4.691*** | 4.394*** | 4.406*** |
| Intercept (SE) | (0.708) | (0.654) | (0.650) | (0.789) | (0.738) | (0.733) | (0.692) | (0.644) | (0.641) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 |
| BIC | 1785.059 | 1645.963 | 1645.174 | 1918.366 | 1796.822 | 1793.457 | 1795.871 | 1679.062 | 1679.037 |
| Log Pseudolikelihood | -850.550 | -777.773 | -774.149 | -917.204 | -853.203 | -848.291 | -855.956 | -794.323 | -791.081 |
| Adj_R2 | 0.046 | 0.239 | 0.247 | 0.044 | 0.217 | 0.227 | 0.038 | 0.206 | 0.213 |
| △R2 |  | 0.193*** | 0.008** |  | 0.173*** | 0.010** |  | 0.168*** | 0.007* |

*Notes:* Note: Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 5 (p. 50) — Training and Task Performance (Experiment II, only conditions using AI)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Overall | (4) Novelty | (5) Novelty | (6) Novelty | (7) Usefulness | (8) Usefulness | (9) Usefulness |
|---|---|---|---|---|---|---|---|---|---|
| Training |  |  | 0.215** |  |  | 0.280** |  |  | 0.210* |
| Training (SE) |  |  | (0.082) |  |  | (0.091) |  |  | (0.084) |
| ChatGPT4.0 |  | 0.185* | 0.174* |  | 0.228* | 0.213* |  | 0.156† | 0.145† |
| ChatGPT4.0 (SE) |  | (0.079) | (0.077) |  | (0.090) | (0.088) |  | (0.080) | (0.078) |
| Age | -0.003 | -0.001 | -0.001 | -0.003 | -0.001 | -0.001 | -0.008 | -0.007 | -0.007 |
| Age (SE) | (0.010) | (0.010) | (0.010) | (0.011) | (0.011) | (0.011) | (0.011) | (0.011) | (0.011) |
| Male | 0.054 | 0.062 | 0.065 | 0.062 | 0.071 | 0.076 | 0.034 | 0.040 | 0.043 |
| Male (SE) | (0.084) | (0.083) | (0.083) | (0.096) | (0.096) | (0.095) | (0.083) | (0.083) | (0.082) |
| Education | 0.053 | 0.059 | 0.060 | 0.075 | 0.082 | 0.083 | 0.091 | 0.096† | 0.096† |
| Education (SE) | (0.058) | (0.059) | (0.059) | (0.065) | (0.065) | (0.064) | (0.058) | (0.058) | (0.058) |
| Work Experience | -0.199† | -0.222† | -0.242* | -0.172 | -0.201 | -0.226 | -0.149 | -0.168 | -0.188 |
| Work Experience (SE) | (0.115) | (0.118) | (0.117) | (0.143) | (0.145) | (0.144) | (0.130) | (0.133) | (0.130) |
| IQ | 0.046* | 0.051** | 0.050** | 0.057** | 0.064** | 0.062** | 0.032† | 0.037* | 0.036* |
| IQ (SE) | (0.018) | (0.019) | (0.018) | (0.020) | (0.020) | (0.019) | (0.018) | (0.018) | (0.018) |
| Extraversion | 0.057 | 0.065 | 0.064 | 0.026 | 0.036 | 0.036 | 0.065 | 0.072 | 0.071 |
| Extraversion (SE) | (0.070) | (0.071) | (0.071) | (0.076) | (0.076) | (0.076) | (0.071) | (0.072) | (0.072) |
| Agreeableness | -0.025 | -0.049 | -0.027 | -0.019 | -0.048 | -0.019 | -0.028 | -0.048 | -0.026 |
| Agreeableness (SE) | (0.113) | (0.110) | (0.114) | (0.127) | (0.124) | (0.126) | (0.115) | (0.113) | (0.118) |
| Conscientiousness | -0.072 | -0.054 | -0.068 | -0.141 | -0.119 | -0.138 | -0.012 | 0.003 | -0.011 |
| Conscientiousness (SE) | (0.081) | (0.080) | (0.080) | (0.095) | (0.095) | (0.094) | (0.079) | (0.078) | (0.079) |
| Neuroticism | -0.106 | -0.116 | -0.110 | -0.097 | -0.108 | -0.101 | -0.116 | -0.123 | -0.118 |
| Neuroticism (SE) | (0.098) | (0.095) | (0.094) | (0.115) | (0.113) | (0.112) | (0.099) | (0.097) | (0.097) |
| Openness | -0.070 | -0.064 | -0.072 | 0.002 | 0.009 | -0.002 | -0.131 | -0.126 | -0.134 |
| Openness (SE) | (0.080) | (0.082) | (0.081) | (0.095) | (0.096) | (0.095) | (0.088) | (0.089) | (0.089) |
| AI Use Frequency | 0.049* | 0.048* | 0.041† | 0.068** | 0.066** | 0.057* | 0.032 | 0.031 | 0.023 |
| AI Use Frequency (SE) | (0.022) | (0.022) | (0.022) | (0.025) | (0.025) | (0.025) | (0.021) | (0.021) | (0.021) |
| Intercept | 6.041*** | 5.812*** | 5.735*** | 5.337*** | 5.055*** | 4.954*** | 6.344*** | 6.151*** | 6.076*** |
| Intercept (SE) | (0.850) | (0.857) | (0.855) | (0.974) | (0.982) | (0.974) | (0.825) | (0.837) | (0.837) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 |
| BIC | 1100.850 | 1101.514 | 1100.061 | 1206.671 | 1206.337 | 1202.395 | 1108.027 | 1110.342 | 1109.397 |
| Log Pseudolikelihood | -511.071 | -508.376 | -504.622 | -563.982 | -560.788 | -555.789 | -514.660 | -512.790 | -509.290 |
| Adj_R2 | 0.051 | 0.060 | 0.074 | 0.048 | 0.059 | 0.079 | 0.031 | 0.037 | 0.051 |
| △R2 |  | 0.009* | 0.014** |  | 0.011* | 0.020** |  | 0.006† | 0.014* |

*Notes:* Note. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 6 (p. 51) — Meta Analysis for Inequality (Experiment I)

Cells found on the page: 33/33 (table_cells).

| Group | Mean r | SD r | ρ | SD ρ | K | N | %Var | 80% CV LL | 80% CV UL | 95% CI LL | 95% CI UL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Human-Human | 0.274 | 0.046 | 0.387 | 0.051 | 2 | 74 | 1102 | 0.387 | 0.387 | 0.173 | 0.600 |
| AI-AI | 0.214 | 0.141 | 0.299 | 0.194 | 8 | 356 | 105 | 0.299 | 0.299 | 0.199 | 0.399 |
| Cross | 0.058 | 0.192 | 0.073 | 0.281 | 8 | 296 | 74.9 | -0.119 | 0.264 | -0.082 | 0.228 |

*Notes:* N = total sample size; Mean r= sample-size-weighted mean observed (uncorrected) correlation; SDr = sample-size-weighted observed standard deviation of correlations; ρ =mean true-score correlation corrected for unreliability (using local coefficients alpha for both variables); SDρ = standard deviation of corrected correlations; %Var = percentage of variance attributable to statistical artifacts; CVLL and CVUL = lower and upper bounds, respectively, of the 80% credibility interval; CILL and CIUL = lower and upper bounds, respectively, of the 95% confidence interval around the corrected mean correlation. The percentage of variance attributable to statistical artifacts can exceed 100% in a meta-analysis. This typically occurs when the observed variance across studies is smaller than the expected variance due to sampling error. Such an instance may suggest an overestimation of the true effect size variance or an underestimation of sampling error. It could also indicate an unusual level of homogeneity among study effects. In this analysis, percentages over 100% highlight the exceptionally low observed variance relative to the sampling error, which underscores the precision of the effect size estimates derived from our sample.

### Table 7 (p. 52) — Heterogeneity effects (Experiment I, including Human condition)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness | (7) Overall | (8) Novelty | (9) Usefulness | (10) Overall | (11) Novelty | (12) Usefulness |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ChatGPT*Education | 0.029 | 0.108 | -0.008 |  |  |  |  |  |  |  |  |  |
| ChatGPT*Education (SE) | (0.162) | (0.168) | (0.169) |  |  |  |  |  |  |  |  |  |
| ChatGPT*Work Experience |  |  |  | 0.150 | 0.098 | -0.030 |  |  |  |  |  |  |
| ChatGPT*Work Experience (SE) |  |  |  | (0.237) | (0.275) | (0.261) |  |  |  |  |  |  |
| ChatGPT*IQ |  |  |  |  |  |  | 0.073 | 0.068 | 0.075 |  |  |  |
| ChatGPT*IQ (SE) |  |  |  |  |  |  | (0.046) | (0.047) | (0.049) |  |  |  |
| ChatGPT*AI Use Frequency |  |  |  |  |  |  |  |  |  | 0.120† | 0.131 | 0.140† |
| ChatGPT*AI Use Frequency (SE) |  |  |  |  |  |  |  |  |  | (0.071) | (0.080) | (0.078) |
| ChatGPT | 1.131† | 0.830 | 1.281* | 1.159*** | 1.158*** | 1.266*** | 0.092 | 0.144 | 0.090 | 0.912*** | 0.859** | 0.878*** |
| ChatGPT (SE) | (0.580) | (0.605) | (0.612) | (0.153) | (0.193) | (0.170) | (0.734) | (0.749) | (0.782) | (0.229) | (0.260) | (0.253) |
| Education | -0.002 | -0.024 | 0.008 | 0.021 | 0.059 | 0.001 | 0.009 | 0.048 | -0.011 | 0.025 | 0.064 | 0.006 |
| Education (SE) | (0.155) | (0.162) | (0.163) | (0.073) | (0.089) | (0.079) | (0.074) | (0.088) | (0.079) | (0.073) | (0.088) | (0.079) |
| Work Experience | 0.057 | -0.013 | 0.002 | -0.055 | -0.084 | 0.024 | 0.016 | -0.049 | -0.041 | 0.060 | -0.007 | 0.004 |
| Work Experience (SE) | (0.133) | (0.159) | (0.143) | (0.239) | (0.266) | (0.261) | (0.135) | (0.161) | (0.146) | (0.133) | (0.159) | (0.143) |
| IQ | 0.056** | 0.060* | 0.040† | 0.054* | 0.058* | 0.041† | 0.008 | 0.015 | -0.009 | 0.055** | 0.058* | 0.039† |
| IQ (SE) | (0.021) | (0.024) | (0.023) | (0.021) | (0.024) | (0.023) | (0.040) | (0.042) | (0.041) | (0.021) | (0.023) | (0.022) |
| AI Use Frequency | 0.055 | 0.051 | 0.054 | 0.053 | 0.050 | 0.055 | 0.054 | 0.051 | 0.053 | -0.032 | -0.042 | -0.047 |
| AI Use Frequency (SE) | (0.035) | (0.040) | (0.037) | (0.035) | (0.040) | (0.037) | (0.034) | (0.040) | (0.037) | (0.063) | (0.070) | (0.070) |
| Intercept | 4.577*** | 3.185** | 5.130*** | 4.549*** | 2.930*** | 5.142*** | 5.178*** | 3.529*** | 5.843*** | 4.752*** | 3.171*** | 5.447*** |
| Intercept (SE) | (0.947) | (0.969) | (1.016) | (0.775) | (0.848) | (0.857) | (0.937) | (0.985) | (1.017) | (0.807) | (0.872) | (0.889) |
| Control | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 496 | 496 | 496 | 496 | 496 | 496 | 496 | 496 | 496 | 496 | 496 | 496 |
| BIC | 1565.453 | 1759.496 | 1643.539 | 1565.005 | 1759.770 | 1643.525 | 1561.816 | 1757.756 | 1640.283 | 1561.895 | 1757.056 | 1639.365 |
| Log pseudolikelihood | -729.971 | -826.992 | -769.013 | -729.747 | -827.129 | -769.007 | -728.152 | -826.122 | -767.386 | -728.192 | -825.772 | -766.926 |
| Adj_R2 | 0.234 | 0.191 | 0.216 | 0.235 | 0.190 | 0.216 | 0.240 | 0.194 | 0.222 | 0.240 | 0.195 | 0.223 |

*Notes:* Note. Robust standard errors in parentheses. Control variables include Age, Male, Extraversion, Agreeableness, Conscientiousness, Neuroticism, Openness. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 8 (p. 53) — Heterogeneity effects (Experiment I, only conditions using AI)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness | (7) Overall | (8) Novelty | (9) Usefulness | (10) Overall | (11) Novelty | (12) Usefulness |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ChatGPT4.0*Education | 0.261† | 0.322† | 0.304† |  |  |  |  |  |  |  |  |  |
| ChatGPT4.0*Education (SE) | (0.155) | (0.186) | (0.167) |  |  |  |  |  |  |  |  |  |
| ChatGPT4.0*Work Experience |  |  |  | 0.165 | 0.048 | 0.146 |  |  |  |  |  |  |
| ChatGPT4.0*Work Experience (SE) |  |  |  | (0.236) | (0.305) | (0.258) |  |  |  |  |  |  |
| ChatGPT4.0*IQ |  |  |  |  |  |  | -0.051 | -0.067 | -0.052 |  |  |  |
| ChatGPT4.0*IQ (SE) |  |  |  |  |  |  | (0.050) | (0.055) | (0.055) |  |  |  |
| ChatGPT4.0*AI Use Frequency |  |  |  |  |  |  |  |  |  | -0.146† | -0.173* | -0.136† |
| ChatGPT4.0*AI Use Frequency (SE) |  |  |  |  |  |  |  |  |  | (0.076) | (0.088) | (0.082) |
| ChatGPT4.0 | -0.680 | -0.785 | -0.812 | 0.158 | 0.329 | 0.188 | 1.051 | 1.399 | 1.088 | 0.602* | 0.778** | 0.598* |
| ChatGPT4.0 (SE) | (0.547) | (0.660) | (0.596) | (0.164) | (0.217) | (0.174) | (0.799) | (0.864) | (0.891) | (0.241) | (0.281) | (0.254) |
| Education | -0.251† | -0.224 | -0.296† | -0.074 | -0.010 | -0.091 | -0.059 | 0.012 | -0.076 | -0.069 | -0.001 | -0.086 |
| Education (SE) | (0.142) | (0.176) | (0.155) | (0.079) | (0.100) | (0.087) | (0.080) | (0.102) | (0.089) | (0.077) | (0.097) | (0.086) |
| Work Experience | 0.040 | -0.031 | -0.021 | -0.038 | -0.040 | -0.086 | 0.113 | 0.062 | 0.055 | 0.073 | 0.009 | 0.013 |
| Work Experience (SE) | (0.138) | (0.174) | (0.150) | (0.202) | (0.254) | (0.222) | (0.152) | (0.196) | (0.164) | (0.138) | (0.175) | (0.149) |
| IQ | 0.087*** | 0.085** | 0.070* | 0.081** | 0.081** | 0.064* | 0.106** | 0.109** | 0.089* | 0.088*** | 0.085** | 0.070* |
| IQ (SE) | (0.025) | (0.028) | (0.028) | (0.026) | (0.029) | (0.029) | (0.039) | (0.040) | (0.044) | (0.024) | (0.027) | (0.028) |
| AI Use Frequency | 0.079* | 0.076 | 0.089* | 0.080* | 0.082† | 0.091* | 0.088* | 0.087† | 0.099* | 0.157* | 0.169* | 0.163* |
| AI Use Frequency (SE) | (0.039) | (0.046) | (0.041) | (0.039) | (0.047) | (0.042) | (0.039) | (0.046) | (0.041) | (0.061) | (0.069) | (0.066) |
| Intercept | 5.924*** | 4.358*** | 6.984*** | 5.364*** | 3.609*** | 6.314*** | 5.114*** | 3.349*** | 6.068*** | 4.937*** | 3.158*** | 5.919*** |
| Intercept (SE) | (0.989) | (1.066) | (1.114) | (0.807) | (0.923) | (0.895) | (0.879) | (0.975) | (0.981) | (0.816) | (0.939) | (0.914) |
| Control | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 352 | 352 | 352 | 352 | 352 | 352 | 352 | 352 | 352 | 352 | 352 | 352 |
| BIC | 1072.419 | 1229.617 | 1118.638 | 1075.603 | 1233.179 | 1122.678 | 1074.782 | 1231.766 | 1121.811 | 1071.191 | 1228.757 | 1119.277 |
| Log pseudolikelihood | -486.369 | -564.968 | -509.478 | -487.960 | -566.748 | -511.498 | -487.550 | -566.042 | -511.065 | -485.755 | -564.538 | -509.798 |
| Adj_R2 | 0.098 | 0.098 | 0.105 | 0.089 | 0.089 | 0.095 | 0.091 | 0.093 | 0.097 | 0.101 | 0.100 | 0.103 |

*Notes:* Note. Robust standard errors in parentheses. Control variables include Age, Male, Extraversion, Agreeableness, Conscientiousness, Neuroticism, Openness. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 9 (p. 54) — Heterogeneity effects (Experiment II, including Human condition)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness | (7) Overall | (8) Novelty | (9) Usefulness | (10) Overall | (11) Novelty | (12) Usefulness |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Training*Education | 0.032 | -0.063 | 0.062 |  |  |  |  |  |  |  |  |  |
| Training*Education (SE) | (0.077) | (0.086) | (0.079) |  |  |  |  |  |  |  |  |  |
| Training*Work Experience |  |  |  | 0.005 | -0.148 | 0.032 |  |  |  |  |  |  |
| Training*Work Experience (SE) |  |  |  | (0.144) | (0.163) | (0.147) |  |  |  |  |  |  |
| Training*IQ |  |  |  |  |  |  | -0.057† | -0.039 | -0.064* |  |  |  |
| Training*IQ (SE) |  |  |  |  |  |  | (0.031) | (0.034) | (0.029) |  |  |  |
| Training*AI Use Frequency |  |  |  |  |  |  |  |  |  | 0.042 | 0.008 | 0.019 |
| Training*AI Use Frequency (SE) |  |  |  |  |  |  |  |  |  | (0.039) | (0.045) | (0.038) |
| Training | 0.091 | 0.527 | -0.032 | 0.214* | 0.340** | 0.197† | 1.104* | 0.901† | 1.208** | 0.115 | 0.263† | 0.165 |
| Training (SE) | (0.315) | (0.352) | (0.318) | (0.099) | (0.111) | (0.103) | (0.491) | (0.547) | (0.459) | (0.131) | (0.144) | (0.133) |
| ChatGPT | 0.776*** | 0.782*** | 0.723*** | 0.776*** | 0.785*** | 0.722*** | 0.768*** | 0.779*** | 0.714*** | 0.770*** | 0.782*** | 0.720*** |
| ChatGPT (SE) | (0.081) | (0.091) | (0.083) | (0.081) | (0.091) | (0.083) | (0.081) | (0.092) | (0.083) | (0.081) | (0.091) | (0.083) |
| Education | 0.015 | 0.097† | 0.017 | 0.025 | 0.076 | 0.037 | 0.018 | 0.071 | 0.028 | 0.028 | 0.077 | 0.038 |
| Education (SE) | (0.050) | (0.059) | (0.050) | (0.045) | (0.052) | (0.045) | (0.045) | (0.053) | (0.045) | (0.045) | (0.053) | (0.046) |
| Work Experience | -0.040 | -0.008 | 0.012 | -0.044 | 0.049 | -0.005 | -0.063 | -0.017 | -0.017 | -0.043 | -0.003 | 0.006 |
| Work Experience (SE) | (0.094) | (0.112) | (0.106) | (0.106) | (0.124) | (0.118) | (0.094) | (0.113) | (0.105) | (0.094) | (0.112) | (0.106) |
| IQ | 0.049*** | 0.059*** | 0.041** | 0.049*** | 0.059*** | 0.041** | 0.068*** | 0.073*** | 0.062*** | 0.049*** | 0.060*** | 0.041** |
| IQ (SE) | (0.014) | (0.014) | (0.014) | (0.014) | (0.014) | (0.014) | (0.017) | (0.017) | (0.017) | (0.014) | (0.014) | (0.014) |
| AI Use Frequency | 0.043* | 0.057** | 0.029 | 0.043* | 0.057** | 0.029 | 0.042* | 0.056** | 0.028 | 0.028 | 0.054* | 0.022 |
| AI Use Frequency (SE) | (0.019) | (0.021) | (0.019) | (0.019) | (0.021) | (0.019) | (0.019) | (0.021) | (0.019) | (0.024) | (0.026) | (0.024) |
| Intercept | 4.094*** | 3.029*** | 4.498*** | 4.047*** | 3.123*** | 4.405*** | 3.697*** | 2.879*** | 4.013*** | 4.010*** | 3.115*** | 4.389*** |
| Intercept (SE) | (0.656) | (0.728) | (0.656) | (0.651) | (0.731) | (0.642) | (0.646) | (0.735) | (0.639) | (0.656) | (0.738) | (0.644) |
| Control | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 |
| BIC | 1651.464 | 1799.403 | 1684.900 | 1651.631 | 1799.039 | 1685.446 | 1647.368 | 1798.281 | 1680.384 | 1650.476 | 1799.882 | 1685.278 |
| Log pseudolikelihood | -774.065 | -848.035 | -790.783 | -774.149 | -847.853 | -791.056 | -772.017 | -847.474 | -788.525 | -773.571 | -848.274 | -790.973 |
| Adj_R2 | 0.246 | 0.227 | 0.212 | 0.245 | 0.227 | 0.211 | 0.250 | 0.228 | 0.218 | 0.247 | 0.226 | 0.212 |

*Notes:* Note. Robust standard errors in parentheses. Control variables include Age, Male, Extraversion, Agreeableness, Conscientiousness, Neuroticism, Openness. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 10 (p. 55) — Heterogeneity effects (Experiment II, only conditions using AI)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness | (7) Overall | (8) Novelty | (9) Usefulness | (10) Overall | (11) Novelty | (12) Usefulness |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Training*Education | 0.022 | -0.059 | 0.034 |  |  |  |  |  |  |  |  |  |
| Training*Education (SE) | (0.093) | (0.101) | (0.092) |  |  |  |  |  |  |  |  |  |
| Training*Work Experience |  |  |  | 0.178 | 0.004 | 0.217 |  |  |  |  |  |  |
| Training*Work Experience (SE) |  |  |  | (0.170) | (0.192) | (0.173) |  |  |  |  |  |  |
| Training*IQ |  |  |  |  |  |  | -0.092* | -0.071 | -0.085* |  |  |  |
| Training*IQ (SE) |  |  |  |  |  |  | (0.040) | (0.043) | (0.039) |  |  |  |
| Training*AI Use Frequency |  |  |  |  |  |  |  |  |  | 0.037 | -0.015 | 0.015 |
| Training*AI Use Frequency (SE) |  |  |  |  |  |  |  |  |  | (0.043) | (0.049) | (0.042) |
| Training | 0.129 | 0.510 | 0.080 | 0.149 | 0.279* | 0.129 | 1.656* | 1.386* | 1.548* | 0.128 | 0.316* | 0.174 |
| Training (SE) | (0.373) | (0.405) | (0.366) | (0.103) | (0.115) | (0.106) | (0.648) | (0.696) | (0.621) | (0.137) | (0.150) | (0.141) |
| ChatGPT4.0 | 0.173* | 0.215* | 0.144† | 0.162* | 0.213* | 0.130 | 0.178* | 0.217* | 0.149† | 0.174* | 0.213* | 0.145† |
| ChatGPT4.0 (SE) | (0.077) | (0.088) | (0.078) | (0.078) | (0.088) | (0.079) | (0.077) | (0.087) | (0.078) | (0.077) | (0.088) | (0.078) |
| Education | 0.049 | 0.112 | 0.080 | 0.058 | 0.083 | 0.094 | 0.034 | 0.063 | 0.073 | 0.061 | 0.082 | 0.097† |
| Education (SE) | (0.075) | (0.081) | (0.071) | (0.058) | (0.065) | (0.058) | (0.059) | (0.066) | (0.057) | (0.059) | (0.065) | (0.058) |
| Work Experience | -0.240* | -0.233 | -0.184 | -0.340* | -0.228 | -0.307* | -0.298** | -0.270† | -0.240† | -0.245* | -0.225 | -0.189 |
| Work Experience (SE) | (0.117) | (0.144) | (0.131) | (0.140) | (0.174) | (0.151) | (0.113) | (0.145) | (0.126) | (0.118) | (0.144) | (0.131) |
| IQ | 0.050** | 0.061** | 0.036* | 0.051** | 0.063** | 0.037* | 0.104*** | 0.104*** | 0.086** | 0.050** | 0.063** | 0.036* |
| IQ (SE) | (0.019) | (0.020) | (0.018) | (0.018) | (0.019) | (0.018) | (0.030) | (0.030) | (0.031) | (0.018) | (0.019) | (0.018) |
| AI Use Frequency | 0.040† | 0.057* | 0.023 | 0.039† | 0.056* | 0.022 | 0.039† | 0.056* | 0.022 | 0.022 | 0.064† | 0.016 |
| AI Use Frequency (SE) | (0.022) | (0.025) | (0.021) | (0.022) | (0.025) | (0.021) | (0.022) | (0.025) | (0.021) | (0.029) | (0.033) | (0.030) |
| Intercept | 5.789*** | 4.811*** | 6.157*** | 5.764*** | 4.955*** | 6.111*** | 4.771*** | 4.215*** | 5.181*** | 5.684*** | 4.975*** | 6.055*** |
| Intercept (SE) | (0.881) | (0.982) | (0.882) | (0.857) | (0.976) | (0.838) | (0.914) | (1.042) | (0.919) | (0.862) | (0.977) | (0.839) |
| Control | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 |
| BIC | 1106.054 | 1208.101 | 1115.312 | 1104.945 | 1208.450 | 1113.739 | 1098.931 | 1205.140 | 1109.397 | 1105.376 | 1208.354 | 1115.332 |
| Log pseudolikelihood | -504.591 | -555.615 | -509.220 | -504.037 | -555.789 | -508.434 | -501.030 | -554.135 | -506.263 | -504.252 | -555.742 | -509.231 |
| Adj_R2 | 0.072 | 0.078 | 0.049 | 0.075 | 0.077 | 0.052 | 0.088 | 0.084 | 0.062 | 0.074 | 0.077 | 0.048 |

*Notes:* Note. Robust standard errors in parentheses. Control variables include Age, Male, Extraversion, Agreeableness, Conscientiousness, Neuroticism, Openness. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 11 (p. 56) — Perception of Human-AI Collaboration (Experiment II, including Human condition)

Cells found on the page: 60/60 (table_cells).

|  | (1) Continue Using AI | (2) Continue Using AI | (3) Creative Self-efficacy | (4) Creative Self-efficacy | (5) Employability | (6) Employability | (7) Career Anxiety | (8) Career Anxiety | (9) Fatigue | (10) Fatigue |
|---|---|---|---|---|---|---|---|---|---|---|
| Training |  | 0.265* |  | 0.234* |  | 0.320** |  | -0.044 |  | 0.027 |
| Training (SE) |  | (0.111) |  | (0.109) |  | (0.112) |  | (0.194) |  | (0.128) |
| ChatGPT | 0.113 | -0.027 | 0.244* | 0.121 | 0.083 | -0.086 | -0.043 | -0.020 | -0.511*** | -0.525*** |
| ChatGPT (SE) | (0.095) | (0.117) | (0.110) | (0.126) | (0.104) | (0.122) | (0.170) | (0.196) | (0.119) | (0.139) |
| Age | 0.004 | 0.004 | 0.010 | 0.009 | 0.009 | 0.009 | -0.002 | -0.002 | -0.004 | -0.004 |
| Age (SE) | (0.010) | (0.010) | (0.011) | (0.011) | (0.010) | (0.009) | (0.016) | (0.016) | (0.012) | (0.012) |
| Male | 0.084 | 0.089 | -0.015 | -0.011 | 0.102 | 0.108 | -0.227 | -0.228 | 0.198 | 0.198 |
| Male (SE) | (0.097) | (0.097) | (0.102) | (0.102) | (0.105) | (0.104) | (0.178) | (0.178) | (0.123) | (0.123) |
| Education | 0.031 | 0.034 | -0.046 | -0.043 | 0.066 | 0.070 | 0.089 | 0.089 | 0.115 | 0.115 |
| Education (SE) | (0.062) | (0.060) | (0.060) | (0.059) | (0.063) | (0.062) | (0.105) | (0.105) | (0.075) | (0.075) |
| Work Experience | -0.057 | -0.076 | 0.315* | 0.298† | 0.234† | 0.211 | -0.411† | -0.408† | -0.140 | -0.142 |
| Work Experience (SE) | (0.145) | (0.143) | (0.159) | (0.159) | (0.133) | (0.134) | (0.219) | (0.219) | (0.156) | (0.156) |
| IQ | -0.016 | -0.016 | -0.047* | -0.047* | -0.019 | -0.018 | -0.037 | -0.037 | 0.018 | 0.019 |
| IQ (SE) | (0.020) | (0.020) | (0.020) | (0.021) | (0.018) | (0.019) | (0.029) | (0.029) | (0.027) | (0.027) |
| Extraversion | 0.058 | 0.057 | 0.185* | 0.185* | 0.193* | 0.192* | -0.061 | -0.061 | -0.032 | -0.032 |
| Extraversion (SE) | (0.082) | (0.081) | (0.092) | (0.092) | (0.097) | (0.096) | (0.147) | (0.148) | (0.116) | (0.116) |
| Agreeableness | 0.090 | 0.102 | -0.337* | -0.326* | 0.020 | 0.035 | -0.028 | -0.030 | -0.126 | -0.125 |
| Agreeableness (SE) | (0.128) | (0.125) | (0.132) | (0.131) | (0.154) | (0.151) | (0.217) | (0.217) | (0.151) | (0.151) |
| Conscientiousness | 0.242* | 0.233* | -0.075 | -0.082 | 0.277* | 0.267* | 0.139 | 0.141 | 0.009 | 0.008 |
| Conscientiousness (SE) | (0.112) | (0.109) | (0.103) | (0.101) | (0.116) | (0.115) | (0.177) | (0.176) | (0.146) | (0.146) |
| Neuroticism | 0.056 | 0.059 | -0.188† | -0.185† | 0.008 | 0.013 | 0.262 | 0.261 | 0.164 | 0.164 |
| Neuroticism (SE) | (0.101) | (0.100) | (0.112) | (0.111) | (0.118) | (0.118) | (0.181) | (0.181) | (0.126) | (0.126) |
| Openness | 0.150 | 0.148 | 1.043*** | 1.041*** | 0.423*** | 0.421*** | -0.051 | -0.051 | -0.020 | -0.020 |
| Openness (SE) | (0.094) | (0.093) | (0.109) | (0.109) | (0.105) | (0.106) | (0.165) | (0.166) | (0.116) | (0.116) |
| AI Use Frequency | 0.074** | 0.067* | 0.068* | 0.061* | 0.011 | 0.002 | 0.008 | 0.010 | -0.041 | -0.042 |
| AI Use Frequency (SE) | (0.027) | (0.027) | (0.027) | (0.028) | (0.027) | (0.027) | (0.047) | (0.048) | (0.032) | (0.032) |
| Intercept | 3.822*** | 3.818*** | 2.789** | 2.785** | 1.476† | 1.471† | 4.059** | 4.060** | 3.898*** | 3.897*** |
| Intercept (SE) | (0.828) | (0.824) | (0.893) | (0.884) | (0.830) | (0.833) | (1.370) | (1.370) | (0.985) | (0.987) |
| Obs. | 322 | 322 | 322 | 322 | 322 | 322 | 322 | 322 | 322 | 322 |
| BIC | 836.506 | 836.287 | 876.306 | 877.949 | 868.126 | 865.910 | 1191.870 | 1197.591 | 941.997 | 947.728 |
| Log Pseudolikelihood | -380.719 | -377.722 | -400.619 | -398.553 | -396.528 | -392.533 | -558.400 | -558.374 | -433.464 | -433.442 |
| Adj_R2 | 0.085 | 0.099 | 0.426 | 0.432 | 0.262 | 0.278 | 0.008 | 0.005 | 0.073 | 0.070 |

*Notes:* Note: Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 12 (p. 57) — Perception of Human-AI Collaboration (Experiment II, only conditions using AI)

Cells found on the page: 60/60 (table_cells).

|  | (1) Continue Using AI | (2) Continue Using AI | (3) Creative Self-efficacy | (4) Creative Self-efficacy | (5) Employability | (6) Employability | (7) Career Anxiety | (8) Career Anxiety | (9) Fatigue | (10) Fatigue |
|---|---|---|---|---|---|---|---|---|---|---|
| Training |  | 0.260* |  | 0.194† |  | 0.293** |  | -0.080 |  | -0.014 |
| Training (SE) |  | (0.110) |  | (0.109) |  | (0.112) |  | (0.198) |  | (0.127) |
| ChatGPT4.0 | 0.228* | 0.214† | 0.264* | 0.253* | 0.360** | 0.345** | 0.077 | 0.081 | -0.082 | -0.081 |
| ChatGPT4.0 (SE) | (0.114) | (0.112) | (0.109) | (0.108) | (0.113) | (0.111) | (0.199) | (0.200) | (0.124) | (0.125) |
| Age | 0.002 | 0.002 | 0.007 | 0.007 | 0.009 | 0.009 | 0.009 | 0.009 | -0.015 | -0.015 |
| Age (SE) | (0.013) | (0.013) | (0.013) | (0.013) | (0.011) | (0.011) | (0.019) | (0.019) | (0.014) | (0.014) |
| Male | 0.033 | 0.036 | -0.082 | -0.079 | 0.133 | 0.136 | -0.173 | -0.174 | 0.072 | 0.071 |
| Male (SE) | (0.122) | (0.120) | (0.116) | (0.116) | (0.123) | (0.122) | (0.207) | (0.208) | (0.140) | (0.140) |
| Education | 0.096 | 0.098 | -0.007 | -0.005 | 0.066 | 0.069 | 0.075 | 0.074 | 0.098 | 0.098 |
| Education (SE) | (0.087) | (0.083) | (0.069) | (0.067) | (0.081) | (0.079) | (0.127) | (0.127) | (0.101) | (0.101) |
| Work Experience | -0.005 | -0.036 | 0.282 | 0.259 | 0.253† | 0.219 | -0.426 | -0.417 | -0.063 | -0.061 |
| Work Experience (SE) | (0.183) | (0.180) | (0.175) | (0.177) | (0.147) | (0.149) | (0.275) | (0.275) | (0.175) | (0.174) |
| IQ | 0.012 | 0.011 | -0.030 | -0.031 | 0.006 | 0.004 | 0.003 | 0.003 | -0.018 | -0.018 |
| IQ (SE) | (0.027) | (0.028) | (0.024) | (0.025) | (0.024) | (0.025) | (0.039) | (0.040) | (0.037) | (0.037) |
| Extraversion | 0.070 | 0.066 | 0.339*** | 0.336*** | 0.265* | 0.261* | -0.000 | 0.001 | -0.157 | -0.157 |
| Extraversion (SE) | (0.102) | (0.101) | (0.096) | (0.097) | (0.113) | (0.110) | (0.178) | (0.179) | (0.141) | (0.141) |
| Agreeableness | 0.103 | 0.124 | -0.396** | -0.380** | -0.114 | -0.090 | -0.096 | -0.103 | -0.197 | -0.198 |
| Agreeableness (SE) | (0.146) | (0.140) | (0.132) | (0.131) | (0.180) | (0.177) | (0.263) | (0.264) | (0.176) | (0.176) |
| Conscientiousness | 0.267† | 0.252† | 0.067 | 0.055 | 0.326* | 0.308* | 0.152 | 0.157 | 0.057 | 0.058 |
| Conscientiousness (SE) | (0.153) | (0.149) | (0.105) | (0.104) | (0.145) | (0.145) | (0.228) | (0.227) | (0.184) | (0.185) |
| Neuroticism | -0.024 | -0.022 | -0.233† | -0.232† | -0.001 | 0.001 | 0.263 | 0.263 | 0.263† | 0.263† |
| Neuroticism (SE) | (0.129) | (0.126) | (0.122) | (0.121) | (0.150) | (0.149) | (0.236) | (0.236) | (0.158) | (0.159) |
| Openness | 0.117 | 0.112 | 0.860*** | 0.855*** | 0.467*** | 0.461*** | 0.010 | 0.012 | 0.051 | 0.052 |
| Openness (SE) | (0.114) | (0.113) | (0.120) | (0.120) | (0.123) | (0.124) | (0.195) | (0.195) | (0.134) | (0.134) |
| AI Use Frequency | 0.063† | 0.054† | 0.067* | 0.060* | 0.003 | -0.007 | 0.012 | 0.015 | -0.028 | -0.028 |
| AI Use Frequency (SE) | (0.032) | (0.032) | (0.030) | (0.030) | (0.031) | (0.031) | (0.057) | (0.058) | (0.035) | (0.035) |
| Intercept | 3.328** | 3.241** | 2.565** | 2.501* | 0.972 | 0.875 | 2.885 | 2.911 | 4.393*** | 4.397*** |
| Intercept (SE) | (1.097) | (1.093) | (0.985) | (0.977) | (1.088) | (1.113) | (1.870) | (1.872) | (1.106) | (1.114) |
| Obs. | 214 | 214 | 214 | 214 | 214 | 214 | 214 | 214 | 214 | 214 |
| BIC | 581.126 | 580.963 | 558.073 | 560.040 | 578.675 | 576.897 | 814.315 | 819.508 | 627.942 | 633.295 |
| Log Pseudolikelihood | -255.684 | -252.920 | -244.158 | -242.458 | -254.458 | -250.887 | -372.279 | -372.192 | -279.092 | -279.086 |
| Adj_R2 | 0.092 | 0.111 | 0.464 | 0.470 | 0.306 | 0.326 | -0.024 | -0.028 | 0.065 | 0.060 |

*Notes:* Note: Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 13-1 (p. 58) — Pattern Analysis (Experiment I)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness |
|---|---|---|---|
| Type1 | 0.667** | 0.669** | 0.708*** |
| Type1 (SE) | (0.205) | (0.247) | (0.213) |
| Type2 | 0.492* | 0.349 | 0.554** |
| Type2 (SE) | (0.198) | (0.228) | (0.205) |
| ChatGPT4.0 | 0.236* | 0.380** | 0.247* |
| ChatGPT4.0 (SE) | (0.110) | (0.138) | (0.116) |
| Age | -0.002 | 0.004 | -0.007 |
| Age (SE) | (0.012) | (0.015) | (0.013) |
| Male | 0.074 | 0.034 | 0.112 |
| Male (SE) | (0.125) | (0.155) | (0.138) |
| Education | -0.059 | -0.007 | -0.070 |
| Education (SE) | (0.077) | (0.099) | (0.085) |
| Work Experience | 0.146 | 0.096 | 0.095 |
| Work Experience (SE) | (0.141) | (0.181) | (0.153) |
| IQ | 0.066** | 0.064* | 0.047† |
| IQ (SE) | (0.023) | (0.026) | (0.026) |
| Extraversion | 0.003 | 0.004 | 0.012 |
| Extraversion (SE) | (0.092) | (0.115) | (0.099) |
| Agreeableness | -0.111 | -0.180 | -0.252* |
| Agreeableness (SE) | (0.111) | (0.132) | (0.119) |
| Conscientiousness | 0.025 | 0.054 | 0.067 |
| Conscientiousness (SE) | (0.117) | (0.139) | (0.128) |
| Neuroticism | -0.022 | -0.061 | -0.065 |
| Neuroticism (SE) | (0.087) | (0.114) | (0.094) |
| Openness | 0.107 | 0.268† | 0.079 |
| Openness (SE) | (0.121) | (0.144) | (0.127) |
| AI Use Frequency | 0.053 | 0.052 | 0.062 |
| AI Use Frequency (SE) | (0.038) | (0.047) | (0.039) |
| Intercept | 5.355*** | 3.857*** | 6.309*** |
| Intercept (SE) | (0.809) | (0.918) | (0.884) |
| Task | Yes | Yes | Yes |
| Obs. | 350 | 350 | 350 |
| BIC | 1064.108 | 1224.509 | 1110.065 |
| Log Pseudolikelihood | -479.333 | -559.533 | -502.311 |
| Adj_R2 | 0.120 | 0.109 | 0.126 |

*Notes:* Note. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 13-2 (p. 59) — Pattern Analysis (Experiment II)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness |
|---|---|---|---|
| Type1 | 1.011*** | 1.029*** | 0.823*** |
| Type1 (SE) | (0.209) | (0.233) | (0.198) |
| Type2 | 0.768*** | 0.776*** | 0.581** |
| Type2 (SE) | (0.206) | (0.229) | (0.194) |
| Training | 0.082 | 0.165† | 0.083 |
| Training (SE) | (0.089) | (0.097) | (0.092) |
| ChatGPT4.0 | 0.146† | 0.187* | 0.118 |
| ChatGPT4.0 (SE) | (0.075) | (0.085) | (0.077) |
| Age | 0.002 | 0.004 | -0.006 |
| Age (SE) | (0.008) | (0.010) | (0.010) |
| Male | 0.067 | 0.094 | 0.042 |
| Male (SE) | (0.080) | (0.094) | (0.081) |
| Education | 0.058 | 0.083 | 0.095 |
| Education (SE) | (0.058) | (0.064) | (0.058) |
| Work Experience | -0.240* | -0.237† | -0.175 |
| Work Experience (SE) | (0.109) | (0.139) | (0.126) |
| IQ | 0.033† | 0.045* | 0.021 |
| IQ (SE) | (0.017) | (0.019) | (0.017) |
| Extraversion | 0.098 | 0.092 | 0.085 |
| Extraversion (SE) | (0.072) | (0.076) | (0.074) |
| Agreeableness | 0.002 | 0.013 | -0.003 |
| Agreeableness (SE) | (0.110) | (0.122) | (0.116) |
| Conscientiousness | -0.055 | -0.134 | 0.006 |
| Conscientiousness (SE) | (0.079) | (0.094) | (0.078) |
| Neuroticism | -0.061 | -0.051 | -0.079 |
| Neuroticism (SE) | (0.092) | (0.108) | (0.096) |
| Openness | -0.085 | -0.027 | -0.139 |
| Openness (SE) | (0.079) | (0.093) | (0.087) |
| AI Use Frequency | 0.032 | 0.056* | 0.010 |
| AI Use Frequency (SE) | (0.021) | (0.025) | (0.021) |
| Intercept | 4.847*** | 3.967*** | 5.457*** |
| Intercept (SE) | (0.867) | (0.980) | (0.847) |
| Task | Yes | Yes | Yes |
| Obs. | 416 | 416 | 416 |
| BIC | 1055.545 | 1158.693 | 1074.296 |
| Log Pseudolikelihood | -476.512 | -528.086 | -485.887 |
| Adj_R2 | 0.134 | 0.139 | 0.087 |

*Notes:* Note. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 14 (p. 60) — Two-sample T Test with Equal Variances (Experiment II)

Cells found on the page: 40/40 (table_cells).

| Variables | ChatGPT Only N | ChatGPT Only Mean | ChatGPT+Training N | ChatGPT+Training Mean | MeanDiff |
|---|---|---|---|---|---|
| Interactive Round | 201 | 6.174 | 215 | 7.837 | -1.663*** |
| Total Prompt Length | 201 | 347.403 | 215 | 451.214 | -103.811*** |
| First Prompt Length | 201 | 95.209 | 215 | 120.912 | -25.703*** |
| JS divergence | 201 | 0.513 | 215 | 0.491 | 0.022*** |
| Question Diversity | 201 | 5.259 | 215 | 5.735 | -0.476** |
| Question Depth | 201 | 5.861 | 215 | 6.474 | -0.614*** |
| Question Clarity | 201 | 6.592 | 215 | 7.126 | -0.534*** |
| Feedback | 201 | 3.388 | 215 | 4.898 | -1.510*** |

### Table 15-1 (p. 61) — Utilization Rate (Experiment I)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| Utilization Rate sq |  | -4.139*** |  | -4.301*** |  | -3.984*** |
| Utilization Rate sq (SE) |  | (0.839) |  | (0.981) |  | (0.911) |
| Utilization Rate | 1.666*** | 6.561*** | 1.604*** | 6.690*** | 1.740*** | 6.452*** |
| Utilization Rate (SE) | (0.266) | (1.083) | (0.323) | (1.250) | (0.275) | (1.175) |
| ChatGPT4.0 | 0.143 | 0.058 | 0.257* | 0.168 | 0.157 | 0.075 |
| ChatGPT4.0 (SE) | (0.098) | (0.095) | (0.128) | (0.128) | (0.106) | (0.103) |
| Age | -0.005 | -0.005 | 0.003 | 0.003 | -0.010 | -0.010 |
| Age (SE) | (0.011) | (0.010) | (0.013) | (0.013) | (0.013) | (0.011) |
| Male | 0.026 | -0.010 | -0.017 | -0.055 | 0.064 | 0.029 |
| Male (SE) | (0.122) | (0.115) | (0.154) | (0.147) | (0.135) | (0.129) |
| Education | 0.031 | 0.005 | 0.095 | 0.068 | 0.021 | -0.004 |
| Education (SE) | (0.070) | (0.065) | (0.091) | (0.088) | (0.080) | (0.075) |
| Work Experience | 0.125 | 0.189 | 0.057 | 0.124 | 0.075 | 0.137 |
| Work Experience (SE) | (0.130) | (0.120) | (0.169) | (0.160) | (0.138) | (0.129) |
| IQ | 0.050* | 0.032† | 0.048* | 0.030 | 0.031 | 0.014 |
| IQ (SE) | (0.020) | (0.019) | (0.024) | (0.024) | (0.022) | (0.021) |
| Extraversion | -0.090 | -0.083 | -0.104 | -0.097 | -0.081 | -0.074 |
| Extraversion (SE) | (0.087) | (0.084) | (0.112) | (0.111) | (0.093) | (0.090) |
| Agreeableness | -0.092 | -0.096 | -0.140 | -0.144 | -0.237* | -0.240* |
| Agreeableness (SE) | (0.099) | (0.094) | (0.120) | (0.119) | (0.108) | (0.105) |
| Conscientiousness | 0.050 | 0.083 | 0.100 | 0.134 | 0.088 | 0.120 |
| Conscientiousness (SE) | (0.107) | (0.101) | (0.131) | (0.129) | (0.117) | (0.111) |
| Neuroticism | -0.028 | -0.024 | -0.062 | -0.059 | -0.071 | -0.068 |
| Neuroticism (SE) | (0.086) | (0.081) | (0.115) | (0.109) | (0.094) | (0.090) |
| Openness | 0.175 | 0.203† | 0.321* | 0.350* | 0.155 | 0.181† |
| Openness (SE) | (0.113) | (0.108) | (0.143) | (0.140) | (0.115) | (0.109) |
| AI Use Frequency | 0.076* | 0.040 | 0.075† | 0.038 | 0.086* | 0.052 |
| AI Use Frequency (SE) | (0.035) | (0.033) | (0.044) | (0.043) | (0.037) | (0.036) |
| Intercept | 4.587*** | 3.644*** | 2.923** | 1.943* | 5.550*** | 4.642*** |
| Intercept (SE) | (0.724) | (0.728) | (0.896) | (0.973) | (0.796) | (0.791) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 350 | 350 | 350 | 350 | 350 | 350 |
| BIC | 1016.490 | 984.747 | 1196.242 | 1178.272 | 1065.051 | 1040.899 |
| Log Pseudolikelihood | -458.452 | -439.652 | -548.328 | -536.415 | -482.733 | -467.728 |
| Adj_R2 | 0.221 | 0.299 | 0.167 | 0.219 | 0.221 | 0.283 |

*Notes:* Note. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 15-2 (p. 62) — Utilization Rate (Experiment II)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| Utilization Rate sq |  | -2.190** |  | -2.880** |  | -1.921* |
| Utilization Rate sq (SE) |  | (0.834) |  | (0.915) |  | (0.880) |
| Utilization Rate | 0.635** | 3.217** | 0.481† | 3.876** | 0.710** | 2.974** |
| Utilization Rate (SE) | (0.233) | (1.074) | (0.254) | (1.182) | (0.235) | (1.138) |
| Training | 0.182* | 0.109 | 0.277** | 0.182† | 0.161† | 0.098 |
| Training (SE) | (0.085) | (0.092) | (0.095) | (0.099) | (0.087) | (0.097) |
| ChatGPT4.0 | 0.166* | 0.128 | 0.209* | 0.159† | 0.130† | 0.097 |
| ChatGPT4.0 (SE) | (0.078) | (0.078) | (0.089) | (0.088) | (0.078) | (0.079) |
| Age | 0.002 | 0.002 | 0.003 | 0.004 | -0.005 | -0.004 |
| Age (SE) | (0.010) | (0.010) | (0.011) | (0.011) | (0.012) | (0.012) |
| Male | 0.068 | 0.046 | 0.093 | 0.064 | 0.042 | 0.022 |
| Male (SE) | (0.084) | (0.083) | (0.097) | (0.097) | (0.083) | (0.082) |
| Education | 0.047 | 0.029 | 0.075 | 0.051 | 0.080 | 0.065 |
| Education (SE) | (0.058) | (0.057) | (0.064) | (0.063) | (0.057) | (0.057) |
| Work Experience | -0.259* | -0.248* | -0.247† | -0.232 | -0.211 | -0.201 |
| Work Experience (SE) | (0.117) | (0.117) | (0.144) | (0.144) | (0.133) | (0.134) |
| IQ | 0.057** | 0.052** | 0.069*** | 0.062** | 0.042* | 0.037* |
| IQ (SE) | (0.018) | (0.019) | (0.019) | (0.019) | (0.018) | (0.018) |
| Extraversion | 0.046 | 0.028 | 0.043 | 0.020 | 0.036 | 0.021 |
| Extraversion (SE) | (0.070) | (0.069) | (0.075) | (0.073) | (0.070) | (0.068) |
| Agreeableness | -0.019 | -0.014 | -0.010 | -0.003 | -0.017 | -0.013 |
| Agreeableness (SE) | (0.113) | (0.111) | (0.126) | (0.122) | (0.115) | (0.113) |
| Conscientiousness | -0.082 | -0.057 | -0.160† | -0.127 | -0.022 | -0.000 |
| Conscientiousness (SE) | (0.080) | (0.080) | (0.094) | (0.095) | (0.079) | (0.081) |
| Neuroticism | -0.075 | -0.095 | -0.070 | -0.097 | -0.084 | -0.101 |
| Neuroticism (SE) | (0.091) | (0.090) | (0.109) | (0.108) | (0.093) | (0.092) |
| Openness | -0.042 | -0.046 | 0.012 | 0.006 | -0.094 | -0.098 |
| Openness (SE) | (0.081) | (0.081) | (0.095) | (0.094) | (0.089) | (0.088) |
| AI Use Frequency | 0.042† | 0.040† | 0.066** | 0.064** | 0.020 | 0.019 |
| AI Use Frequency (SE) | (0.022) | (0.021) | (0.025) | (0.025) | (0.021) | (0.021) |
| Intercept | 5.092*** | 4.657*** | 4.340*** | 3.768*** | 5.458*** | 5.076*** |
| Intercept (SE) | (0.831) | (0.838) | (0.954) | (0.952) | (0.813) | (0.823) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 416 | 416 | 416 | 416 | 416 | 416 |
| BIC | 1068.264 | 1063.846 | 1172.370 | 1164.273 | 1074.718 | 1072.860 |
| Log Pseudolikelihood | -485.886 | -480.662 | -537.940 | -530.876 | -489.113 | -485.169 |
| Adj_R2 | 0.097 | 0.117 | 0.100 | 0.127 | 0.075 | 0.090 |

*Notes:* Note. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Figure 1 (p. 63) — Experimental Design for Experiment I

A figure demonstrating the experimental design of the first experiment.

### Figure 2 (p. 63) — Experimental Design for Experiment II

A figure demonstrating the experimental design of the second experiment.

### Figure 3 (p. 64) — Performance Distribution for Experiment I

A chart showing performance distributions across different conditions for Experiment I.

### Figure 4 (p. 65) — Performance Distribution for Experiment II

A chart showing performance distributions across different conditions for Experiment II.

### Figure 5-1 (p. 66) — Domin analysis for Table 2

Charts presenting dominance analysis for variables without explicit numbers in annotations.

### Figure 5-2 (p. 66) — Domin analysis for Table 3

Charts presenting dominance analysis for variables without explicit numbers in annotations.

### Figure 5-3 (p. 67) — Domin analysis for Table 4

Charts presenting dominance analysis for variables without explicit numbers in annotations.

### Figure 5-4 (p. 67) — Domin analysis for Table 5

Charts presenting dominance analysis for variables without explicit numbers in annotations.

### Figure 6 (p. 68) — ANOVA Analysis of Performance across Task Structures (Experiment II)

Analysis of variances showing no significant differences without explicit numbers.

### Figure 7 (p. 69) — Coefficient Plot for Interaction Indicators (Experiment I & Experiment II)

Plot of coefficients for standardizing variables without explicitly printed numeric values.

### Numbers stated in the text

- p. 18 ✓ “The participants have an average age of 26.79, with males constituting 41.1% of the sample.” — Age and gender of participants in Experiment I
- p. 18 ✓ “Education is high, 96% possessing at least an undergraduate degree.” — Education level of participants in Experiment I
- p. 18 ✓ “AI Use Frequency shows an average of 2.57, with 16.1% never having used AI and a mere 14.5% using it daily.” — AI usage frequency among participants in Experiment I
- p. 20 ✓ “The sample exhibited an average age of 26.2 years and a male representation of 35.58%.” — Age and gender of participants in Experiment II
- p. 20 ✓ “The educational level was high, with an average score of 3.83, suggesting advanced academic qualifications among participants.” — Education level score in Experiment II
- p. 20 ✓ “AI Use Frequency shows an average of 2.40, with 23% never having used AI and a mere 13.2% using it daily.” — AI usage frequency among participants in Experiment II
- p. 21 ✓ “Specifically, Model 2 indicates a significant enhancement in overall quality when AI is utilized (β = 1.232, p < .001).” — Effect of AI utilization on overall quality in Experiment I
- p. 21 ✓ “Crucially, the contribution of AI to the models is substantial, as denoted by the change in R-squared values: 0.208 for overall quality, 0.142 for novelty, and 0.187 for usefulness.” — Change in R-squared values for performance dimensions by AI
- p. 21 ✓ “In contrast, human factors such as IQ, education show a relatively small contribution to these models, with R-squared values of 0.028, 0.050, and 0.031, respectively.” — Change in R-squared values by human factors
- p. 22 ✓ “Notably, ChatGPT4.0 exhibits a statistically significant positive effect on Overall (β = 0.246, p < .05), Novelty (β = 0.355, p < .01), and Usefulness (β = 0.265, p < .05).” — Effect size of ChatGPT4.0 on performance dimensions
- p. 22 ✓ “These changes are 0.012 for overall, 0.016 for novelty, and 0.012 for usefulness, indicating a limited contribution to the explained variance in task performance.” — R-squared changes for advanced AI model
- p. 24 ✓ “Notably, Training shows statistically significant positive effects on Overall (β = 0.215, p < .01), Novelty (β = 0.280, p < .01), and Usefulness (β = 0.210, p < .05).” — Effect size of training on task performance using AI
- p. 25 ✓ “Taking the Overall dimension as an example in Figure 5-1, in scenarios comparing tasks with and without AI assistance, technological factors (i.e., use of ChatGPT) contributed 81% to the model’s explanatory power (as detailed in Table 7-1 in Appendix F” — Technological factors' contribution to explanatory power in overall model
- p. 25 ✓ “In contrast, human factors (e.g., Edu, IQ, Personality, etc) accounted for less than 20% under in these scenarios” — Human factors' contribution to explanatory power
- p. 25 ✓ “However, when training was considered in Figure 5-3, the contribution of technological factors slightly decreased but remained substantial at 58% (see Table 7-3 in Appendix F” — Technological factors' contribution to explanatory power including training
- p. 25 ✓ “In scenarios where AI is consistently used across tasks in Figure 5-2, the contribution of technological factors (such as the advancement of AI models) to the model’s explanatory power was only 10.9% (see Table 7-2 in Appendix F” — Technological factors' contribution when AI consistently used
- p. 25 ✓ “Here, human elements like IQ took a central role, with IQ contributing 33% and AI Use Frequency 15.9%.” — Human factors' contribution when AI consistently used
- p. 25 ✓ “Further, after incorporating training in Figure 5-4, the contribution of technological factors further declined to 8.5%.” — Technological factors' contribution declining with training
- p. 25 ✓ “Human factors still held a central position, with IQ contributing 20.5% and Training 15.8% (as detailed in Table 7-4 in Appendix F” — Human factors' contribution including training
- p. 27 ✓ “In the HH condition, the estimated population correlation (ρ) is 0.387, suggesting high task performance consistency, with a narrow 80% CV [0.387, 0.387], reflecting a robust true correlation estimate.” — Correlation representing performance consistency without AI
- p. 27 ✓ “The AA condition showed a ρ of 0.299, indicating meaningful consistency shaped by AI, with a narrow 80% CV [0.299, 0.299].” — Correlation representing performance consistency with AI
- p. 27 ✓ “Contrastingly, the Cross condition ρ of 0.073 points to a significant decline in consistency when alternating between AI-assisted and independent tasks, with a wider 80% CV [-0.119, 0.264] including zero, signifying the lack of consistency in the true correlation estimate.” — Correlation representing performance consistency crossing conditions
- p. 28 ✓ “The interaction between ChatGPT and AI Use Frequency demonstrated a marginally significant impact, particularly at the 10% level (β = 0.120, p < .10 for Overall; β = 0.131, p < .10 for Novelty; β = 0.140, p < .10 for Usefulness).” — Effect of ChatGPT and AI frequency interaction on performance
- p. 29 ✓ “The interaction between these two showed negative coefficients across various dimensions (β = -0.146, p < .10 for Overall; β = -0.173, p < .05 for Novelty; β = -0.136, p < .10 for Usefulness).” — Effect of ChatGPT4.0 and AI frequency interaction on performance
- p. 29 ✓ “Specifically, the interaction between Training and IQ significantly affected task performance in the Novelty (β = -0.057, p < .1) and Usefulness (β = -0.064, p < .05) dimensions.” — Effect of training and IQ interaction on novelty and usefulness
- p. 30 ✓ “In tasks involving AI, the interaction of Training and IQ again showed a negative impact, particularly in enhancing task performance for Novelty (β = -0.092, p < .05) and Usefulness (β = -0.085, p < .05).” — Effect of training and IQ interaction on AI-enhanced performance
- p. 31 ✓ “However, employing AI was found to significantly reduce the level of fatigue experienced by participants while performing tasks (β = -0.525, p < .001), suggesting that AI’s presence may alleviate the cognitive load associated with task execution.” — Effect of AI on participant fatigue
- p. 31 ✓ “Training, on the other hand, exhibited a positive influence on participants’ motivation to continue using AI (β = 0.265, p < .05), their self-efficacy in performing creative tasks (β = 0.234, p < .05) and their perceived employability (β = 0.320, p < .01).” — Effect of training on perceptions of AI collaboration
- p. 32 ✓ “The results highlighted that the use of a more advanced AI model positively influenced participants’ motivation to continue using AI (β = 0.214, p < .1), their creative self-efficacy (β = 0.253, p < .05), and their perceived employability (β = 0.345, p < .01).” — Effect of advanced AI on perceptions of collaboration
- p. 35 ✓ “In Experiment I, the inflection points of the utilization rate were identified as 79.3% for Overall, 77.8% for Novelty, and 81.8% for Usefulness (see Table 15-1).” — Optimal utilization rates in Experiment I
- p. 35 ✓ “In Experiment II, the inflection points were observed at 73.4% for Overall, 67.3% for Novelty, and 77.4% for Usefulness (see Table 15-2).” — Optimal utilization rates in Experiment II

## c. The estimates mapped to the estimands

### est_t2_overall — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Overall quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_overall_main | main | Table 2, col (2) Overall, row ChatGPT | OLS regression with controls |  |  |  |  |  |  | 496 | 1.232*** | 1.232 | regression_coefficient | score | 0.116 |  |  | <0.001 |  |  | p. 47 ✓ “\| ChatGPT \|  \| 1.232*** \|” | p. 21 ✓ “Specifically, Model 2 indicates a significant enhancement in overall quality when AI is utilized (β = 1.232, p < .001).” |

*Why est_t2_overall_main is the main estimate:* Quoted in text as the main effect of AI on overall quality.

### est_t2_novelty — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Novelty, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_novelty_main | main | Table 2, col (4) Novelty, row ChatGPT | OLS regression with controls |  |  |  |  |  |  | 496 | 1.206*** | 1.206 | regression_coefficient | score | 0.136 |  |  | <0.001 |  |  | p. 47 ✓ “\| ChatGPT \|  \| 1.232*** \|  \| 1.206*** \|” |  |

*Why est_t2_novelty_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t2_usefulness — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Usefulness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_usefulness_main | main | Table 2, col (6) Usefulness, row ChatGPT | OLS regression with controls |  |  |  |  |  |  | 496 | 1.251*** | 1.251 | regression_coefficient | score | 0.128 |  |  | <0.001 |  |  | p. 47 ✓ “\| ChatGPT \|  \| 1.232*** \|  \| 1.206*** \|  \| 1.251*** \|” |  |

*Why est_t2_usefulness_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t3_overall — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Overall quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_overall_main | main | Table 3, col (2) Overall, row ChatGPT4.0 | OLS regression with controls |  |  |  |  |  |  | 352 | 0.246* | 0.246 | regression_coefficient | score | 0.109 |  |  | <0.05 |  |  | p. 48 ✓ “\| ChatGPT4.0 \|  \| 0.246* \|” | p. 22 ✓ “Notably, ChatGPT4.0 exhibits a statistically significant positive effect on Overall (β = 0.246, p < .05)” |

*Why est_t3_overall_main is the main estimate:* Quoted in text as the main effect of ChatGPT 4.0 on overall quality.

### est_t3_novelty — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Novelty, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_novelty_main | main | Table 3, col (4) Novelty, row ChatGPT4.0 | OLS regression with controls |  |  |  |  |  |  | 352 | 0.355** | 0.355 | regression_coefficient | score | 0.136 |  |  | <0.01 |  |  | p. 48 ✓ “\| ChatGPT4.0 \|  \| 0.246* \|  \| 0.355** \|” | p. 22 ✓ “Novelty (β = 0.355, p < .01)” |

*Why est_t3_novelty_main is the main estimate:* Quoted in text as the main effect of ChatGPT 4.0 on novelty.

### est_t3_usefulness — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Usefulness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_usefulness_main | main | Table 3, col (6) Usefulness, row ChatGPT4.0 | OLS regression with controls |  |  |  |  |  |  | 352 | 0.265* | 0.265 | regression_coefficient | score | 0.116 |  |  | <0.05 |  |  | p. 48 ✓ “\| ChatGPT4.0 \|  \| 0.246* \|  \| 0.355** \|  \| 0.265* \|” | p. 22 ✓ “Usefulness (β = 0.265, p < .05)” |

*Why est_t3_usefulness_main is the main estimate:* Quoted in text as the main effect of ChatGPT 4.0 on usefulness.

### est_t4_ai_overall — In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Overall quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_ai_overall_main | main | Table 4, col (3) Overall, row ChatGPT | OLS regression with controls, including training |  |  |  |  |  |  | 638 | 0.776*** | 0.776 | regression_coefficient | score | 0.081 |  |  | <0.001 |  |  | p. 49 ✓ “\| ChatGPT \|  \| 0.888*** \| 0.776*** \|” |  |

*Why est_t4_ai_overall_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t4_ai_novelty — In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Novelty, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_ai_novelty_main | main | Table 4, col (6) Novelty, row ChatGPT | OLS regression with controls, including training |  |  |  |  |  |  | 638 | 0.784*** | 0.784 | regression_coefficient | score | 0.091 |  |  | <0.001 |  |  | p. 49 ✓ “\| ChatGPT \|  \| 0.888*** \| 0.776*** \|  \| 0.930*** \| 0.784*** \|” |  |

*Why est_t4_ai_novelty_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t4_ai_usefulness — In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Usefulness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_ai_usefulness_main | main | Table 4, col (9) Usefulness, row ChatGPT | OLS regression with controls, including training |  |  |  |  |  |  | 638 | 0.722*** | 0.722 | regression_coefficient | score | 0.083 |  |  | <0.001 |  |  | p. 49 ✓ “\| ChatGPT \|  \| 0.888*** \| 0.776*** \|  \| 0.930*** \| 0.784*** \|  \| 0.831*** \| 0.722*** \|” |  |

*Why est_t4_ai_usefulness_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t4_train_overall — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Overall quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_train_overall_main | main | Table 5, col (3) Overall, row Training | OLS regression with controls |  |  |  |  |  |  | 426 | 0.215** | 0.215 | regression_coefficient | score | 0.082 |  |  | <0.01 |  |  | p. 50 ✓ “\| Training \|  \|  \| 0.215** \|” | p. 24 ✓ “Notably, Training shows statistically significant positive effects on Overall (β = 0.215, p < .01)” |

*Why est_t4_train_overall_main is the main estimate:* Quoted in text as the main effect of Training on overall quality.

### est_t4_train_novelty — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Novelty, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_train_novelty_main | main | Table 5, col (6) Novelty, row Training | OLS regression with controls |  |  |  |  |  |  | 426 | 0.280** | 0.28 | regression_coefficient | score | 0.091 |  |  | <0.01 |  |  | p. 50 ✓ “\| Training \|  \|  \| 0.215** \|  \|  \| 0.280** \|” | p. 24 ✓ “Novelty (β = 0.280, p < .01)” |

*Why est_t4_train_novelty_main is the main estimate:* Quoted in text as the main effect of Training on novelty.

### est_t4_train_usefulness — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Usefulness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_train_usefulness_main | main | Table 5, col (9) Usefulness, row Training | OLS regression with controls |  |  |  |  |  |  | 426 | 0.210* | 0.21 | regression_coefficient | score | 0.084 |  |  | <0.05 |  |  | p. 50 ✓ “\| Training \|  \|  \| 0.215** \|  \|  \| 0.280** \|  \|  \| 0.210* \|” | p. 24 ✓ “Usefulness (β = 0.210, p < .05)” |

*Why est_t4_train_usefulness_main is the main estimate:* Quoted in text as the main effect of Training on usefulness.

### est_t5_ai40_overall — In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Overall quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_ai40_overall_main | main | Table 5, col (3) Overall, row ChatGPT4.0 | OLS regression with controls |  |  |  |  |  |  | 426 | 0.174* | 0.174 | regression_coefficient | score | 0.077 |  |  | <0.05 |  |  | p. 50 ✓ “\| ChatGPT4.0 \|  \| 0.185* \| 0.174* \|” |  |

*Why est_t5_ai40_overall_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t5_ai40_novelty — In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Novelty, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_ai40_novelty_main | main | Table 5, col (6) Novelty, row ChatGPT4.0 | OLS regression with controls |  |  |  |  |  |  | 426 | 0.213* | 0.213 | regression_coefficient | score | 0.088 |  |  | <0.05 |  |  | p. 50 ✓ “\| ChatGPT4.0 \|  \| 0.185* \| 0.174* \|  \| 0.228* \| 0.213* \|” |  |

*Why est_t5_ai40_novelty_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t5_ai40_usefulness — In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Usefulness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_ai40_usefulness_main | main | Table 5, col (9) Usefulness, row ChatGPT4.0 | OLS regression with controls |  |  |  |  |  |  | 426 | 0.145† | 0.145 | regression_coefficient | score | 0.078 |  |  | <0.1 |  |  | p. 50 ✓ “\| ChatGPT4.0 \|  \| 0.185* \| 0.174* \|  \| 0.228* \| 0.213* \|  \| 0.156† \| 0.145† \|” |  |

*Why est_t5_ai40_usefulness_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t6_consistency — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Performance consistency, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_consistency_main | main | Table 6, col ρ, row Cross | Schmidt-Hunter random-effects meta-analysis |  |  |  |  |  |  | 296 | 0.073 | 0.073 | other | correlation |  | [-0.119, 0.264] |  |  |  |  | p. 51 ✓ “\| Cross \| 0.058 \| 0.192 \| 0.073 \|” | p. 27 ✓ “Contrastingly, the Cross condition ρ of 0.073 points to a significant decline in consistency” |

*Why est_t6_consistency_main is the main estimate:* Quoted in text as the main correlation for Cross condition representing consistency.

### est_t7_overall_edu — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Overall quality, for by Education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_overall_edu_main | main | Table 7, col (1) Overall, row ChatGPT*Education | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.029 | 0.029 | interaction | score | 0.162 |  |  |  |  |  | p. 52 ✓ “\| ChatGPT*Education \| 0.029 \|” |  |

*Why est_t7_overall_edu_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t7_novelty_edu — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Novelty, for by Education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_novelty_edu_main | main | Table 7, col (2) Novelty, row ChatGPT*Education | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.108 | 0.108 | interaction | score | 0.168 |  |  |  |  |  | p. 52 ✓ “\| ChatGPT*Education \| 0.029 \| 0.108 \|” |  |

*Why est_t7_novelty_edu_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t7_usefulness_edu — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Usefulness, for by Education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_usefulness_edu_main | main | Table 7, col (3) Usefulness, row ChatGPT*Education | OLS regression with interaction term |  |  |  |  |  |  | 496 | -0.008 | -0.008 | interaction | score | 0.169 |  |  |  |  |  | p. 52 ✓ “\| ChatGPT*Education \| 0.029 \| 0.108 \| -0.008 \|” |  |

*Why est_t7_usefulness_edu_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t7_overall_we — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Overall quality, for by Work Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_overall_we_main | main | Table 7, col (4) Overall, row ChatGPT*Work Experience | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.150 | 0.15 | interaction | score | 0.237 |  |  |  |  |  | p. 52 ✓ “\| ChatGPT*Work Experience \|  \|  \|  \| 0.150 \|” |  |

*Why est_t7_overall_we_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t7_novelty_we — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Novelty, for by Work Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_novelty_we_main | main | Table 7, col (5) Novelty, row ChatGPT*Work Experience | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.098 | 0.098 | interaction | score | 0.275 |  |  |  |  |  | p. 52 ✓ “\| ChatGPT*Work Experience \|  \|  \|  \| 0.150 \| 0.098 \|” |  |

*Why est_t7_novelty_we_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t7_usefulness_we — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Usefulness, for by Work Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_usefulness_we_main | main | Table 7, col (6) Usefulness, row ChatGPT*Work Experience | OLS regression with interaction term |  |  |  |  |  |  | 496 | -0.030 | -0.03 | interaction | score | 0.261 |  |  |  |  |  | p. 52 ✓ “\| ChatGPT*Work Experience \|  \|  \|  \| 0.150 \| 0.098 \| -0.030 \|” |  |

*Why est_t7_usefulness_we_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t7_overall_iq — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Overall quality, for by IQ

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_overall_iq_main | main | Table 7, col (7) Overall, row ChatGPT*IQ | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.073 | 0.073 | interaction | score | 0.046 |  |  |  |  |  | p. 52 ✓ “\| ChatGPT*IQ \|  \|  \|  \|  \|  \|  \| 0.073 \|” |  |

*Why est_t7_overall_iq_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t7_novelty_iq — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Novelty, for by IQ

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_novelty_iq_main | main | Table 7, col (8) Novelty, row ChatGPT*IQ | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.068 | 0.068 | interaction | score | 0.047 |  |  |  |  |  | p. 52 ✓ “\| ChatGPT*IQ \|  \|  \|  \|  \|  \|  \| 0.073 \| 0.068 \|” |  |

*Why est_t7_novelty_iq_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t7_usefulness_iq — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Usefulness, for by IQ

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_usefulness_iq_main | main | Table 7, col (9) Usefulness, row ChatGPT*IQ | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.075 | 0.075 | interaction | score | 0.049 |  |  |  |  |  | p. 52 ✓ “\| ChatGPT*IQ \|  \|  \|  \|  \|  \|  \| 0.073 \| 0.068 \| 0.075 \|” |  |

*Why est_t7_usefulness_iq_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t7_overall_aiuse — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Overall quality, for by AI Use Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_overall_aiuse_main | main | Table 7, col (10) Overall, row ChatGPT*AI Use Frequency | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.120† | 0.12 | interaction | score | 0.071 |  |  | <0.1 |  |  | p. 52 ✓ “\| ChatGPT*AI Use Frequency \|  \|  \|  \|  \|  \|  \|  \|  \|  \| 0.120† \|” | p. 28 ✓ “The interaction between ChatGPT and AI Use Frequency demonstrated a marginally significant impact... (β = 0.120, p < .10 for Overall” |

*Why est_t7_overall_aiuse_main is the main estimate:* Quoted in text as the main interaction effect of AI Use Frequency on overall quality.

### est_t7_novelty_aiuse — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Novelty, for by AI Use Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_novelty_aiuse_main | main | Table 7, col (11) Novelty, row ChatGPT*AI Use Frequency | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.131 | 0.131 | interaction | score | 0.08 |  |  |  |  |  | p. 52 ✓ “\| ChatGPT*AI Use Frequency \|  \|  \|  \|  \|  \|  \|  \|  \|  \| 0.120† \| 0.131 \|” | p. 28 ✓ “β = 0.131, p < .10 for Novelty” |

*Why est_t7_novelty_aiuse_main is the main estimate:* Quoted in text as the main interaction effect of AI Use Frequency on novelty.

### est_t7_usefulness_aiuse — In Experiment I tasks, ChatGPT (pooled) versus Human (Experiment I) on Usefulness, for by AI Use Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t7_usefulness_aiuse_main | main | Table 7, col (12) Usefulness, row ChatGPT*AI Use Frequency | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.140† | 0.14 | interaction | score | 0.078 |  |  | <0.1 |  |  | p. 52 ✓ “\| ChatGPT*AI Use Frequency \|  \|  \|  \|  \|  \|  \|  \|  \|  \| 0.120† \| 0.131 \| 0.140† \|” | p. 28 ✓ “β = 0.140, p < .10 for Usefulness” |

*Why est_t7_usefulness_aiuse_main is the main estimate:* Quoted in text as the main interaction effect of AI Use Frequency on usefulness.

### est_t8_overall_edu — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Overall quality, for by Education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_overall_edu_main | main | Table 8, col (1) Overall, row ChatGPT4.0*Education | OLS regression with interaction term |  |  |  |  |  |  | 352 | 0.261† | 0.261 | interaction | score | 0.155 |  |  | <0.1 |  |  | p. 53 ✓ “\| ChatGPT4.0*Education \| 0.261† \|” |  |

*Why est_t8_overall_edu_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t8_novelty_edu — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Novelty, for by Education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_novelty_edu_main | main | Table 8, col (2) Novelty, row ChatGPT4.0*Education | OLS regression with interaction term |  |  |  |  |  |  | 352 | 0.322† | 0.322 | interaction | score | 0.186 |  |  | <0.1 |  |  | p. 53 ✓ “\| ChatGPT4.0*Education \| 0.261† \| 0.322† \|” |  |

*Why est_t8_novelty_edu_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t8_usefulness_edu — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Usefulness, for by Education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_usefulness_edu_main | main | Table 8, col (3) Usefulness, row ChatGPT4.0*Education | OLS regression with interaction term |  |  |  |  |  |  | 352 | 0.304† | 0.304 | interaction | score | 0.167 |  |  | <0.1 |  |  | p. 53 ✓ “\| ChatGPT4.0*Education \| 0.261† \| 0.322† \| 0.304† \|” |  |

*Why est_t8_usefulness_edu_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t8_overall_we — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Overall quality, for by Work Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_overall_we_main | main | Table 8, col (4) Overall, row ChatGPT4.0*Work Experience | OLS regression with interaction term |  |  |  |  |  |  | 352 | 0.165 | 0.165 | interaction | score | 0.236 |  |  |  |  |  | p. 53 ✓ “\| ChatGPT4.0*Work Experience \|  \|  \|  \| 0.165 \|” |  |

*Why est_t8_overall_we_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t8_novelty_we — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Novelty, for by Work Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_novelty_we_main | main | Table 8, col (5) Novelty, row ChatGPT4.0*Work Experience | OLS regression with interaction term |  |  |  |  |  |  | 352 | 0.048 | 0.048 | interaction | score | 0.305 |  |  |  |  |  | p. 53 ✓ “\| ChatGPT4.0*Work Experience \|  \|  \|  \| 0.165 \| 0.048 \|” |  |

*Why est_t8_novelty_we_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t8_usefulness_we — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Usefulness, for by Work Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_usefulness_we_main | main | Table 8, col (6) Usefulness, row ChatGPT4.0*Work Experience | OLS regression with interaction term |  |  |  |  |  |  | 352 | 0.146 | 0.146 | interaction | score | 0.258 |  |  |  |  |  | p. 53 ✓ “\| ChatGPT4.0*Work Experience \|  \|  \|  \| 0.165 \| 0.048 \| 0.146 \|” |  |

*Why est_t8_usefulness_we_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t8_overall_iq — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Overall quality, for by IQ

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_overall_iq_main | main | Table 8, col (7) Overall, row ChatGPT4.0*IQ | OLS regression with interaction term |  |  |  |  |  |  | 352 | -0.051 | -0.051 | interaction | score | 0.05 |  |  |  |  |  | p. 53 ✓ “\| ChatGPT4.0*IQ \|  \|  \|  \|  \|  \|  \| -0.051 \|” |  |

*Why est_t8_overall_iq_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t8_novelty_iq — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Novelty, for by IQ

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_novelty_iq_main | main | Table 8, col (8) Novelty, row ChatGPT4.0*IQ | OLS regression with interaction term |  |  |  |  |  |  | 352 | -0.067 | -0.067 | interaction | score | 0.055 |  |  |  |  |  | p. 53 ✓ “\| ChatGPT4.0*IQ \|  \|  \|  \|  \|  \|  \| -0.051 \| -0.067 \|” |  |

*Why est_t8_novelty_iq_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t8_usefulness_iq — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Usefulness, for by IQ

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_usefulness_iq_main | main | Table 8, col (9) Usefulness, row ChatGPT4.0*IQ | OLS regression with interaction term |  |  |  |  |  |  | 352 | -0.052 | -0.052 | interaction | score | 0.055 |  |  |  |  |  | p. 53 ✓ “\| ChatGPT4.0*IQ \|  \|  \|  \|  \|  \|  \| -0.051 \| -0.067 \| -0.052 \|” |  |

*Why est_t8_usefulness_iq_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t8_overall_aiuse — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Overall quality, for by AI Use Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_overall_aiuse_main | main | Table 8, col (10) Overall, row ChatGPT4.0*AI Use Frequency | OLS regression with interaction term |  |  |  |  |  |  | 352 | -0.146† | -0.146 | interaction | score | 0.076 |  |  | <0.1 |  |  | p. 53 ✓ “\| ChatGPT4.0*AI Use Frequency \|  \|  \|  \|  \|  \|  \|  \|  \|  \| -0.146† \|” | p. 29 ✓ “The interaction between these two showed negative coefficients across various dimensions (β = -0.146, p < .10 for Overall” |

*Why est_t8_overall_aiuse_main is the main estimate:* Quoted in text as the main interaction effect of AI Use Frequency and advanced AI.

### est_t8_novelty_aiuse — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Novelty, for by AI Use Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_novelty_aiuse_main | main | Table 8, col (11) Novelty, row ChatGPT4.0*AI Use Frequency | OLS regression with interaction term |  |  |  |  |  |  | 352 | -0.173* | -0.173 | interaction | score | 0.088 |  |  | <0.05 |  |  | p. 53 ✓ “\| ChatGPT4.0*AI Use Frequency \|  \|  \|  \|  \|  \|  \|  \|  \|  \| -0.146† \| -0.173* \|” | p. 29 ✓ “β = -0.173, p < .05 for Novelty” |

*Why est_t8_novelty_aiuse_main is the main estimate:* Quoted in text as the main interaction effect of AI Use Frequency and advanced AI.

### est_t8_usefulness_aiuse — In Experiment I tasks, ChatGPT 4.0 versus ChatGPT 3.5 on Usefulness, for by AI Use Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t8_usefulness_aiuse_main | main | Table 8, col (12) Usefulness, row ChatGPT4.0*AI Use Frequency | OLS regression with interaction term |  |  |  |  |  |  | 352 | -0.136† | -0.136 | interaction | score | 0.082 |  |  | <0.1 |  |  | p. 53 ✓ “\| ChatGPT4.0*AI Use Frequency \|  \|  \|  \|  \|  \|  \|  \|  \|  \| -0.146† \| -0.173* \| -0.136† \|” | p. 29 ✓ “β = -0.136, p < .10 for Usefulness” |

*Why est_t8_usefulness_aiuse_main is the main estimate:* Quoted in text as the main interaction effect of AI Use Frequency and advanced AI.

### est_t9_overall_edu — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Overall quality, for by Education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_overall_edu_main | main | Table 9, col (1) Overall, row Training*Education | OLS regression with interaction term |  |  |  |  |  |  | 638 | 0.032 | 0.032 | interaction | score | 0.077 |  |  |  |  |  | p. 54 ✓ “\| Training*Education \| 0.032 \|” |  |

*Why est_t9_overall_edu_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t9_novelty_edu — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Novelty, for by Education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_novelty_edu_main | main | Table 9, col (2) Novelty, row Training*Education | OLS regression with interaction term |  |  |  |  |  |  | 638 | -0.063 | -0.063 | interaction | score | 0.086 |  |  |  |  |  | p. 54 ✓ “\| Training*Education \| 0.032 \| -0.063 \|” |  |

*Why est_t9_novelty_edu_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t9_usefulness_edu — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Usefulness, for by Education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_usefulness_edu_main | main | Table 9, col (3) Usefulness, row Training*Education | OLS regression with interaction term |  |  |  |  |  |  | 638 | 0.062 | 0.062 | interaction | score | 0.079 |  |  |  |  |  | p. 54 ✓ “\| Training*Education \| 0.032 \| -0.063 \| 0.062 \|” |  |

*Why est_t9_usefulness_edu_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t9_overall_we — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Overall quality, for by Work Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_overall_we_main | main | Table 9, col (4) Overall, row Training*Work Experience | OLS regression with interaction term |  |  |  |  |  |  | 638 | 0.005 | 0.005 | interaction | score | 0.144 |  |  |  |  |  | p. 54 ✓ “\| Training*Work Experience \|  \|  \|  \| 0.005 \|” |  |

*Why est_t9_overall_we_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t9_novelty_we — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Novelty, for by Work Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_novelty_we_main | main | Table 9, col (5) Novelty, row Training*Work Experience | OLS regression with interaction term |  |  |  |  |  |  | 638 | -0.148 | -0.148 | interaction | score | 0.163 |  |  |  |  |  | p. 54 ✓ “\| Training*Work Experience \|  \|  \|  \| 0.005 \| -0.148 \|” |  |

*Why est_t9_novelty_we_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t9_usefulness_we — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Usefulness, for by Work Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_usefulness_we_main | main | Table 9, col (6) Usefulness, row Training*Work Experience | OLS regression with interaction term |  |  |  |  |  |  | 638 | 0.032 | 0.032 | interaction | score | 0.147 |  |  |  |  |  | p. 54 ✓ “\| Training*Work Experience \|  \|  \|  \| 0.005 \| -0.148 \| 0.032 \|” |  |

*Why est_t9_usefulness_we_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t9_overall_iq — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Overall quality, for by IQ

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_overall_iq_main | main | Table 9, col (7) Overall, row Training*IQ | OLS regression with interaction term |  |  |  |  |  |  | 638 | -0.057† | -0.057 | interaction | score | 0.031 |  |  | <0.1 |  |  | p. 54 ✓ “\| Training*IQ \|  \|  \|  \|  \|  \|  \| -0.057† \|” |  |

*Why est_t9_overall_iq_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t9_novelty_iq — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Novelty, for by IQ

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_novelty_iq_main | main | Table 9, col (8) Novelty, row Training*IQ | OLS regression with interaction term |  |  |  |  |  |  | 638 | -0.039 | -0.039 | interaction | score | 0.034 |  |  |  |  |  | p. 54 ✓ “\| Training*IQ \|  \|  \|  \|  \|  \|  \| -0.057† \| -0.039 \|” | p. 29 ✓ “Novelty (β = -0.057, p < .1)” |

*Why est_t9_novelty_iq_main is the main estimate:* Quoted in text as the main interaction effect of Training and IQ on novelty.

### est_t9_usefulness_iq — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Usefulness, for by IQ

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_usefulness_iq_main | main | Table 9, col (9) Usefulness, row Training*IQ | OLS regression with interaction term |  |  |  |  |  |  | 638 | -0.064* | -0.064 | interaction | score | 0.029 |  |  | <0.05 |  |  | p. 54 ✓ “\| Training*IQ \|  \|  \|  \|  \|  \|  \| -0.057† \| -0.039 \| -0.064* \|” | p. 29 ✓ “Usefulness (β = -0.064, p < .05)” |

*Why est_t9_usefulness_iq_main is the main estimate:* Quoted in text as the main interaction effect of Training and IQ on usefulness.

### est_t9_overall_aiuse — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Overall quality, for by AI Use Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_overall_aiuse_main | main | Table 9, col (10) Overall, row Training*AI Use Frequency | OLS regression with interaction term |  |  |  |  |  |  | 638 | 0.042 | 0.042 | interaction | score | 0.039 |  |  |  |  |  | p. 54 ✓ “\| Training*AI Use Frequency \|  \|  \|  \|  \|  \|  \|  \|  \|  \| 0.042 \|” |  |

*Why est_t9_overall_aiuse_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t9_novelty_aiuse — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Novelty, for by AI Use Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_novelty_aiuse_main | main | Table 9, col (11) Novelty, row Training*AI Use Frequency | OLS regression with interaction term |  |  |  |  |  |  | 638 | 0.008 | 0.008 | interaction | score | 0.045 |  |  |  |  |  | p. 54 ✓ “\| Training*AI Use Frequency \|  \|  \|  \|  \|  \|  \|  \|  \|  \| 0.042 \| 0.008 \|” |  |

*Why est_t9_novelty_aiuse_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t9_usefulness_aiuse — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Usefulness, for by AI Use Frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t9_usefulness_aiuse_main | main | Table 9, col (12) Usefulness, row Training*AI Use Frequency | OLS regression with interaction term |  |  |  |  |  |  | 638 | 0.019 | 0.019 | interaction | score | 0.038 |  |  |  |  |  | p. 54 ✓ “\| Training*AI Use Frequency \|  \|  \|  \|  \|  \|  \|  \|  \|  \| 0.042 \| 0.008 \| 0.019 \|” |  |

*Why est_t9_usefulness_aiuse_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t11_ai_continue — In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Motivation to continue using AI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t11_ai_continue_main | main | Table 11, col (2) Continue Using AI, row ChatGPT | OLS regression with controls |  |  |  |  |  |  | 322 | -0.027 | -0.027 | regression_coefficient | score | 0.117 |  |  |  |  |  | p. 56 ✓ “\| ChatGPT \| 0.113 \| -0.027 \|” |  |

*Why est_t11_ai_continue_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t11_ai_creativese — In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Creative self-efficacy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t11_ai_creativese_main | main | Table 11, col (4) Creative Self-efficacy, row ChatGPT | OLS regression with controls |  |  |  |  |  |  | 322 | 0.121 | 0.121 | regression_coefficient | score | 0.126 |  |  |  |  |  | p. 56 ✓ “\| ChatGPT \| 0.113 \| -0.027 \| 0.244* \| 0.121 \|” |  |

*Why est_t11_ai_creativese_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t11_ai_employable — In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Perceived employability, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t11_ai_employable_main | main | Table 11, col (6) Employability, row ChatGPT | OLS regression with controls |  |  |  |  |  |  | 322 | -0.086 | -0.086 | regression_coefficient | score | 0.122 |  |  |  |  |  | p. 56 ✓ “\| ChatGPT \| 0.113 \| -0.027 \| 0.244* \| 0.121 \| 0.083 \| -0.086 \|” |  |

*Why est_t11_ai_employable_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t11_ai_anxiety — In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Career anxiety, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t11_ai_anxiety_main | main | Table 11, col (8) Career Anxiety, row ChatGPT | OLS regression with controls |  |  |  |  |  |  | 322 | -0.020 | -0.02 | regression_coefficient | score | 0.196 |  |  |  |  |  | p. 56 ✓ “\| ChatGPT \| 0.113 \| -0.027 \| 0.244* \| 0.121 \| 0.083 \| -0.086 \| -0.043 \| -0.020 \|” |  |

*Why est_t11_ai_anxiety_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t11_ai_fatigue — In Experiment II tasks, ChatGPT Only versus Human (Experiment II) on Fatigue, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t11_ai_fatigue_main | main | Table 11, col (10) Fatigue, row ChatGPT | OLS regression with controls |  |  |  |  |  |  | 322 | -0.525*** | -0.525 | regression_coefficient | score | 0.139 |  |  | <0.001 |  |  | p. 56 ✓ “\| ChatGPT \| 0.113 \| -0.027 \| 0.244* \| 0.121 \| 0.083 \| -0.086 \| -0.043 \| -0.020 \| -0.511*** \| -0.525*** \|” | p. 31 ✓ “employing AI was found to significantly reduce the level of fatigue experienced by participants while performing tasks (β = -0.525, p < .001)” |

*Why est_t11_ai_fatigue_main is the main estimate:* Quoted in text as the main effect of AI on fatigue.

### est_t11_train_continue — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Motivation to continue using AI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t11_train_continue_main | main | Table 11, col (2) Continue Using AI, row Training | OLS regression with controls |  |  |  |  |  |  | 322 | 0.265* | 0.265 | regression_coefficient | score | 0.111 |  |  | <0.05 |  |  | p. 56 ✓ “\| Training \|  \| 0.265* \|” | p. 31 ✓ “Training, on the other hand, exhibited a positive influence on participants’ motivation to continue using AI (β = 0.265, p < .05)” |

*Why est_t11_train_continue_main is the main estimate:* Quoted in text as the main effect of Training on motivation to continue using AI.

### est_t11_train_creativese — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Creative self-efficacy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t11_train_creativese_main | main | Table 11, col (4) Creative Self-efficacy, row Training | OLS regression with controls |  |  |  |  |  |  | 322 | 0.234* | 0.234 | regression_coefficient | score | 0.109 |  |  | <0.05 |  |  | p. 56 ✓ “\| Training \|  \| 0.265* \|  \| 0.234* \|” | p. 31 ✓ “their self-efficacy in performing creative tasks (β = 0.234, p < .05)” |

*Why est_t11_train_creativese_main is the main estimate:* Quoted in text as the main effect of Training on creative self-efficacy.

### est_t11_train_employable — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Perceived employability, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t11_train_employable_main | main | Table 11, col (6) Employability, row Training | OLS regression with controls |  |  |  |  |  |  | 322 | 0.320** | 0.32 | regression_coefficient | score | 0.112 |  |  | <0.01 |  |  | p. 56 ✓ “\| Training \|  \| 0.265* \|  \| 0.234* \|  \| 0.320** \|” | p. 31 ✓ “and their perceived employability (β = 0.320, p < .01).” |

*Why est_t11_train_employable_main is the main estimate:* Quoted in text as the main effect of Training on employability.

### est_t11_train_anxiety — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Career anxiety, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t11_train_anxiety_main | main | Table 11, col (8) Career Anxiety, row Training | OLS regression with controls |  |  |  |  |  |  | 322 | -0.044 | -0.044 | regression_coefficient | score | 0.194 |  |  |  |  |  | p. 56 ✓ “\| Training \|  \| 0.265* \|  \| 0.234* \|  \| 0.320** \|  \| -0.044 \|” |  |

*Why est_t11_train_anxiety_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t11_train_fatigue — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Fatigue, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t11_train_fatigue_main | main | Table 11, col (10) Fatigue, row Training | OLS regression with controls |  |  |  |  |  |  | 322 | 0.027 | 0.027 | regression_coefficient | score | 0.128 |  |  |  |  |  | p. 56 ✓ “\| Training \|  \| 0.265* \|  \| 0.234* \|  \| 0.320** \|  \| -0.044 \|  \| 0.027 \|” |  |

*Why est_t11_train_fatigue_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t12_ai40_continue — In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Motivation to continue using AI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t12_ai40_continue_main | main | Table 12, col (2) Continue Using AI, row ChatGPT4.0 | OLS regression with controls |  |  |  |  |  |  | 214 | 0.214† | 0.214 | regression_coefficient | score | 0.112 |  |  | <0.1 |  |  | p. 57 ✓ “\| ChatGPT4.0 \| 0.228* \| 0.214† \|” | p. 32 ✓ “use of a more advanced AI model positively influenced participants’ motivation to continue using AI (β = 0.214, p < .1)” |

*Why est_t12_ai40_continue_main is the main estimate:* Quoted in text as the main effect of advanced AI on motivation to continue using AI.

### est_t12_ai40_creativese — In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Creative self-efficacy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t12_ai40_creativese_main | main | Table 12, col (4) Creative Self-efficacy, row ChatGPT4.0 | OLS regression with controls |  |  |  |  |  |  | 214 | 0.253* | 0.253 | regression_coefficient | score | 0.108 |  |  | <0.05 |  |  | p. 57 ✓ “\| ChatGPT4.0 \| 0.228* \| 0.214† \| 0.264* \| 0.253* \|” | p. 32 ✓ “their creative self-efficacy (β = 0.253, p < .05)” |

*Why est_t12_ai40_creativese_main is the main estimate:* Quoted in text as the main effect of advanced AI on creative self-efficacy.

### est_t12_ai40_employable — In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Perceived employability, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t12_ai40_employable_main | main | Table 12, col (6) Employability, row ChatGPT4.0 | OLS regression with controls |  |  |  |  |  |  | 214 | 0.345** | 0.345 | regression_coefficient | score | 0.111 |  |  | <0.01 |  |  | p. 57 ✓ “\| ChatGPT4.0 \| 0.228* \| 0.214† \| 0.264* \| 0.253* \| 0.360** \| 0.345** \|” | p. 32 ✓ “and their perceived employability (β = 0.345, p < .01).” |

*Why est_t12_ai40_employable_main is the main estimate:* Quoted in text as the main effect of advanced AI on employability.

### est_t12_ai40_anxiety — In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Career anxiety, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t12_ai40_anxiety_main | main | Table 12, col (8) Career Anxiety, row ChatGPT4.0 | OLS regression with controls |  |  |  |  |  |  | 214 | 0.081 | 0.081 | regression_coefficient | score | 0.2 |  |  |  |  |  | p. 57 ✓ “\| ChatGPT4.0 \| 0.228* \| 0.214† \| 0.264* \| 0.253* \| 0.360** \| 0.345** \| 0.077 \| 0.081 \|” |  |

*Why est_t12_ai40_anxiety_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t12_ai40_fatigue — In Experiment II tasks, ChatGPT 4.0 (Exp II) versus ChatGPT 3.5 (Exp II) on Fatigue, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t12_ai40_fatigue_main | main | Table 12, col (10) Fatigue, row ChatGPT4.0 | OLS regression with controls |  |  |  |  |  |  | 214 | -0.081 | -0.081 | regression_coefficient | score | 0.125 |  |  |  |  |  | p. 57 ✓ “\| ChatGPT4.0 \| 0.228* \| 0.214† \| 0.264* \| 0.253* \| 0.360** \| 0.345** \| 0.077 \| 0.081 \| -0.082 \| -0.081 \|” |  |

*Why est_t12_ai40_fatigue_main is the main estimate:* Full-sample estimate in the main-text table with preferred controls.

### est_t14_rounds — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Interactive rounds, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t14_rounds_main | main | Table 14, col MeanDiff, row Interactive Round | Two-sample T Test with Equal Variances | 201 | 6.174 |  | 215 | 7.837 |  | 416 | -1.663*** | -1.663 | mean_difference | rounds |  |  |  | <0.001 |  |  | p. 60 ✓ “\| Interactive Round \| 201 \| 6.174 \| 215 \| 7.837 \| -1.663*** \|” |  |

*Why est_t14_rounds_main is the main estimate:* Main table comparing means of behavioral outcomes.

### est_t14_tot_prompt — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Total prompt length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t14_tot_prompt_main | main | Table 14, col MeanDiff, row Total Prompt Length | Two-sample T Test with Equal Variances | 201 | 347.403 |  | 215 | 451.214 |  | 416 | -103.811*** | -103.811 | mean_difference | length |  |  |  | <0.001 |  |  | p. 60 ✓ “\| Total Prompt Length \| 201 \| 347.403 \| 215 \| 451.214 \| -103.811*** \|” |  |

*Why est_t14_tot_prompt_main is the main estimate:* Main table comparing means of behavioral outcomes.

### est_t14_first_prompt — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on First prompt length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t14_first_prompt_main | main | Table 14, col MeanDiff, row First Prompt Length | Two-sample T Test with Equal Variances | 201 | 95.209 |  | 215 | 120.912 |  | 416 | -25.703*** | -25.703 | mean_difference | length |  |  |  | <0.001 |  |  | p. 60 ✓ “\| First Prompt Length \| 201 \| 95.209 \| 215 \| 120.912 \| -25.703*** \|” |  |

*Why est_t14_first_prompt_main is the main estimate:* Main table comparing means of behavioral outcomes.

### est_t14_js_div — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on JS divergence, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t14_js_div_main | main | Table 14, col MeanDiff, row JS divergence | Two-sample T Test with Equal Variances | 201 | 0.513 |  | 215 | 0.491 |  | 416 | 0.022*** | 0.022 | mean_difference | score |  |  |  | <0.001 |  |  | p. 60 ✓ “\| JS divergence \| 201 \| 0.513 \| 215 \| 0.491 \| 0.022*** \|” |  |

*Why est_t14_js_div_main is the main estimate:* Main table comparing means of behavioral outcomes.

### est_t14_q_div — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Question diversity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t14_q_div_main | main | Table 14, col MeanDiff, row Question Diversity | Two-sample T Test with Equal Variances | 201 | 5.259 |  | 215 | 5.735 |  | 416 | -0.476** | -0.476 | mean_difference | score |  |  |  | <0.01 |  |  | p. 60 ✓ “\| Question Diversity \| 201 \| 5.259 \| 215 \| 5.735 \| -0.476** \|” |  |

*Why est_t14_q_div_main is the main estimate:* Main table comparing means of behavioral outcomes.

### est_t14_q_depth — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Question depth, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t14_q_depth_main | main | Table 14, col MeanDiff, row Question Depth | Two-sample T Test with Equal Variances | 201 | 5.861 |  | 215 | 6.474 |  | 416 | -0.614*** | -0.614 | mean_difference | score |  |  |  | <0.001 |  |  | p. 60 ✓ “\| Question Depth \| 201 \| 5.861 \| 215 \| 6.474 \| -0.614*** \|” |  |

*Why est_t14_q_depth_main is the main estimate:* Main table comparing means of behavioral outcomes.

### est_t14_q_clarity — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Question clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t14_q_clarity_main | main | Table 14, col MeanDiff, row Question Clarity | Two-sample T Test with Equal Variances | 201 | 6.592 |  | 215 | 7.126 |  | 416 | -0.534*** | -0.534 | mean_difference | score |  |  |  | <0.001 |  |  | p. 60 ✓ “\| Question Clarity \| 201 \| 6.592 \| 215 \| 7.126 \| -0.534*** \|” |  |

*Why est_t14_q_clarity_main is the main estimate:* Main table comparing means of behavioral outcomes.

### est_t14_feedback — In Experiment II tasks, ChatGPT+Training versus ChatGPT Only on Feedback, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t14_feedback_main | main | Table 14, col MeanDiff, row Feedback | Two-sample T Test with Equal Variances | 201 | 3.388 |  | 215 | 4.898 |  | 416 | -1.510*** | -1.51 | mean_difference | score |  |  |  | <0.001 |  |  | p. 60 ✓ “\| Feedback \| 201 \| 3.388 \| 215 \| 4.898 \| -1.510*** \|” |  |

*Why est_t14_feedback_main is the main estimate:* Main table comparing means of behavioral outcomes.

### est_fig3_40_overall — In Experiment I tasks, ChatGPT 4.0 versus Human (Experiment I) on Overall quality, for full sample

*No estimate mapped.*

### est_fig3_40_novelty — In Experiment I tasks, ChatGPT 4.0 versus Human (Experiment I) on Novelty, for full sample

*No estimate mapped.*

### est_fig3_40_usefulness — In Experiment I tasks, ChatGPT 4.0 versus Human (Experiment I) on Usefulness, for full sample

*No estimate mapped.*

### est_fig3_35_overall — In Experiment I tasks, ChatGPT 3.5 versus Human (Experiment I) on Overall quality, for full sample

*No estimate mapped.*

### est_fig3_35_novelty — In Experiment I tasks, ChatGPT 3.5 versus Human (Experiment I) on Novelty, for full sample

*No estimate mapped.*

### est_fig3_35_usefulness — In Experiment I tasks, ChatGPT 3.5 versus Human (Experiment I) on Usefulness, for full sample

*No estimate mapped.*

### est_fig6_humanfirst_overall — In Experiment II tasks, Human-first then AI refinement versus ChatGPT+Training (Ref) on Overall quality, for full sample

*No estimate mapped.*

### est_fig6_humanfirst_novelty — In Experiment II tasks, Human-first then AI refinement versus ChatGPT+Training (Ref) on Novelty, for full sample

*No estimate mapped.*

### est_fig6_humanfirst_usefulness — In Experiment II tasks, Human-first then AI refinement versus ChatGPT+Training (Ref) on Usefulness, for full sample

*No estimate mapped.*

### est_fig6_aifirst_overall — In Experiment II tasks, AI-first then further AI refinement versus ChatGPT+Training (Ref) on Overall quality, for full sample

*No estimate mapped.*

### est_fig6_aifirst_novelty — In Experiment II tasks, AI-first then further AI refinement versus ChatGPT+Training (Ref) on Novelty, for full sample

*No estimate mapped.*

### est_fig6_aifirst_usefulness — In Experiment II tasks, AI-first then further AI refinement versus ChatGPT+Training (Ref) on Usefulness, for full sample

*No estimate mapped.*

### est_fig4_train_overall — In Experiment II tasks, ChatGPT+Training versus Human (Experiment II) on Overall quality, for full sample

*No estimate mapped.*

### est_fig4_train_novelty — In Experiment II tasks, ChatGPT+Training versus Human (Experiment II) on Novelty, for full sample

*No estimate mapped.*

### est_fig4_train_usefulness — In Experiment II tasks, ChatGPT+Training versus Human (Experiment II) on Usefulness, for full sample

*No estimate mapped.*

### Estimands without a number

- est_fig3_40_overall: Figure 3 plots performance distributions without explicit numeric effect labels.
- est_fig3_40_novelty: Figure 3 plots performance distributions without explicit numeric effect labels.
- est_fig3_40_usefulness: Figure 3 plots performance distributions without explicit numeric effect labels.
- est_fig3_35_overall: Figure 3 plots performance distributions without explicit numeric effect labels.
- est_fig3_35_novelty: Figure 3 plots performance distributions without explicit numeric effect labels.
- est_fig3_35_usefulness: Figure 3 plots performance distributions without explicit numeric effect labels.
- est_fig6_humanfirst_overall: Figure 6 shows ANOVA without explicitly printed numerical differences.
- est_fig6_humanfirst_novelty: Figure 6 shows ANOVA without explicitly printed numerical differences.
- est_fig6_humanfirst_usefulness: Figure 6 shows ANOVA without explicitly printed numerical differences.
- est_fig6_aifirst_overall: Figure 6 shows ANOVA without explicitly printed numerical differences.
- est_fig6_aifirst_novelty: Figure 6 shows ANOVA without explicitly printed numerical differences.
- est_fig6_aifirst_usefulness: Figure 6 shows ANOVA without explicitly printed numerical differences.
- est_fig4_train_overall: Figure 4 plots distributions with no effect numbers.
- est_fig4_train_novelty: Figure 4 plots distributions with no effect numbers.
- est_fig4_train_usefulness: Figure 4 plots distributions with no effect numbers.

### Effect estimates in the exhibits that belong to no estimand

- Table 1-1, All descriptive statistic means: Descriptive statistics per condition, no treatment effects compared
- Table 1-2, All descriptive statistic means: Descriptive statistics per condition, no treatment effects compared
- Table 13-1, All coefficients in Type1 and Type2 rows: Differences between interaction patterns (types) and a baseline type 3, not an assigned arm comparison
- Table 13-2, All coefficients in Type1 and Type2 rows: Differences between interaction patterns (types) and a baseline type 3, not an assigned arm comparison
- Table 15-1, All coefficients on Utilization Rate: Association of utilization rate behavior with performance, not a causal assignment effect
- Table 15-2, All coefficients on Utilization Rate: Association of utilization rate behavior with performance, not a causal assignment effect

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 8 ✗) |
| identification_strategy | "random_assignment" (p. 10 ✓) |
| experimental_design | "within_person" (p. 10 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 326 (p. 14 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 7 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "Experiment 1 has a within-person structure for some conditions and between-subjects for others. The largest number of participants across tasks is from Experiment 2 (N=326)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "four professional tasks" |
| task_label | "other" [proposed: mixed professional tasks] (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 8 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Experiment 1 comprises four different tasks; participants worked on all of them in varying conditions." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human (Experiment I)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✗) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 152 (p. 45 ✓) |
| arm_description | "completing tasks independently" (p. 10 ✓) |
| arm_notes | "N_arm is null as it represents instances across multiple within-person branches." |
| ai_model | null |
| ai_role | "none" (p. 10 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT (pooled)" |
| is_baseline | false |
| control_type | null (p. 21 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 368 (p. 45 ✓) |
| arm_description | "collaborating with generative AI (either ChatGPT 3.5 or 4.0)" (p. 21 ✓) |
| arm_notes | "A pooled treatment group for AI users regardless of the model version." |
| ai_model | "ChatGPT (either 3.5 or 4.0)" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "ChatGPT 3.5" |
| is_baseline | true |
| control_type | "other_ai" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 177 (p. 45 ✓) |
| arm_description | "collaborating with a less advanced AI (ChatGPT 3.5)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT 4.0" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "mixed" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 191 (p. 45 ✓) |
| arm_description | "used the advanced AI model, ChatGPT 4.0, to assist them in performing all four tasks" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4.0" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "two tasks involving realistic business problem-solving scenarios" |
| task_label | "problem_solving_reasoning" (p. 14 ✓) |
| soc_major_group | "13" (p. 14 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 14 ✓) |
| task_notes | "Two separate tasks combined into one analytical set for the second experiment." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human (Experiment II)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 107 (p. 46 ✓) |
| arm_description | "completed the same tasks independently" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "ChatGPT Only" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 104 (p. 46 ✓) |
| arm_description | "use AI for task completion without any prior training" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5 or GPT-4.0" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "ChatGPT+Training" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 115 (p. 46 ✓) |
| arm_description | "receiving an hour of focused AI training before working with AI to perform two tasks" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5 or GPT-4.0" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "ChatGPT 3.5 (Exp II)" |
| is_baseline | true |
| control_type | "other_ai" (p. 16 ✓) |
| sample_population | "participants in AI conditions" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "work with the less advanced model (GPT-3.5)" (p. 16 ✓) |
| arm_notes | "A cross-cut condition representing all those placed into the GPT-3.5 arm." |
| ai_model | "GPT-3.5" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "ChatGPT 4.0 (Exp II)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "participants in AI conditions" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "work with the advanced model (GPT-4.0)" (p. 16 ✓) |
| arm_notes | "A cross-cut condition representing all those placed into the GPT-4.0 arm." |
| ai_model | "GPT-4.0" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "ChatGPT+Training (Ref)" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 115 (p. 46 ✓) |
| arm_description | "receiving an hour of focused AI training before working with AI to perform two tasks" (p. 14 ✓) |
| arm_notes | "Duplicate reference arm for subgroup contrasts in Exp II." |
| ai_model | "GPT-3.5 or GPT-4.0" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Human-first then AI refinement" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "participants initially in Human condition" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "initially completed tasks independently and then were received AI training and introduced to AI tools to refine their outputs" (p. 16 ✓) |
| arm_notes | "A sequential engagement arm introduced as a follow-up procedure." |
| ai_model | "GPT-3.5 or GPT-4.0" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "AI-first then further AI refinement" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "participants initially in ChatGPT Only condition" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "first collaborate with AI to complete tasks. Following this, they received training... after which they revisited and improved" (p. 16 ✓) |
| arm_notes | "A sequential engagement arm introduced as a follow-up procedure." |
| ai_model | "GPT-3.5 or GPT-4.0" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

## The assembled record and its checks

2 task(s), 12 arm(s), 150 result row(s) (75 reference-arm rows, 150 marked main). Quotes found: 389/391.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2) Overall, row ChatGPT |
| T1 | T1 | C | Overall quality | full sample |  | main | ✓ |  |  |  | 1.232*** | 0.116 | <0.001 | Table 2, col (2) Overall, row ChatGPT |
| T1 | C |  | Novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (4) Novelty, row ChatGPT |
| T1 | T1 | C | Novelty | full sample |  | main | ✓ |  |  |  | 1.206*** | 0.136 | <0.001 | Table 2, col (4) Novelty, row ChatGPT |
| T1 | C |  | Usefulness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (6) Usefulness, row ChatGPT |
| T1 | T1 | C | Usefulness | full sample |  | main | ✓ |  |  |  | 1.251*** | 0.128 | <0.001 | Table 2, col (6) Usefulness, row ChatGPT |
| T1 | C2 |  | Overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (2) Overall, row ChatGPT4.0 |
| T1 | T2 | C2 | Overall quality | full sample |  | main | ✓ |  |  |  | 0.246* | 0.109 | <0.05 | Table 3, col (2) Overall, row ChatGPT4.0 |
| T1 | C2 |  | Novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (4) Novelty, row ChatGPT4.0 |
| T1 | T2 | C2 | Novelty | full sample |  | main | ✓ |  |  |  | 0.355** | 0.136 | <0.01 | Table 3, col (4) Novelty, row ChatGPT4.0 |
| T1 | C2 |  | Usefulness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (6) Usefulness, row ChatGPT4.0 |
| T1 | T2 | C2 | Usefulness | full sample |  | main | ✓ |  |  |  | 0.265* | 0.116 | <0.05 | Table 3, col (6) Usefulness, row ChatGPT4.0 |
| T1 | C |  | Performance consistency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col ρ, row Cross |
| T1 | T1 | C | Performance consistency | full sample |  | main | ✓ |  |  |  | 0.073 |  |  | Table 6, col ρ, row Cross |
| T1 | C |  | Overall quality | by Education |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Overall, row ChatGPT*Education |
| T1 | T1 | C | Overall quality | by Education |  | main | ✓ |  |  |  | 0.029 | 0.162 |  | Table 7, col (1) Overall, row ChatGPT*Education |
| T1 | C |  | Novelty | by Education |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (2) Novelty, row ChatGPT*Education |
| T1 | T1 | C | Novelty | by Education |  | main | ✓ |  |  |  | 0.108 | 0.168 |  | Table 7, col (2) Novelty, row ChatGPT*Education |
| T1 | C |  | Usefulness | by Education |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (3) Usefulness, row ChatGPT*Education |
| T1 | T1 | C | Usefulness | by Education |  | main | ✓ |  |  |  | -0.008 | 0.169 |  | Table 7, col (3) Usefulness, row ChatGPT*Education |
| T1 | C |  | Overall quality | by Work Experience |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (4) Overall, row ChatGPT*Work Experience |
| T1 | T1 | C | Overall quality | by Work Experience |  | main | ✓ |  |  |  | 0.150 | 0.237 |  | Table 7, col (4) Overall, row ChatGPT*Work Experience |
| T1 | C |  | Novelty | by Work Experience |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (5) Novelty, row ChatGPT*Work Experience |
| T1 | T1 | C | Novelty | by Work Experience |  | main | ✓ |  |  |  | 0.098 | 0.275 |  | Table 7, col (5) Novelty, row ChatGPT*Work Experience |
| T1 | C |  | Usefulness | by Work Experience |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (6) Usefulness, row ChatGPT*Work Experience |
| T1 | T1 | C | Usefulness | by Work Experience |  | main | ✓ |  |  |  | -0.030 | 0.261 |  | Table 7, col (6) Usefulness, row ChatGPT*Work Experience |
| T1 | C |  | Overall quality | by IQ |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (7) Overall, row ChatGPT*IQ |
| T1 | T1 | C | Overall quality | by IQ |  | main | ✓ |  |  |  | 0.073 | 0.046 |  | Table 7, col (7) Overall, row ChatGPT*IQ |
| T1 | C |  | Novelty | by IQ |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (8) Novelty, row ChatGPT*IQ |
| T1 | T1 | C | Novelty | by IQ |  | main | ✓ |  |  |  | 0.068 | 0.047 |  | Table 7, col (8) Novelty, row ChatGPT*IQ |
| T1 | C |  | Usefulness | by IQ |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (9) Usefulness, row ChatGPT*IQ |
| T1 | T1 | C | Usefulness | by IQ |  | main | ✓ |  |  |  | 0.075 | 0.049 |  | Table 7, col (9) Usefulness, row ChatGPT*IQ |
| T1 | C |  | Overall quality | by AI Use Frequency |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (10) Overall, row ChatGPT*AI Use Frequency |
| T1 | T1 | C | Overall quality | by AI Use Frequency |  | main | ✓ |  |  |  | 0.120† | 0.071 | <0.1 | Table 7, col (10) Overall, row ChatGPT*AI Use Frequency |
| T1 | C |  | Novelty | by AI Use Frequency |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (11) Novelty, row ChatGPT*AI Use Frequency |
| T1 | T1 | C | Novelty | by AI Use Frequency |  | main | ✓ |  |  |  | 0.131 | 0.08 |  | Table 7, col (11) Novelty, row ChatGPT*AI Use Frequency |
| T1 | C |  | Usefulness | by AI Use Frequency |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (12) Usefulness, row ChatGPT*AI Use Frequency |
| T1 | T1 | C | Usefulness | by AI Use Frequency |  | main | ✓ |  |  |  | 0.140† | 0.078 | <0.1 | Table 7, col (12) Usefulness, row ChatGPT*AI Use Frequency |
| T1 | C2 |  | Overall quality | by Education |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1) Overall, row ChatGPT4.0*Education |
| T1 | T2 | C2 | Overall quality | by Education |  | main | ✓ |  |  |  | 0.261† | 0.155 | <0.1 | Table 8, col (1) Overall, row ChatGPT4.0*Education |
| T1 | C2 |  | Novelty | by Education |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (2) Novelty, row ChatGPT4.0*Education |
| T1 | T2 | C2 | Novelty | by Education |  | main | ✓ |  |  |  | 0.322† | 0.186 | <0.1 | Table 8, col (2) Novelty, row ChatGPT4.0*Education |
| T1 | C2 |  | Usefulness | by Education |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (3) Usefulness, row ChatGPT4.0*Education |
| T1 | T2 | C2 | Usefulness | by Education |  | main | ✓ |  |  |  | 0.304† | 0.167 | <0.1 | Table 8, col (3) Usefulness, row ChatGPT4.0*Education |
| T1 | C2 |  | Overall quality | by Work Experience |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (4) Overall, row ChatGPT4.0*Work Experience |
| T1 | T2 | C2 | Overall quality | by Work Experience |  | main | ✓ |  |  |  | 0.165 | 0.236 |  | Table 8, col (4) Overall, row ChatGPT4.0*Work Experience |
| T1 | C2 |  | Novelty | by Work Experience |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (5) Novelty, row ChatGPT4.0*Work Experience |
| T1 | T2 | C2 | Novelty | by Work Experience |  | main | ✓ |  |  |  | 0.048 | 0.305 |  | Table 8, col (5) Novelty, row ChatGPT4.0*Work Experience |
| T1 | C2 |  | Usefulness | by Work Experience |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (6) Usefulness, row ChatGPT4.0*Work Experience |
| T1 | T2 | C2 | Usefulness | by Work Experience |  | main | ✓ |  |  |  | 0.146 | 0.258 |  | Table 8, col (6) Usefulness, row ChatGPT4.0*Work Experience |
| T1 | C2 |  | Overall quality | by IQ |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (7) Overall, row ChatGPT4.0*IQ |
| T1 | T2 | C2 | Overall quality | by IQ |  | main | ✓ |  |  |  | -0.051 | 0.05 |  | Table 8, col (7) Overall, row ChatGPT4.0*IQ |
| T1 | C2 |  | Novelty | by IQ |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (8) Novelty, row ChatGPT4.0*IQ |
| T1 | T2 | C2 | Novelty | by IQ |  | main | ✓ |  |  |  | -0.067 | 0.055 |  | Table 8, col (8) Novelty, row ChatGPT4.0*IQ |
| T1 | C2 |  | Usefulness | by IQ |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (9) Usefulness, row ChatGPT4.0*IQ |
| T1 | T2 | C2 | Usefulness | by IQ |  | main | ✓ |  |  |  | -0.052 | 0.055 |  | Table 8, col (9) Usefulness, row ChatGPT4.0*IQ |
| T1 | C2 |  | Overall quality | by AI Use Frequency |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (10) Overall, row ChatGPT4.0*AI Use Frequency |
| T1 | T2 | C2 | Overall quality | by AI Use Frequency |  | main | ✓ |  |  |  | -0.146† | 0.076 | <0.1 | Table 8, col (10) Overall, row ChatGPT4.0*AI Use Frequency |
| T1 | C2 |  | Novelty | by AI Use Frequency |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (11) Novelty, row ChatGPT4.0*AI Use Frequency |
| T1 | T2 | C2 | Novelty | by AI Use Frequency |  | main | ✓ |  |  |  | -0.173* | 0.088 | <0.05 | Table 8, col (11) Novelty, row ChatGPT4.0*AI Use Frequency |
| T1 | C2 |  | Usefulness | by AI Use Frequency |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (12) Usefulness, row ChatGPT4.0*AI Use Frequency |
| T1 | T2 | C2 | Usefulness | by AI Use Frequency |  | main | ✓ |  |  |  | -0.136† | 0.082 | <0.1 | Table 8, col (12) Usefulness, row ChatGPT4.0*AI Use Frequency |
| T2 | C3 |  | Overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (3) Overall, row ChatGPT |
| T2 | C4 | C3 | Overall quality | full sample |  | main | ✓ |  |  |  | 0.776*** | 0.081 | <0.001 | Table 4, col (3) Overall, row ChatGPT |
| T2 | C3 |  | Novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (6) Novelty, row ChatGPT |
| T2 | C4 | C3 | Novelty | full sample |  | main | ✓ |  |  |  | 0.784*** | 0.091 | <0.001 | Table 4, col (6) Novelty, row ChatGPT |
| T2 | C3 |  | Usefulness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (9) Usefulness, row ChatGPT |
| T2 | C4 | C3 | Usefulness | full sample |  | main | ✓ |  |  |  | 0.722*** | 0.083 | <0.001 | Table 4, col (9) Usefulness, row ChatGPT |
| T2 | C4 |  | Overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Overall, row Training |
| T2 | T3 | C4 | Overall quality | full sample |  | main | ✓ |  |  |  | 0.215** | 0.082 | <0.01 | Table 5, col (3) Overall, row Training |
| T2 | C4 |  | Novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (6) Novelty, row Training |
| T2 | T3 | C4 | Novelty | full sample |  | main | ✓ |  |  |  | 0.280** | 0.091 | <0.01 | Table 5, col (6) Novelty, row Training |
| T2 | C4 |  | Usefulness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (9) Usefulness, row Training |
| T2 | T3 | C4 | Usefulness | full sample |  | main | ✓ |  |  |  | 0.210* | 0.084 | <0.05 | Table 5, col (9) Usefulness, row Training |
| T2 | C5 |  | Overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Overall, row ChatGPT4.0 |
| T2 | T4 | C5 | Overall quality | full sample |  | main | ✓ |  |  |  | 0.174* | 0.077 | <0.05 | Table 5, col (3) Overall, row ChatGPT4.0 |
| T2 | C5 |  | Novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (6) Novelty, row ChatGPT4.0 |
| T2 | T4 | C5 | Novelty | full sample |  | main | ✓ |  |  |  | 0.213* | 0.088 | <0.05 | Table 5, col (6) Novelty, row ChatGPT4.0 |
| T2 | C5 |  | Usefulness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (9) Usefulness, row ChatGPT4.0 |
| T2 | T4 | C5 | Usefulness | full sample |  | main | ✓ |  |  |  | 0.145† | 0.078 | <0.1 | Table 5, col (9) Usefulness, row ChatGPT4.0 |
| T2 | C4 |  | Overall quality | by Education |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (1) Overall, row Training*Education |
| T2 | T3 | C4 | Overall quality | by Education |  | main | ✓ |  |  |  | 0.032 | 0.077 |  | Table 9, col (1) Overall, row Training*Education |
| T2 | C4 |  | Novelty | by Education |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (2) Novelty, row Training*Education |
| T2 | T3 | C4 | Novelty | by Education |  | main | ✓ |  |  |  | -0.063 | 0.086 |  | Table 9, col (2) Novelty, row Training*Education |
| T2 | C4 |  | Usefulness | by Education |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (3) Usefulness, row Training*Education |
| T2 | T3 | C4 | Usefulness | by Education |  | main | ✓ |  |  |  | 0.062 | 0.079 |  | Table 9, col (3) Usefulness, row Training*Education |
| T2 | C4 |  | Overall quality | by Work Experience |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (4) Overall, row Training*Work Experience |
| T2 | T3 | C4 | Overall quality | by Work Experience |  | main | ✓ |  |  |  | 0.005 | 0.144 |  | Table 9, col (4) Overall, row Training*Work Experience |
| T2 | C4 |  | Novelty | by Work Experience |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (5) Novelty, row Training*Work Experience |
| T2 | T3 | C4 | Novelty | by Work Experience |  | main | ✓ |  |  |  | -0.148 | 0.163 |  | Table 9, col (5) Novelty, row Training*Work Experience |
| T2 | C4 |  | Usefulness | by Work Experience |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (6) Usefulness, row Training*Work Experience |
| T2 | T3 | C4 | Usefulness | by Work Experience |  | main | ✓ |  |  |  | 0.032 | 0.147 |  | Table 9, col (6) Usefulness, row Training*Work Experience |
| T2 | C4 |  | Overall quality | by IQ |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (7) Overall, row Training*IQ |
| T2 | T3 | C4 | Overall quality | by IQ |  | main | ✓ |  |  |  | -0.057† | 0.031 | <0.1 | Table 9, col (7) Overall, row Training*IQ |
| T2 | C4 |  | Novelty | by IQ |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (8) Novelty, row Training*IQ |
| T2 | T3 | C4 | Novelty | by IQ |  | main | ✓ |  |  |  | -0.039 | 0.034 |  | Table 9, col (8) Novelty, row Training*IQ |
| T2 | C4 |  | Usefulness | by IQ |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (9) Usefulness, row Training*IQ |
| T2 | T3 | C4 | Usefulness | by IQ |  | main | ✓ |  |  |  | -0.064* | 0.029 | <0.05 | Table 9, col (9) Usefulness, row Training*IQ |
| T2 | C4 |  | Overall quality | by AI Use Frequency |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (10) Overall, row Training*AI Use Frequency |
| T2 | T3 | C4 | Overall quality | by AI Use Frequency |  | main | ✓ |  |  |  | 0.042 | 0.039 |  | Table 9, col (10) Overall, row Training*AI Use Frequency |
| T2 | C4 |  | Novelty | by AI Use Frequency |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (11) Novelty, row Training*AI Use Frequency |
| T2 | T3 | C4 | Novelty | by AI Use Frequency |  | main | ✓ |  |  |  | 0.008 | 0.045 |  | Table 9, col (11) Novelty, row Training*AI Use Frequency |
| T2 | C4 |  | Usefulness | by AI Use Frequency |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (12) Usefulness, row Training*AI Use Frequency |
| T2 | T3 | C4 | Usefulness | by AI Use Frequency |  | main | ✓ |  |  |  | 0.019 | 0.038 |  | Table 9, col (12) Usefulness, row Training*AI Use Frequency |
| T2 | C3 |  | Motivation to continue using AI | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (2) Continue Using AI, row ChatGPT |
| T2 | C4 | C3 | Motivation to continue using AI | full sample |  | main | ✓ |  |  |  | -0.027 | 0.117 |  | Table 11, col (2) Continue Using AI, row ChatGPT |
| T2 | C3 |  | Creative self-efficacy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (4) Creative Self-efficacy, row ChatGPT |
| T2 | C4 | C3 | Creative self-efficacy | full sample |  | main | ✓ |  |  |  | 0.121 | 0.126 |  | Table 11, col (4) Creative Self-efficacy, row ChatGPT |
| T2 | C3 |  | Perceived employability | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (6) Employability, row ChatGPT |
| T2 | C4 | C3 | Perceived employability | full sample |  | main | ✓ |  |  |  | -0.086 | 0.122 |  | Table 11, col (6) Employability, row ChatGPT |
| T2 | C3 |  | Career anxiety | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (8) Career Anxiety, row ChatGPT |
| T2 | C4 | C3 | Career anxiety | full sample |  | main | ✓ |  |  |  | -0.020 | 0.196 |  | Table 11, col (8) Career Anxiety, row ChatGPT |
| T2 | C3 |  | Fatigue | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (10) Fatigue, row ChatGPT |
| T2 | C4 | C3 | Fatigue | full sample |  | main | ✓ |  |  |  | -0.525*** | 0.139 | <0.001 | Table 11, col (10) Fatigue, row ChatGPT |
| T2 | C4 |  | Motivation to continue using AI | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (2) Continue Using AI, row Training |
| T2 | T3 | C4 | Motivation to continue using AI | full sample |  | main | ✓ |  |  |  | 0.265* | 0.111 | <0.05 | Table 11, col (2) Continue Using AI, row Training |
| T2 | C4 |  | Creative self-efficacy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (4) Creative Self-efficacy, row Training |
| T2 | T3 | C4 | Creative self-efficacy | full sample |  | main | ✓ |  |  |  | 0.234* | 0.109 | <0.05 | Table 11, col (4) Creative Self-efficacy, row Training |
| T2 | C4 |  | Perceived employability | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (6) Employability, row Training |
| T2 | T3 | C4 | Perceived employability | full sample |  | main | ✓ |  |  |  | 0.320** | 0.112 | <0.01 | Table 11, col (6) Employability, row Training |
| T2 | C4 |  | Career anxiety | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (8) Career Anxiety, row Training |
| T2 | T3 | C4 | Career anxiety | full sample |  | main | ✓ |  |  |  | -0.044 | 0.194 |  | Table 11, col (8) Career Anxiety, row Training |
| T2 | C4 |  | Fatigue | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (10) Fatigue, row Training |
| T2 | T3 | C4 | Fatigue | full sample |  | main | ✓ |  |  |  | 0.027 | 0.128 |  | Table 11, col (10) Fatigue, row Training |
| T2 | C5 |  | Motivation to continue using AI | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (2) Continue Using AI, row ChatGPT4.0 |
| T2 | T4 | C5 | Motivation to continue using AI | full sample |  | main | ✓ |  |  |  | 0.214† | 0.112 | <0.1 | Table 12, col (2) Continue Using AI, row ChatGPT4.0 |
| T2 | C5 |  | Creative self-efficacy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (4) Creative Self-efficacy, row ChatGPT4.0 |
| T2 | T4 | C5 | Creative self-efficacy | full sample |  | main | ✓ |  |  |  | 0.253* | 0.108 | <0.05 | Table 12, col (4) Creative Self-efficacy, row ChatGPT4.0 |
| T2 | C5 |  | Perceived employability | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (6) Employability, row ChatGPT4.0 |
| T2 | T4 | C5 | Perceived employability | full sample |  | main | ✓ |  |  |  | 0.345** | 0.111 | <0.01 | Table 12, col (6) Employability, row ChatGPT4.0 |
| T2 | C5 |  | Career anxiety | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (8) Career Anxiety, row ChatGPT4.0 |
| T2 | T4 | C5 | Career anxiety | full sample |  | main | ✓ |  |  |  | 0.081 | 0.2 |  | Table 12, col (8) Career Anxiety, row ChatGPT4.0 |
| T2 | C5 |  | Fatigue | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (10) Fatigue, row ChatGPT4.0 |
| T2 | T4 | C5 | Fatigue | full sample |  | main | ✓ |  |  |  | -0.081 | 0.125 |  | Table 12, col (10) Fatigue, row ChatGPT4.0 |
| T2 | C4 |  | Interactive rounds | full sample |  | reference | ✓ | 201 | 6.174 |  |  |  |  | Table 14, col MeanDiff, row Interactive Round |
| T2 | T3 | C4 | Interactive rounds | full sample |  | main | ✓ | 215 | 7.837 |  | -1.663*** |  | <0.001 | Table 14, col MeanDiff, row Interactive Round |
| T2 | C4 |  | Total prompt length | full sample |  | reference | ✓ | 201 | 347.403 |  |  |  |  | Table 14, col MeanDiff, row Total Prompt Length |
| T2 | T3 | C4 | Total prompt length | full sample |  | main | ✓ | 215 | 451.214 |  | -103.811*** |  | <0.001 | Table 14, col MeanDiff, row Total Prompt Length |
| T2 | C4 |  | First prompt length | full sample |  | reference | ✓ | 201 | 95.209 |  |  |  |  | Table 14, col MeanDiff, row First Prompt Length |
| T2 | T3 | C4 | First prompt length | full sample |  | main | ✓ | 215 | 120.912 |  | -25.703*** |  | <0.001 | Table 14, col MeanDiff, row First Prompt Length |
| T2 | C4 |  | JS divergence | full sample |  | reference | ✓ | 201 | 0.513 |  |  |  |  | Table 14, col MeanDiff, row JS divergence |
| T2 | T3 | C4 | JS divergence | full sample |  | main | ✓ | 215 | 0.491 |  | 0.022*** |  | <0.001 | Table 14, col MeanDiff, row JS divergence |
| T2 | C4 |  | Question diversity | full sample |  | reference | ✓ | 201 | 5.259 |  |  |  |  | Table 14, col MeanDiff, row Question Diversity |
| T2 | T3 | C4 | Question diversity | full sample |  | main | ✓ | 215 | 5.735 |  | -0.476** |  | <0.01 | Table 14, col MeanDiff, row Question Diversity |
| T2 | C4 |  | Question depth | full sample |  | reference | ✓ | 201 | 5.861 |  |  |  |  | Table 14, col MeanDiff, row Question Depth |
| T2 | T3 | C4 | Question depth | full sample |  | main | ✓ | 215 | 6.474 |  | -0.614*** |  | <0.001 | Table 14, col MeanDiff, row Question Depth |
| T2 | C4 |  | Question clarity | full sample |  | reference | ✓ | 201 | 6.592 |  |  |  |  | Table 14, col MeanDiff, row Question Clarity |
| T2 | T3 | C4 | Question clarity | full sample |  | main | ✓ | 215 | 7.126 |  | -0.534*** |  | <0.001 | Table 14, col MeanDiff, row Question Clarity |
| T2 | C4 |  | Feedback | full sample |  | reference | ✓ | 201 | 3.388 |  |  |  |  | Table 14, col MeanDiff, row Feedback |
| T2 | T3 | C4 | Feedback | full sample |  | main | ✓ | 215 | 4.898 |  | -1.510*** |  | <0.001 | Table 14, col MeanDiff, row Feedback |

### Checks: 11 failing, 521 warnings

- **fail** `study.research_design` quote_not_found: quote not found in the PDF text (p. 8): "In the first experiment, conducted in a controlled behavioral lab setting... participants were randomly assigned to one "
- **fail** `tasks[0].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 8): "working professionals from various industries, such as marketing, consulting, operation, technology research, human reso"
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 368 does not appear in its quote
- **fail** `tasks[1].results[73]` sign_disagrees: effect_value -1.663 has the opposite sign of mean difference 1.663
- **fail** `tasks[1].results[75]` sign_disagrees: effect_value -103.811 has the opposite sign of mean difference 103.811
- **fail** `tasks[1].results[77]` sign_disagrees: effect_value -25.703 has the opposite sign of mean difference 25.703
- **fail** `tasks[1].results[79]` sign_disagrees: effect_value 0.022 has the opposite sign of mean difference -0.022
- **fail** `tasks[1].results[81]` sign_disagrees: effect_value -0.476 has the opposite sign of mean difference 0.476
- **fail** `tasks[1].results[83]` sign_disagrees: effect_value -0.614 has the opposite sign of mean difference 0.613
- **fail** `tasks[1].results[85]` sign_disagrees: effect_value -0.534 has the opposite sign of mean difference 0.534
- **fail** `tasks[1].results[87]` sign_disagrees: effect_value -1.51 has the opposite sign of mean difference 1.51
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 496 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.116 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.136 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.128 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 352 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.109 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.136 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.116 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 296 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.119 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.264 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.162 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.168 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.169 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.237 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.275 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.261 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.047 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.049 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` n_not_in_quote: n_obs = 496 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.071 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.078 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.155 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.186 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.167 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.236 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.305 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.258 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.055 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.055 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` n_not_in_quote: n_obs = 352 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.076 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 12 of 12; outcomes 17 of 17
- estimands: 90 in both runs, 0 only here, 0 only in r2
- estimates: 75 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 7/8, arms 90/96
- design cells over 0 runs and the primary: 107 agree, 10 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'across_person' by 2 of 3 readings; also within_person (1)
- `tasks[1].task_label`: 'problem_solving_reasoning' by 2 of 3 readings; also ideation (1)
- `tasks[1].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[1].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[1].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[1].arms[3].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[1].arms[4].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[1].arms[5].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[1].arms[6].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[1].arms[7].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
