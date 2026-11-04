# Split extraction, a trial — Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews (c4c607a8514d)

Four passes run 2026-11-04 01:20 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 89,262 input and 21,209 output tokens, about $0.43. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Job application and employment outcomes | Applicants went through the hiring process (interview, tests), received job offers, started the job, and were retained and evaluated for performance. | Job applicants and hired workers | p. 14 ✓ “Our full sample consists of 70,884 applications that the firm received from March 7 to June 7, 2025.” |
| T2 | Interview transcript analysis | Analyzing the transcripts of the job interviews to measure standardization, adaptiveness, and applicant communication signals. | Interview transcripts | p. 21 ✓ “Our dataset consists of raw verbatim transcripts from 34,109 interviews conducted in the Human Interviewer and AI Interviewer conditions.” |
| T3 | Recruiter evaluation of applicants | Human recruiters evaluate applicants' interview performance, assign scores, and make job offer decisions. | Human recruiters evaluating applicants | p. 13 ✓ “Regardless of whether the AI voice agent or a human recruiter conducted the interview, a human recruiter reviews the audio, transcript, and test scores of an applicant and then makes a hiring decision.” |
| T4 | Applicant interview experience survey | A survey administered to applicants to measure their satisfaction, perceived interview quality, and attitudes toward AI. | Surveyed applicants | p. 15 ✓ “To collect more detailed data on applicants’ beliefs and experiences, the firm invited applicants to participate in a customer experience survey.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4 | yes | no_ai_concurrent | Human Interviewer condition | Assigned to be interviewed by a human recruiter. | Job applicants | 13557 | p. 14 ✓ “13,557 applications (20.22%) were randomized into the Human Interviewer condition” | p. 13 ✓ “In the Human Interviewer condition, applicants are interviewed by a human recruiter.” |
| T1 | T1, T2, T3, T4 |  |  | AI Interviewer condition | Assigned to be interviewed by an AI voice agent. | Job applicants | 40103 | p. 14 ✓ “In total, 40,103 applications (59.81%) were randomized into the AI Interviewer condition” | p. 13 ✓ “In the AI Interviewer condition, applicants are instead interviewed by an AI voice agent.” |
| T2 | T1 |  |  | Choice of Interviewer condition | Assigned the choice to be interviewed by a human recruiter or an AI voice agent. | Job applicants | 13396 | p. 14 ✓ “and 13,396 (19.98%) into the Choice of Interviewer condition” | p. 13 ✓ “In the Choice of Interviewer condition, applicants can choose whether a human or an AI voice agent will interview them.” |
| T3 | T1 |  |  | Chose AI Interviewer | Self-selected to be interviewed by the AI voice agent. | Applicants in the Choice condition | 10255 |  | p. 36 ✓ “Aggregating across modes, we have that 78.41% of applicants choose the AI voice agent.” |
| T4 | T1 |  |  | Chose Human Interviewer | Self-selected to be interviewed by a human recruiter. | Applicants in the Choice condition |  |  | p. 37 ✓ “applicants who chose the human interviewer” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_job_offer | Received job offer | fraction | up | labour_market |  | employment_hiring | worker | Administrative data | p. 16 ✓ “The likelihood of receiving a job offer is 8.70% in the Human Interviewer condition” |
| out_job_started | Started job | fraction | up | labour_market |  | employment_hiring | worker | Administrative data | p. 16 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job” |
| out_retention_30d | Employed after one month | fraction | up | labour_market |  | employment_hiring | worker | Administrative data | p. 16 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” |
| out_retention_60d | Employed after two months | fraction | up | labour_market |  | employment_hiring | worker | Administrative data | p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months” |
| out_retention_90d | Employed after three months | fraction | up | labour_market |  | employment_hiring | worker | Administrative data | p. 17 ✓ “18% higher after three months” |
| out_retention_120d | Employed after four months | fraction | up | labour_market |  | employment_hiring | worker | Administrative data | p. 17 ✓ “and 19% higher after four months” |
| out_voluntary_separation | Voluntary separation rate | fraction | neutral | labour_market |  | employment_hiring | worker | Employer records | p. 18 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily” |
| out_aht | Average handle time | minutes | down | performance | duration | productivity_time | worker | Employer performance data | p. 19 ✓ “The first is average handle time, the average number of minutes a worker spends handling a customer request from start to finish.” |
| out_qa_score | Quality assurance score | 0-100 scale | up | performance | rating | productivity_quality | worker | Employer review | p. 19 ✓ “The second is the quality assurance score (between 0 and 100), the employer’s assessment of a worker’s quality in handling customer requests” |
| out_csat | Customer satisfaction score | 0-100 scale | up | performance | rating | productivity_quality | recipient | Customer feedback | p. 21 ✓ “The third is the customer satisfaction score (between 0 and 100),15 which measures customer feedback elicited after a request” |
| out_offer_acceptance | Job offer acceptance rate | fraction | up | behaviour |  | behaviour | worker | Administrative data | p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%.” |
| out_language_test | Language test score | 1-6 scale | up | performance | rating | productivity_quality | worker | Standardized test | p. 11 ✓ “Scores are based on the CEFR framework (six categories from A1-beginner to C2-proficient).” |
| out_analytical_test | Analytical test score | 0-100 scale | up | performance | rating | productivity_quality | worker | Standardized test | p. 11 ✓ “Performance is aggregated across the three individual parts into a score from 0 to 100.” |
| out_topics_covered | Percentage of topics covered | percentage | up | performance | completion_share | productivity_time | worker | NLP of transcripts | p. 23 ✓ “the percentage of topics covered, i.e., how many out of all topics the recruiter covered” |
| out_var_topics_covered | Variance of topics covered | variance | neutral | performance | dispersion | performance_dispersion | worker | NLP of transcripts | p. 23 ✓ “Moreover, the variance of topics covered is significantly lower relative to the Human Interviewer condition” |
| out_topic_order_corr | Correlation actual with guideline topic order | Kendall's tau | up | performance | other | productivity_quality | worker | NLP of transcripts | p. 23 ✓ “the correlation of the actual with guideline topic order (using Kendall’s τ), measuring how closely recruiters followed the guideline topic order” |
| out_var_topic_order_corr | Variance of correlation actual with guideline topic order | variance | neutral | performance | dispersion | performance_dispersion | worker | NLP of transcripts | p. 23 ✓ “leading to significantly lower variance in the correlation between the actual and guideline order of topics” |
| out_guideline_similarity | Similarity actual with guideline questions | cosine similarity | up | performance | other | productivity_quality | worker | NLP of transcripts | p. 23 ✓ “the similarity of the actual with guideline questions, measuring how closely recruiters phrased questions following the guidelines.” |
| out_question_distance | Question distance score | distance | down | performance | other | productivity_quality | worker | NLP of transcripts | p. 24 ✓ “we compute the distance between each recruiter’s question embedding and the centroid embedding of all recruiters for that topic” |
| out_followup_likelihood | Likelihood that interviewer next move is follow-up question | probability | neutral | behaviour |  | behaviour | worker | NLP of transcripts | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question” |
| out_info_elements | Number of unique information elements elicited per interview | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | worker | NLP of transcripts | p. 28 ✓ “number of unique information elements elicited, which measures the number of distinct information elements for which the interview collected sufficient information” |
| out_comm_signals | Applicant communication signals | index/count | neutral | performance |  | other | worker | NLP of transcripts | p. 28 ✓ “we construct the following eight variables using standard natural language processing methods: (1) vocabulary richness, (2) syntactic complexity, (3) frequency of discourse markers...” |
| out_interview_comprehensive | Interview is comprehensive | fraction | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | worker | NLP of transcripts | p. 83 ✓ “We find that the largest share of interviews is classified as comprehensive interviews, characterized by an organic opening and closing, high applicant engagement, and at least eight distinct covered topics.” |
| out_interview_score | Interview score | 1-3 score | up | performance | rating | productivity_quality | worker | Recruiter rating | p. 30 ✓ “We observe the interview score (1,2,3) with which a recruiter rated an applicant’s interview performance.” |
| out_positive_sentiment | Positive sentiment of interview justification | fraction | up | subjective |  | secondary_outcome | worker | NLP of recruiter comments | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” |
| out_negative_sentiment | Negative sentiment of interview justification | fraction | down | subjective |  | secondary_outcome | worker | NLP of recruiter comments | p. 31 ✓ “In contrast, the fraction of justifications that have negative sentiment is 28% in the former and 38% in the latter.” |
| out_nps | Net promoter score | 1-10 scale | up | subjective |  | secondary_outcome | worker | Survey | p. 34 ✓ “We start by comparing the NPS – how applicants rate their propensity to recommend the recruiting firm to a friend” |
| out_recruiter_knowledge_company | Perceived recruiter knowledge about company | scale | up | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm” |
| out_recruiter_knowledge_role | Perceived recruiter knowledge about role | scale | up | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “or the role (p = 0.11, t-test)” |
| out_time_valued | Perceived time valued by recruiter | scale | up | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “and in the extent to which applicants felt their time was valued by the recruiter (p = 0.24, t-test).” |
| out_relevance_questions | Perceived relevance of questions | scale | up | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “The only notable difference is in the perceived relevance of the interview questions, with applicants rating the AI voice agent as asking slightly more relevant questions” |
| out_recruiter_quality_index | Perceived recruiter quality index | index | up | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “The index of perceived recruiter quality, which averages the individual items, also shows no difference between treatments” |
| out_stressful | Perceived interview quality - stressful | scale | down | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “We find that applicants rate interviews conducted with the AI voice agent as slightly less stressful” |
| out_comfortable | Perceived interview quality - comfortable | scale | up | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “and more comfortable, but the differences are very small and far from significant” |
| out_naturalness | Perceived interview quality - naturalness | scale | up | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “In terms of naturalness, applicants rate the interview experience with the AI voice agent as significantly less natural (p = 0.014, t-test).” |
| out_interview_quality_index | Perceived interview quality index | index | up | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “This results in a higher index of perceived interview quality for human-led interviews than for AI-led interviews (p = 0.076, t-test).” |
| out_followup_flow | Perceived follow-up flow | scale | up | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “When asked about the follow-up flow and the frequency of feedback, the applicants in both treatments rate their experience similarly (follow-up flow: p = 0.78” |
| out_frequency_feedback | Perceived frequency of feedback | scale | up | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “frequency of feedback: p = 0.25, t-test).” |
| out_fairness | Perceived fairness | scale | up | subjective |  | secondary_outcome | worker | Survey | p. 35 ✓ “When asked to rate the fairness of their interview, applicants rate it similarly across both treatments (p = 0.68, t-test).” |
| out_survey_positive_sentiment | Positive sentiment in open-ended feedback | fraction | up | subjective |  | secondary_outcome | worker | NLP of survey responses | p. 35 ✗ “the likelihood that applicants express a positive sentiment is higher in the AI Interviewer condition (p = 0.005, two-sample test of proportion).” |
| out_average_offer_rate | Average job offer rate | fraction | neutral | behaviour |  | behaviour | worker | Administrative data | p. 88 ✓ “Hence, the negative association of the number of applications with offer rates is less pronounced in the AI Interviewer condition relative to the Human Interviewer condition.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_job_offer_all | T1 | T1 vs C | out_job_offer | all applicants |  | ai_vs_no_ai | itt | Table B.5, Figure 1 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Received job offer, for all applicants | p. 16 ✓ “Figure 1 displays the treatment effects in the unconditional sample... applicants interviewed by the AI voice agent have a 1.03 percentage point, or 12%, higher likelihood of receiving a job offer” |
| est_job_started_all | T1 | T1 vs C | out_job_started | all applicants |  | ai_vs_no_ai | itt | Table B.5, Figure 1 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Started job, for all applicants | p. 16 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job” |
| est_retention_30d_all | T1 | T1 vs C | out_retention_30d | all applicants | after one month | ai_vs_no_ai | itt | Table B.5, Figure 1 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after one month, for all applicants, at after one month | p. 16 ✓ “Applicants interviewed by the AI voice agent therefore have an 18% higher unconditional retention rate” |
| est_retention_60d_all | T1 | T1 vs C | out_retention_60d | all applicants | after two months | ai_vs_no_ai | itt | Table B.5, Figure 1 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after two months, for all applicants, at after two months | p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months, 18% higher after three months, and 19% higher after four months” |
| est_retention_90d_all | T1 | T1 vs C | out_retention_90d | all applicants | after three months | ai_vs_no_ai | itt | Table B.5, Figure 1 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after three months, for all applicants, at after three months | p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months, 18% higher after three months, and 19% higher after four months” |
| est_retention_120d_all | T1 | T1 vs C | out_retention_120d | all applicants | after four months | ai_vs_no_ai | itt | Table B.5, Figure 1 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after four months, for all applicants, at after four months | p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months, 18% higher after three months, and 19% higher after four months” |
| est_job_started_cond | T1 | T1 vs C | out_job_started | applicants who accepted an offer |  | ai_vs_no_ai | itt | Table B.6, Figure A.3 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Started job, for applicants who accepted an offer | p. 17 ✗ “We next repeat the analysis among applicants who accepted a job offer... applicants in AI Interviewer who accepted their job offer have significantly higher fractions of job starts” |
| est_retention_30d_cond | T1 | T1 vs C | out_retention_30d | applicants who accepted an offer | after one month | ai_vs_no_ai | itt | Table B.6, Figure A.3 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after one month, for applicants who accepted an offer, at after one month | p. 18 ✓ “The same pattern holds at longer horizons: after two months... after three months... and after four months” |
| est_retention_60d_cond | T1 | T1 vs C | out_retention_60d | applicants who accepted an offer | after two months | ai_vs_no_ai | itt | Table B.6, Figure A.3 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after two months, for applicants who accepted an offer, at after two months | p. 18 ✓ “The same pattern holds at longer horizons: after two months... after three months... and after four months” |
| est_retention_90d_cond | T1 | T1 vs C | out_retention_90d | applicants who accepted an offer | after three months | ai_vs_no_ai | itt | Table B.6, Figure A.3 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after three months, for applicants who accepted an offer, at after three months | p. 18 ✓ “The same pattern holds at longer horizons: after two months... after three months... and after four months” |
| est_retention_120d_cond | T1 | T1 vs C | out_retention_120d | applicants who accepted an offer | after four months | ai_vs_no_ai | itt | Table B.6, Figure A.3 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after four months, for applicants who accepted an offer, at after four months | p. 18 ✓ “The same pattern holds at longer horizons: after two months... after three months... and after four months” |
| est_voluntary_sep | T1 | T1 vs C | out_voluntary_separation | employees who left their jobs |  | ai_vs_no_ai | itt |  | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Voluntary separation rate, for employees who left their jobs | p. 18 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” |
| est_aht | T1 | T1 vs C | out_aht | applicants hired |  | ai_vs_no_ai | itt | Table 1 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Average handle time, for applicants hired | p. 19 ✓ “We compare these productivity measures between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition.” |
| est_qa_score | T1 | T1 vs C | out_qa_score | applicants hired |  | ai_vs_no_ai | itt | Table 1 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Quality assurance score, for applicants hired | p. 19 ✓ “We compare these productivity measures between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition.” |
| est_csat | T1 | T1 vs C | out_csat | applicants hired |  | ai_vs_no_ai | itt | Table 1 | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Customer satisfaction score, for applicants hired | p. 19 ✓ “We compare these productivity measures between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition.” |
| est_offer_acc | T1 | T1 vs C | out_offer_acceptance | applicants who received job offers |  | ai_vs_no_ai | itt |  | In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Job offer acceptance rate, for applicants who received job offers | p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%.” |
| est_offer_acc_choice | T1 | T3 vs T4 | out_offer_acceptance | applicants who received job offers in the Choice condition |  | association | not_applicable |  | In Job application and employment outcomes, Chose AI Interviewer versus Chose Human Interviewer on Job offer acceptance rate, for applicants who received job offers in the Choice condition | p. 34 ✓ “Similarly, we find no significant difference in acceptance rates between applicants who chose the human interviewer and those who chose the AI voice agent” |
| est_offer_acc_human_choice_vs_assigned | T1 | T4 vs C | out_offer_acceptance | applicants who received job offers |  | association | not_applicable |  | In Job application and employment outcomes, Chose Human Interviewer versus Human Interviewer condition on Job offer acceptance rate, for applicants who received job offers | p. 34 ✓ “We find no significant differences in acceptance rates when comparing the Human Interviewer condition with applicants who selected the human interviewer” |
| est_offer_acc_ai_choice_vs_assigned | T1 | T3 vs T1 | out_offer_acceptance | applicants who received job offers |  | association | not_applicable |  | In Job application and employment outcomes, Chose AI Interviewer versus AI Interviewer condition on Job offer acceptance rate, for applicants who received job offers | p. 34 ✓ “or the AI Interviewer condition with those who selected the AI voice agent” |
| est_lang_score_choice | T1 | T3 vs T4 | out_language_test | Choice of Interviewer condition |  | association | not_applicable | Table B.15, Figure A.11 | In Job application and employment outcomes, Chose AI Interviewer versus Chose Human Interviewer on Language test score, for Choice of Interviewer condition | p. 37 ✓ “We start by analyzing the association between applicants’ choices in Choice of Interviewer and their test scores.” |
| est_analytical_score_choice | T1 | T3 vs T4 | out_analytical_test | Choice of Interviewer condition |  | association | not_applicable | Table B.15, Figure A.11 | In Job application and employment outcomes, Chose AI Interviewer versus Chose Human Interviewer on Analytical test score, for Choice of Interviewer condition | p. 37 ✓ “We start by analyzing the association between applicants’ choices in Choice of Interviewer and their test scores.” |
| est_lang_score_ai_choice_vs_assigned | T1 | T3 vs T1 | out_language_test | full sample |  | association | not_applicable | Table B.16 | In Job application and employment outcomes, Chose AI Interviewer versus AI Interviewer condition on Language test score, for full sample | p. 38 ✓ “That is, we compare applicants who got assigned the AI voice agent in AI Interviewer with those who chose it in Choice of Interviewer” |
| est_analytical_score_ai_choice_vs_assigned | T1 | T3 vs T1 | out_analytical_test | full sample |  | association | not_applicable | Table B.16 | In Job application and employment outcomes, Chose AI Interviewer versus AI Interviewer condition on Analytical test score, for full sample | p. 38 ✓ “That is, we compare applicants who got assigned the AI voice agent in AI Interviewer with those who chose it in Choice of Interviewer” |
| est_lang_score_human_choice_vs_assigned | T1 | T4 vs C | out_language_test | full sample |  | association | not_applicable | Table B.16 | In Job application and employment outcomes, Chose Human Interviewer versus Human Interviewer condition on Language test score, for full sample | p. 38 ✓ “and applicants who got assigned the human recruiter in Human Interviewer with those who chose the human recruiter in Choice of Interviewer.” |
| est_analytical_score_human_choice_vs_assigned | T1 | T4 vs C | out_analytical_test | full sample |  | association | not_applicable | Table B.16 | In Job application and employment outcomes, Chose Human Interviewer versus Human Interviewer condition on Analytical test score, for full sample | p. 38 ✓ “and applicants who got assigned the human recruiter in Human Interviewer with those who chose the human recruiter in Choice of Interviewer.” |
| est_topics_covered | T2 | T1 vs C | out_topics_covered | full sample |  | ai_vs_no_ai | itt | Figure 2 | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Percentage of topics covered, for full sample | p. 23 ✓ “we find that an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference” |
| est_var_topics_covered | T2 | T1 vs C | out_var_topics_covered | full sample |  | ai_vs_no_ai | itt |  | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Variance of topics covered, for full sample | p. 23 ✓ “Moreover, the variance of topics covered is significantly lower relative to the Human Interviewer condition” |
| est_topic_order_corr | T2 | T1 vs C | out_topic_order_corr | full sample |  | ai_vs_no_ai | itt | Figure 2 | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Correlation actual with guideline topic order, for full sample | p. 23 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer” |
| est_var_topic_order_corr | T2 | T1 vs C | out_var_topic_order_corr | full sample |  | ai_vs_no_ai | itt |  | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Variance of correlation actual with guideline topic order, for full sample | p. 23 ✓ “leading to significantly lower variance in the correlation between the actual and guideline order of topics” |
| est_guideline_similarity | T2 | T1 vs C | out_guideline_similarity | full sample |  | ai_vs_no_ai | itt | Figure 2 | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Similarity actual with guideline questions, for full sample | p. 23 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer, again a significant difference” |
| est_question_distance | T2 | T1 vs C | out_question_distance | full sample |  | ai_vs_no_ai | itt | Table B.8 | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Question distance score, for full sample | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_followup_spec_def | T2 | T1 vs C | out_followup_likelihood | responses with specificity deficit |  | ai_vs_no_ai | itt | Figure 3 | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Likelihood that interviewer next move is follow-up question, for responses with specificity deficit | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question depending on whether the applicant’s response showed a specificity deficit or a substantive deficit.” |
| est_followup_no_spec_def | T2 | T1 vs C | out_followup_likelihood | responses with no specificity deficit |  | ai_vs_no_ai | itt | Figure 3 | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Likelihood that interviewer next move is follow-up question, for responses with no specificity deficit | p. 29 ✓ “(p = 0.69), and only a small, albeit statistically significant, difference for specificity deficit” |
| est_followup_sub_def | T2 | T1 vs C | out_followup_likelihood | responses with substantive deficit |  | ai_vs_no_ai | itt | Figure 3 | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Likelihood that interviewer next move is follow-up question, for responses with substantive deficit | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question depending on whether the applicant’s response showed a specificity deficit or a substantive deficit.” |
| est_followup_no_sub_def | T2 | T1 vs C | out_followup_likelihood | responses with no substantive deficit |  | ai_vs_no_ai | itt | Figure 3 | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Likelihood that interviewer next move is follow-up question, for responses with no substantive deficit | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question depending on whether the applicant’s response showed a specificity deficit or a substantive deficit.” |
| est_info_elements | T2 | T1 vs C | out_info_elements | full sample |  | ai_vs_no_ai | itt | Figure 3 | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Number of unique information elements elicited per interview, for full sample | p. 27 ✓ “At the same time, the AI voice agent elicits significantly more unique information elements, both at the initial stage and when including the adaptive stage” |
| est_comm_signals | T2 | T1 vs C | out_comm_signals | full sample |  | ai_vs_no_ai | itt | Figure 4 | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Applicant communication signals, for full sample | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| est_interview_comprehensive | T2 | T1 vs C | out_interview_comprehensive | full sample |  | ai_vs_no_ai | itt | Table B.17 | In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Interview is comprehensive, for full sample | p. 85 ✓ “In total, 42% of interviews conducted by the AI voice agent and 39% of interviews conducted by a human recruiter are classified in this way. This difference is significant at the 1% level” |
| est_interview_score_walkin | T3 | T1 vs C | out_interview_score | Walk-in mode |  | ai_vs_no_ai | itt | Figure A.8 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Interview score, for Walk-in mode | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference” |
| est_interview_score_full | T3 | T1 vs C | out_interview_score | full sample |  | ai_vs_no_ai | itt | Table B.10 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Interview score, for full sample | p. 30 ✓ “Appendix Table B.10 replicates the main result of this section using the full sample.” |
| est_positive_sentiment | T3 | T1 vs C | out_positive_sentiment | Walk-in mode |  | ai_vs_no_ai | itt |  | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Positive sentiment of interview justification, for Walk-in mode | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” |
| est_negative_sentiment | T3 | T1 vs C | out_negative_sentiment | Walk-in mode |  | ai_vs_no_ai | itt |  | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Negative sentiment of interview justification, for Walk-in mode | p. 31 ✓ “In contrast, the fraction of justifications that have negative sentiment is 28% in the former and 38% in the latter.” |
| est_interaction_interview_score | T3 | T1 vs C | out_job_offer | Walk-in mode |  | interaction | itt | Table 2 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Walk-in mode | p. 31 ✓ “We find a significant interaction when comparing the influence of each signal in Human Interviewer relative to AI Interviewer.” |
| est_interaction_lang_score | T3 | T1 vs C | out_job_offer | Walk-in mode |  | interaction | itt | Table 2 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Walk-in mode | p. 31 ✓ “The language score is significantly more predictive of offers in AI Interviewer, while the interview score is significantly less predictive.” |
| est_interaction_analytical_score | T3 | T1 vs C | out_job_offer | Walk-in mode |  | interaction | itt | Table 2 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Walk-in mode | p. 34 ✓ “Analytical test score (std.) × AI Interviewer” |
| est_interaction_interview_score_full | T3 | T1 vs C | out_job_offer | full sample |  | interaction | itt | Table B.10 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for full sample | p. 30 ✓ “Appendix Table B.10 replicates the main result of this section using the full sample.” |
| est_interaction_lang_score_full | T3 | T1 vs C | out_job_offer | full sample |  | interaction | itt | Table B.10 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for full sample | p. 30 ✓ “Appendix Table B.10 replicates the main result of this section using the full sample.” |
| est_interaction_analytical_score_full | T3 | T1 vs C | out_job_offer | full sample |  | interaction | itt | Table B.10 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for full sample | p. 30 ✓ “Appendix Table B.10 replicates the main result of this section using the full sample.” |
| est_interaction_interview_score_sub1 | T3 | T1 vs C | out_job_offer | Recruiters who consider interview <= test |  | interaction | itt | Table B.11 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview <= test | p. 32 ✓ “We exploit this heterogeneity by repeating the analysis of Table 2 separately for the sample of recruiters who state in the recruiter survey that the interview score is equally or less important” |
| est_interaction_lang_score_sub1 | T3 | T1 vs C | out_job_offer | Recruiters who consider interview <= test |  | interaction | itt | Table B.11 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview <= test | p. 32 ✓ “We exploit this heterogeneity by repeating the analysis of Table 2 separately for the sample of recruiters who state in the recruiter survey that the interview score is equally or less important” |
| est_interaction_analytical_score_sub1 | T3 | T1 vs C | out_job_offer | Recruiters who consider interview <= test |  | interaction | itt | Table B.11 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview <= test | p. 32 ✓ “We exploit this heterogeneity by repeating the analysis of Table 2 separately for the sample of recruiters who state in the recruiter survey that the interview score is equally or less important” |
| est_interaction_interview_score_sub2 | T3 | T1 vs C | out_job_offer | Recruiters who consider interview > test |  | interaction | itt | Table B.11 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview > test | p. 32 ✗ “and recruiters who state that interview scores are more important. We would expect the previously documented interaction effect... to be stronger” |
| est_interaction_lang_score_sub2 | T3 | T1 vs C | out_job_offer | Recruiters who consider interview > test |  | interaction | itt | Table B.11 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview > test | p. 32 ✗ “and recruiters who state that interview scores are more important. We would expect the previously documented interaction effect... to be stronger” |
| est_interaction_analytical_score_sub2 | T3 | T1 vs C | out_job_offer | Recruiters who consider interview > test |  | interaction | itt | Table B.11 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview > test | p. 32 ✗ “and recruiters who state that interview scores are more important. We would expect the previously documented interaction effect... to be stronger” |
| est_nps | T4 | T1 vs C | out_nps | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Net promoter score, for survey respondents | p. 36 ✓ “the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” |
| est_recruiter_knowledge_company | T4 | T1 vs C | out_recruiter_knowledge_company | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived recruiter knowledge about company, for survey respondents | p. 35 ✓ “no significant differences in how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm (p = 0.58, t-test)” |
| est_recruiter_knowledge_role | T4 | T1 vs C | out_recruiter_knowledge_role | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived recruiter knowledge about role, for survey respondents | p. 35 ✓ “or the role (p = 0.11, t-test)” |
| est_time_valued | T4 | T1 vs C | out_time_valued | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived time valued by recruiter, for survey respondents | p. 35 ✓ “and in the extent to which applicants felt their time was valued by the recruiter (p = 0.24, t-test).” |
| est_relevance_questions | T4 | T1 vs C | out_relevance_questions | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived relevance of questions, for survey respondents | p. 35 ✓ “The only notable difference is in the perceived relevance of the interview questions, with applicants rating the AI voice agent as asking slightly more relevant questions” |
| est_recruiter_quality_index | T4 | T1 vs C | out_recruiter_quality_index | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived recruiter quality index, for survey respondents | p. 35 ✓ “The index of perceived recruiter quality, which averages the individual items, also shows no difference between treatments” |
| est_stressful | T4 | T1 vs C | out_stressful | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived interview quality - stressful, for survey respondents | p. 35 ✓ “We find that applicants rate interviews conducted with the AI voice agent as slightly less stressful” |
| est_comfortable | T4 | T1 vs C | out_comfortable | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived interview quality - comfortable, for survey respondents | p. 35 ✓ “and more comfortable, but the differences are very small and far from significant” |
| est_naturalness | T4 | T1 vs C | out_naturalness | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived interview quality - naturalness, for survey respondents | p. 35 ✓ “In terms of naturalness, applicants rate the interview experience with the AI voice agent as significantly less natural (p = 0.014, t-test).” |
| est_interview_quality_index | T4 | T1 vs C | out_interview_quality_index | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived interview quality index, for survey respondents | p. 35 ✓ “This results in a higher index of perceived interview quality for human-led interviews than for AI-led interviews (p = 0.076, t-test).” |
| est_followup_flow | T4 | T1 vs C | out_followup_flow | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived follow-up flow, for survey respondents | p. 35 ✓ “When asked about the follow-up flow and the frequency of feedback, the applicants in both treatments rate their experience similarly (follow-up flow: p = 0.78” |
| est_frequency_feedback | T4 | T1 vs C | out_frequency_feedback | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived frequency of feedback, for survey respondents | p. 35 ✓ “frequency of feedback: p = 0.25, t-test).” |
| est_fairness | T4 | T1 vs C | out_fairness | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived fairness, for survey respondents | p. 35 ✓ “When asked to rate the fairness of their interview, applicants rate it similarly across both treatments (p = 0.68, t-test).” |
| est_survey_positive_sentiment | T4 | T1 vs C | out_survey_positive_sentiment | survey respondents |  | ai_vs_no_ai | itt |  | In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Positive sentiment in open-ended feedback, for survey respondents | p. 35 ✗ “the likelihood that applicants express a positive sentiment is higher in the AI Interviewer condition (p = 0.005, two-sample test of proportion).” |
| est_average_offer_rate | T3 | T1 vs C | out_average_offer_rate | recruiters |  | interaction | itt | Table E.1 | In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Average job offer rate, for recruiters | p. 88 ✓ “Hence, the negative association of the number of applications with offer rates is less pronounced in the AI Interviewer condition relative to the Human Interviewer condition.” |

## b. The exhibits as printed

### Table 1 (p. 22) — Job performance of applicants hired

Cells found on the page: 31/31 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| AI Interviewer | 1.519 | 1.332 | -0.293 | -0.318 | 1.618 | 1.444 |
| AI Interviewer (SE) | (1.027) | (1.005) | (0.535) | (0.516) | (0.990) | (0.971) |
| Dependent variable mean | 23.992 | 23.992 | 86.265 | 86.265 | 66.946 | 66.946 |
| Observations | 7,560 | 7,560 | 4,512 | 4,512 | 3,877 | 3,877 |
| R2 | 0.295 | 0.303 | 0.361 | 0.380 | 0.450 | 0.470 |
| Client FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Month & tenure FE | – | Yes | – | Yes | – | Yes |

*Notes:* Notes:The table shows OLS estimates of differences in worker job performance by treatment condition.AI intervieweris an indicator equal to one if the interview leading to the hiring of the worker was AI-led, and zero if it was human-led. The dependent variable in columns (1)-(2) denotes the time (in minutes) a worker spent handling a customer service request, averaged across a month among all requests handled by the worker. The dependent variable in (3)-(4) is a monthly quality assurance score (from 0 to 100) by the employer about the worker, where higher scores indicate better performance by the worker. The dependent variable in (5)-(6) is satisfaction reported by customers for requests handled by a worker (from 0 to 100), averaged across a month. Observations for this regression are at the worker-month level, and all standard errors are clustered at the worker level. Significance levels:∗ p <0.1,∗∗ p <0.05, ∗∗∗p <0.01.

### Table 2 (p. 34) — Predicting job offer decisions of recruiters

Cells found on the page: 31/31 (table_cells).

|  | (1) | (2) |
|---|---|---|
| Interview score (std.) | 0.091 *** | 0.100*** |
| Interview score (std.) (SE) | (0.010) | (0.010) |
| Language test score (std.) | 0.108 *** | 0.115*** |
| Language test score (std.) (SE) | (0.010) | (0.010) |
| Analytical test score (std.) | 0.034 *** | 0.028*** |
| Analytical test score (std.) (SE) | (0.011) | (0.010) |
| Interview score (std.) × AI Interviewer | -0.047*** | -0.029** |
| Interview score (std.) × AI Interviewer (SE) | (0.012) | (0.012) |
| Language test score (std.) × AI Interviewer | 0.028** | 0.022* |
| Language test score (std.) × AI Interviewer (SE) | (0.012) | (0.011) |
| Analytical test score (std.) × AI Interviewer | -0.003 | 0.001 |
| Analytical test score (std.) × AI Interviewer (SE) | (0.012) | (0.012) |
| Mean DV in Human Interviewer | 0.38 | 0.38 |
| Controls and fixed effects | – | Yes |
| Observations | 9,965 | 9,864 |
| R2 | 0.118 | 0.218 |

*Notes:* Notes: The table shows OLS estimates predicting job offer decisions of recruiters using standardized test scores and interview scores. The dependent variable is a dummy equal to one if an application led to a job offer. Test scores are standardized. “AI Interviewer” is a dummy equal to one if the application was in the AI Interviewer condition, and zero if the application was in the Human Interviewer condition. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: ∗ p < 0.1,∗∗ p < 0.05, ∗∗∗ p < 0.01.

### Table B.1 (p. 56) — Topics covered in the interviews

Cells found on the page: 1/1 (table_cells).

| Topic | Applicability | Example of question | Key signal(s) |
|---|---|---|---|
| Introduction | All | “Hi [name], thanks for applying to [Employer]. Is now still a good time to chat about your experience?” | Professionalism; applicant readiness |
| Source verification | All | “Out of curiosity, where did you see this opening advertised?” | Channel efficacy; genuine interest |
| Location and commute | On-site roles | “Where are you based and roughly how long would the drive to our [city] site take?” | Commute feasibility; punctuality risk |
| Motivation & attrition risks | All | “What attracted you to this opportunity and how does it align with your longer-term goals?” | Engagement; values alignment; Availability |
| Education verification | All | “Let’s talk education—what’s the highest level you finished, and do you foresee returning to school?” | Job readiness; upskilling intent |
| Compensation expectations | All | “The role pays between [range]. Where do your salary expectations sit?” | Pay realism; negotiation stance |
| Employment history | ≥1 prior job | “Walk me through your recent call-center roles—volumes handled, key results, and why you moved on.” | Experience depth; performance flags |
| Re-hire eligibility check | Former employees | “Have you worked for [Employer] before? If so, where and who was your supervisor?” | Prior standing; boomerang potential |
| Availability | All | “If selected, when could you start? Are you deep in any other interview processes?” | Speed-to-hire; offer risk |
| Data verification | All | “For our records, could you confirm the best phone, Viber, and an emergency contact?” | Contact accuracy; compliance |
| Needs assessment | Remote | “Do you have reliable internet and a laptop/PC at home for assessments?” | Tech readiness |
| Profiling | All | “Have you ever worked for [firm] before?” | Experience depth |
| Further procedure | All | [Explanation of further procedure] | Tech readiness |
| Wrap-up & referrals | All | “That’s everything from my side—any questions for me? And do you know anyone else who might thrive here?” | Applicant curiosity; referral leads |

### Table B.2 (p. 57) — Interview performance scoring system

Cells found on the page: 3/3 (table_cells).

| Score | Label | Assessment | Applicant engagement | Outcome predictions |
|---|---|---|---|---|
| 3 | Good | Clear, concise communication; strong problemsolving and critical thinking; solid grasp of role and firm | Shows keen interest; asks relevant questions | High probability of accepting offer and high job show rates and performance |
| 2 | Medium | Adequate communication; basic problem-solving; satisfactory but improvable grasp of role and firm | Moderate interest; engages intermittently | Uncertain acceptance; average job show rates and performance |
| 1 | Poor | Incoherent or disorganised answers; weak problemsolving; little grasp of role or firm | Low interest; few or irrelevant questions | Low acceptance likelihood; high likelihood of low job show rates and performance |

### Table B.3 (p. 57) — Client firm industries

Cells found on the page: 11/11 (table_cells).

| Client firm sector | Percentage (%) (n = 41) |
|---|---|
| Technology | 22.00 |
| Finance | 14.60 |
| Transportation | 14.60 |
| Tourism | 9.80 |
| Healthcare | 7.30 |
| Insurance | 7.30 |
| Telecommunication | 7.30 |
| Hospitality | 4.90 |
| Manufacturing | 4.90 |
| Retail | 4.90 |
| Energy | 2.40 |

*Notes:* Notes: Distribution of client firm industries for which the company is hiring customer service representatives.

### Table B.4 (p. 58) — Treatment balance tests

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Full sample**

**Panel A: Full sample**
| Variable | Human Interviewer (1) | AI Interviewer (2) | Choice of Interviewer (3) | H0: (1) = (2) p-value (4) | H0: (1) = (3) p-value (5) | H0: (2) = (3) p-value (6) |
|---|---|---|---|---|---|---|
| Gender (Women=1) | 0.60 | 0.60 | 0.61 | 0.21 | 0.50 | 0.04 |
| Source is referral | 0.19 | 0.19 | 0.19 | 0.96 | 0.38 | 0.26 |
| Source is digital ad | 0.59 | 0.59 | 0.59 | 0.47 | 0.85 | 0.34 |
| Mode is Walk-in | 0.26 | 0.26 | 0.26 | 0.45 | 0.66 | 0.85 |
| Initial engagement score | 37.06 | 37.12 | 37.21 | 0.80 | 0.62 | 0.73 |
| Observations | 13,557 | 40,103 | 13,396 |  |  |  |

**Panel Panel B: Walk-in mode**

**Panel B: Walk-in mode**
| Variable | Human Interviewer (1) | AI Interviewer (2) | Choice of Interviewer (3) | H0: (1) = (2) p-value (4) | H0: (1) = (3) p-value (5) | H0: (2) = (3) p-value (6) |
|---|---|---|---|---|---|---|
| Gender (Women=1) | 0.56 | 0.56 | 0.56 | 1.00 | 0.84 | 0.86 |
| Source is referral | 0.12 | 0.11 | 0.11 | 0.54 | 0.62 | 0.36 |
| Source is digital ad | 0.05 | 0.06 | 0.06 | 0.74 | 0.70 | 0.55 |
| Observations | 3,478 | 10,421 | 3,469 |  |  |  |

**Panel Panel C: Remote mode**

**Panel C: Remote mode**
| Variable | Human Interviewer (1) | AI Interviewer (2) | Choice of Interviewer (3) | H0: (1) = (2) p-value (4) | H0: (1) = (3) p-value (5) | H0: (2) = (3) p-value (6) |
|---|---|---|---|---|---|---|
| Gender (Women=1) | 0.62 | 0.61 | 0.62 | 0.15 | 0.48 | 0.02 |
| Source is referral | 0.22 | 0.22 | 0.22 | 0.66 | 0.63 | 0.30 |
| Source is digital ad | 0.77 | 0.77 | 0.78 | 0.66 | 0.66 | 0.32 |
| Initial engagement score | 50.48 | 50.42 | 50.48 | 0.75 | 0.99 | 0.73 |
| Observations | 10,079 | 29,682 | 9,927 |  |  |  |

*Notes:* Notes:Columns (1) - (3) display mean values of variables for the three treatments. “Source is referral” and “Source is digital ad” are binary variables equal to one if the applicant applied through a referral or a digital job advertisement, respectively. Columns (4) - (6) display p-values obtained using pairwise t-tests (variable “Initial engagement score”) or proportion tests (all other variables).

### Table B.5 (p. 59) — Treatment effect on key recruiting outcomes among all applicants

Cells found on the page: 60/60 (table_cells).

**Panel Panel A:**

**Panel A:**
|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| AI Interviewer | 0.0104*** | 0.0101*** | 0.0101*** | 0.0106*** | 0.0102*** | 0.0102*** | 0.0091*** | 0.0088*** | 0.0088*** |
| AI Interviewer (SE) | (0.0028) | (0.0026) | (0.0037) | (0.0023) | (0.0023) | (0.0032) | (0.0022) | (0.0021) | (0.0031) |
| Mean DVHuman Interviewer | 0.0870 | 0.0870 | 0.0870 | 0.0565 | 0.0571 | 0.0571 | 0.0498 | 0.0504 | 0.0504 |
| Controls and fixed effects | – | Yes | Yes | – | Yes | Yes | – | Yes | Yes |
| Clustering | App. | App. | Rec. | App. | App. | Rec. | App. | App. | Rec. |
| Observations | 53,660 | 52,367 | 52,367 | 53,660 | 52,367 | 52,367 | 53,660 | 52,367 | 52,367 |
| R2 | 0.0002 | 0.1683 | 0.1683 | 0.0004 | 0.1098 | 0.1098 | 0.0003 | 0.0984 | 0.0984 |

**Panel Panel B:**

**Panel B:**
|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| AI Interviewer | 0.0087*** | 0.0081*** | 0.0081*** | 0.0081*** | 0.0076*** | 0.0076*** | 0.0082*** | 0.0077*** | 0.0077*** |
| AI Interviewer (SE) | (0.0021) | (0.0021) | (0.0030) | (0.0021) | (0.0020) | (0.0028) | (0.0021) | (0.0020) | (0.0026) |
| Mean DVHuman Interviewer | 0.0463 | 0.0469 | 0.0469 | 0.0442 | 0.0448 | 0.0448 | 0.0438 | 0.0444 | 0.0444 |
| Controls and fixed effects | – | Yes | Yes | – | Yes | Yes | – | Yes | Yes |
| Clustering | App. | App. | Rec. | App. | App. | Rec. | App. | App. | Rec. |
| Observations | 53,660 | 52,367 | 52,367 | 53,660 | 52,367 | 52,367 | 53,660 | 52,367 | 52,367 |
| R2 | 0.0003 | 0.0893 | 0.0893 | 0.0003 | 0.0843 | 0.0843 | 0.0003 | 0.0836 | 0.0836 |

*Notes:* Notes:The table shows OLS estimates analyzing the treatment effect of receiving an AI voice agent instead of a human recruiter in an interview on several recruitment outcome variables. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are either clustered at the applicant level (“App.“ in row “Clustering”) or recruiter level (“Rec”). Significance levels:∗p<0.1,∗∗p<0.05, ∗∗∗p<0.01.

### Table B.6 (p. 60) — Treatment effect on key recruiting outcomes among applicants who accepted an offer

Cells found on the page: 60/60 (table_cells).

**Panel Panel A:**

**Panel A:**
|  | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|
| AI Interviewer | 0.0452*** | 0.0364** | 0.0364* | 0.0372** | 0.0351** | 0.0351* |
| AI Interviewer (SE) | (0.0158) | (0.0156) | (0.0219) | (0.0167) | (0.0166) | (0.0194) |
| Mean DVHuman Interviewer | 0.6884 | 0.6962 | 0.6962 | 0.6060 | 0.6132 | 0.6132 |
| Controls and fixed effects | – | Yes | Yes | – | Yes | Yes |
| Clustering | App. | App. | Rec. | App. | App. | Rec. |
| Observations | 4,708 | 4,575 | 4,575 | 4,708 | 4,575 | 4,575 |
| R2 | 0.0018 | 0.0700 | 0.0700 | 0.0011 | 0.0611 | 0.0611 |

**Panel Panel B:**

**Panel B:**
|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| AI Interviewer | 0.0359** | 0.0326* | 0.0326 | 0.0325* | 0.0287* | 0.0287 | 0.0334* | 0.0297* | 0.0297* |
| AI Interviewer (SE) | (0.0170) | (0.0170) | (0.0201) | (0.0171) | (0.0171) | (0.0183) | (0.0171) | (0.0172) | (0.0172) |
| Mean DVHuman Interviewer | 0.5634 | 0.5708 | 0.5708 | 0.5371 | 0.5443 | 0.5443 | 0.5326 | 0.5396 | 0.5396 |
| Controls and fixed effects | – | Yes | Yes | – | Yes | Yes | – | Yes | Yes |
| Clustering | App. | App. | Rec. | App. | App. | Rec. | App. | App. | Rec. |
| Observations | 4,708 | 4,575 | 4,575 | 4,708 | 4,575 | 4,575 | 4,708 | 4,575 | 4,575 |
| R2 | 0.0010 | 0.0525 | 0.0525 | 0.0008 | 0.0518 | 0.0518 | 0.0008 | 0.0522 | 0.0522 |

*Notes:* Notes:The table shows OLS estimates analyzing the treatment effect of receiving an AI voice agent instead of a human recruiter in an interview on several recruitment outcome variables. The sample is restricted to those applicants who accepted a job offer. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are either clustered at the applicant level (“App.“ in row “Clustering”) or recruiter level (“Rec”). Significance levels:∗p<0.1,∗∗p<0.05, ∗∗∗p<0.01.

### Table B.7 (p. 61) — Predicting job offer decisions with interview variables

Cells found on the page: 25/25 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| Interview score by recruiter | 0.249 *** | 0.193*** | 0.147*** |  |  |  |
| Interview score by recruiter (SE) | (0.008) | (0.016) | (0.018) |  |  |  |
| Sentiment of interview justification by recruiter |  |  |  | 0.194 *** | 0.157*** | 0.095*** |
| Sentiment of interview justification by recruiter (SE) |  |  |  | (0.009) | (0.014) | (0.015) |
| Test completed | – | Yes | Yes | – | Yes | Yes |
| Test scores included | – | – | Yes | – | – | Yes |
| Controls and fixed effects | – | – | Yes | – | – | Yes |
| Observations | 4,661 | 2,477 | 2,477 | 3,430 | 1,880 | 1,880 |
| R2 | 0.179 | 0.049 | 0.237 | 0.139 | 0.059 | 0.248 |

*Notes:* Notes:The table shows OLS estimates analyzing the predictive power of interview variables on job offer decisions in theHuman Interviewercondition. The dependent variable is an indicator equal to one if an application leads to a job offer, and zero otherwise. “Interview score by recruiter” is the 1,2,3 score that recruiters assign to applicants’ interview performance, with higher values indicating higher performance. “Sentiment of interview text assessment by recruiter” is a 1, 0, -1 coded variable indicating whether the sentiment of the text with which recruiters describe applicants’ interview performance is positive, neutral or negative, respectively. In columns (2) and (4), we additionally include control variables, fixed effects, and applicants’ test scores in the standardized language and analytical test. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels:∗ p <0.1,∗∗ p <0.05, ∗∗∗p <0.01.

### Table B.8 (p. 61) — Treatment differences in the distance between average and actual recruiter question

Cells found on the page: 60/60 (table_cells).

| Topic | % of interviews covered (1) | AI Interviewer distance score (2) | Human Interviewer distance score (3) | H0: (2) = (3) p-value (4) |
|---|---|---|---|---|
| Introduction | 99.5% | 0.103 | 0.217 | p <0.001 |
| Source verification | 2.1% | 0.486 | 0.364 | p <0.001 |
| Location and commute | 65.7% | 0.166 | 0.288 | p <0.001 |
| Motivation & attrition risks – Motivation and goals | 58.4% | 0.091 | 0.332 | p <0.001 |
| Motivation & attrition risks – Shifting schedule | 56.9% | 0.046 | 0.189 | p <0.001 |
| Motivation & attrition risks – Age verification | 55.8% | 0.041 | 0.330 | p <0.001 |
| Motivation & attrition risks – Training | 51.0% | 0.027 | 0.248 | p <0.001 |
| Motivation & attrition risks – Planned vacation | 52.2% | 0.031 | 0.101 | p <0.001 |
| Motivation & attrition risks – Other | 55.4% | 0.118 | 0.341 | p <0.001 |
| Education verification | 53.8% | 0.089 | 0.187 | p <0.001 |
| Compensation expectations | 53.2% | 0.035 | 0.208 | p <0.001 |
| Employment history | 54.3% | 0.141 | 0.272 | p <0.001 |
| Re-hire eligibility check | 64.2% | 0.041 | 0.270 | p <0.001 |
| Availability | 52.2% | 0.099 | 0.276 | p <0.001 |
| Data verification | 51.7% | 0.095 | 0.254 | p <0.001 |
| Needs assessment | 0.50% | 0.462 | 0.360 | p <0.05 |
| Profiling | 8.3% | 0.283 | 0.445 | p <0.001 |
| Further procedure | 49.4% | 0.064 | 0.326 | p <0.001 |
| Wrap-up & referrals – Referral | 0.3% | 0.412 | 0.341 | p >0.10 |
| Wrap-up & referrals – Closing | 65.6% | 0.191 | 0.301 | p <0.001 |

*Notes:* Notes:P-values are obtained from pairwise t-tests and adjusted for multiple hypothesis testing using the Bonferroni correction.

### Table B.9 (p. 62) — Information elicited during interviews and applicant outcomes

Cells found on the page: 50/50 (table_cells).

**Panel Panel A: Response deficits**

**Panel A: Response deficits**
|  | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Specificity deficit (interview average) | -0.0425 *** | -0.0425* | -0.0209*** | -0.0209 |
| Specificity deficit (interview average) (SE) | (0.0081) | (0.0223) | (0.0066) | (0.0135) |
| Substantive response deficit (interview average) | -0.1084 *** | -0.1084*** | -0.0681*** | -0.0681*** |
| Substantive response deficit (interview average) (SE) | (0.0079) | (0.0165) | (0.0064) | (0.0112) |
| Mean dependent variable | 0.1476 | 0.1476 | 0.0902 | 0.0902 |
| Pre-treatment controls | Yes | Yes | Yes | Yes |
| Fixed effects | Yes | Yes | Yes | Yes |
| Clustering | App. | Rec. | App. | Rec. |
| Observations | 25,136 | 25,136 | 25,136 | 25,136 |
| R2 | 0.1892 | 0.1892 | 0.1214 | 0.1214 |

**Panel Panel B: Information collection**

**Panel B: Information collection**
|  | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Unique information elements elicited | 0.0064 *** | 0.0064*** | 0.0040*** | 0.0040*** |
| Unique information elements elicited (SE) | (0.0002) | (0.0006) | (0.0002) | (0.0005) |
| Mean dependent variable | 0.1571 | 0.1571 | 0.0961 | 0.0961 |
| Pre-treatment controls | Yes | Yes | Yes | Yes |
| Fixed effects | Yes | Yes | Yes | Yes |
| Clustering | App. | Rec. | App. | Rec. |
| Observations | 23,396 | 23,396 | 23,396 | 23,396 |
| R2 | 0.1975 | 0.1975 | 0.1259 | 0.1259 |

*Notes:* Notes: The table shows OLS estimates predicting applicant outcomes with interview-process measures. Panel A includes the interview-average specificity deficit and substantive response deficit across applicant responses. Panel B includes the number of unique information elements elicited during the interviews. “Received job offer” is an indicator equal to one if an applicant received a job offer. “30-day retention” is an indicator equal to one if the applicant met the 30-day retention threshold. All columns include an applicant’s gender, source of application, pre-treatment engagement score, and whether the applicant previously applied to any firm job posting, as well as week, recruiter, application site, and job posting fixed effects. Treatment is not included as a regressor. An observation is an application. Standard errors in parentheses are clustered at the applicant level in Columns (1) and (3), and at the recruiter level in Columns (2) and (4), in each panel. Significance levels:∗ p < 0.1, ∗∗ p < 0.05, ∗∗∗ p < 0.01.

### Table B.10 (p. 63) — Predicting job offer decisions of recruiters in the full sample

Cells found on the page: 31/31 (table_cells).

|  | (1) | (2) |
|---|---|---|
| Interview score (std.) | 0.077 *** | 0.088*** |
| Interview score (std.) (SE) | (0.010) | (0.010) |
| Language test score (std.) | 0.109 *** | 0.111*** |
| Language test score (std.) (SE) | (0.010) | (0.009) |
| Analytical test score (std.) | 0.033 *** | 0.029*** |
| Analytical test score (std.) (SE) | (0.010) | (0.010) |
| Interview score (std.) × AI Interviewer | -0.038*** | -0.026** |
| Interview score (std.) × AI Interviewer (SE) | (0.011) | (0.011) |
| Language test score (std.) × AI Interviewer | 0.015 | 0.015 |
| Language test score (std.) × AI Interviewer (SE) | (0.011) | (0.010) |
| Analytical test score (std.) × AI Interviewer | -0.003 | 0.001 |
| Analytical test score (std.) × AI Interviewer (SE) | (0.011) | (0.011) |
| Mean DV in Human Interviewer | 0.38 | 0.37 |
| Controls and fixed effects | – | Yes |
| Observations | 12,934 | 12,732 |
| R2 | 0.102 | 0.211 |

*Notes:* Notes: The table shows OLS estimates predicting job offer decisions of recruiters using standardized test scores and interview scores. The dependent variable is a dummy equal to one if an application led to a job offer. Test scores are standardized. “AI Interviewer” is a dummy equal to one if the application was in the AI Interviewer condition, and zero if the application was in the Human Interviewer condition. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: ∗ p < 0.1,∗∗ p < 0.05, ∗∗∗ p < 0.01.

### Table B.11 (p. 64) — Heterogeneity in predicting job offer decisions of recruiters

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Interview score (std.) | 0.087 *** | 0.117*** | 0.142*** | 0.120*** |
| Interview score (std.) (SE) | (0.016) | (0.015) | (0.026) | (0.028) |
| Language test score (std.) | 0.067 *** | 0.077*** | 0.107*** | 0.114*** |
| Language test score (std.) (SE) | (0.015) | (0.015) | (0.029) | (0.030) |
| Analytical test score (std.) | 0.027 * | 0.012 | 0.026 | 0.016 |
| Analytical test score (std.) (SE) | (0.016) | (0.015) | (0.029) | (0.029) |
| Interview score (std.) × AI Interviewer | -0.021 | -0.024 | -0.086*** | -0.059* |
| Interview score (std.) × AI Interviewer (SE) | (0.018) | (0.017) | (0.029) | (0.031) |
| Language test score (std.) × AI Interviewer | 0.042** | 0.036** | 0.045 | 0.038 |
| Language test score (std.) × AI Interviewer (SE) | (0.017) | (0.016) | (0.031) | (0.032) |
| Analytical test score (std.) × AI Interviewer | -0.001 | 0.006 | 0.026 | 0.031 |
| Analytical test score (std.) × AI Interviewer (SE) | (0.018) | (0.017) | (0.032) | (0.031) |
| Mean DV in Human Interviewer | 0.32 | 0.32 | 0.42 | 0.41 |
| Controls and fixed effects | – | Yes | – | Yes |
| Observations | 4,574 | 4,538 | 2,147 | 2,091 |
| R2 | 0.101 | 0.243 | 0.152 | 0.242 |

*Notes:* Notes: The table shows OLS estimates predicting job offer decisions of recruiters using standardized test scores and interview scores. The dependent variable is an indicator variable equal to one if an application led to a job offer. Test scores are standardized. “AI Interviewer” is an indicator variable equal to one if the application was in the AI Interviewer condition, and zero if the application was in theHuman Interviewer condition. We split the sample by recruiters who state in the recruiter survey that interview scores are equally or less important than the test scores for offer decisions (columns (1)-(2)) and recruiters who state that interview scores are more important (columns (3)-(4)). Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: ∗ p < 0.1,∗∗ p < 0.05, ∗∗∗ p < 0.01.

### Table B.12 (p. 65) — Categories of open-ended survey responses

Cells found on the page: 0/0 (empty).

| Category | Definition | Example response |
|---|---|---|
| Comfortable and positive experience | Applicant mentions that they had a comfortable and positive experience. | “Yes, thank you, I just want to say I really appreciated how welcoming and professional the interview felt. The questions were thoughtful, and it gave me a clear picture of the role and firm culture. It made me even more interested in being part of the team. Thanks again for the opportunity!” |
| Short uninformative response | Applicant gave a short answer, expressing that they have nothing to add. | “Nothing else.” |
| Problems with audio or questions | Applicant mentions a problematic interview experience due to misunderstanding of answers, frequent interruptions, or imperfect audio quality. | “The line is getting cut a lot and I haven’t answered the question yet but the interviewer is already asking another question.” |
| Clear audio and instructions | Applicant mentions that instructions and speaker audio were clear. | “I love how AI speaks clearly and how he/she ask about specific questions that need to be clear.” |
| Excitement to join firm | Applicant mentions their interest and excitement in joining the firm. | “It’s great and i hope I can join the team” |
| Problems with AI voice agent | Applicant mentions problems with the AI voice agent, such as a lack of understanding of applicant input, clarity or emotional cues. | “AI is a useful tool for interviews and makes the process easier. However, it’s different from talking to a real person. Sometimes, when I reply, the AI doesn’t fully understand me, which can lead to misunderstandings. That makes communication a bit challenging at times.” |
| Feeling nervous | Applicant mentions that they were nervous for their first job interview. | “It’s good, I didn’t really give my best answers to the interview since I was nervous because its my first time interview but for first timer it was good.” |
| Feeling unfairly judged | Applicant feels or expresses concern about being unfairly judged by the interviewer | “Aside of not having a bpo experiences, there were questions that I felt and think may impact my application. I just hope my application be considered nor not discriminate of how I speak in English” |
| Prefer human interviewer | Applicant prefers to be interviewed by a human interviewer. | “Sometimes, you would need to have human interaction on these types of interviews.” |
| Discussed follow-up | Applicant discusses follow-up procedures. | “From the day i passed my final interview until now i didnt received any notification from you.” |
| Other | Applicant responses that could not be classified into the other categories. | “What can you advice of the people got hired in BPO” |

### Table B.13 (p. 66) — Timing of survey invitation balance tests

Cells found on the page: 23/23 (table_cells).

| Variable | Post interview (1) | Post recruitment (2) | H0: (1) = (2) p-value (3) |
|---|---|---|---|
| Net promoter score | 8.98 | 8.91 | 0.37 |
| Perceived impact of AI index (direction) | 0.28 | 0.26 | 0.77 |
| Perceived impact of AI index (magnitude) | 2.37 | 2.35 | 0.63 |
| Perceived recruiter quality index | 3.79 | 3.76 | 0.23 |
| Perceived interview quality index | 3.77 | 3.75 | 0.73 |
| Knowledge of AI | 2.48 | 2.35 | 0.10 |
| Usage of AI | 6.74 | 6.45 | 0.19 |
| Observations | 1,844 | 920 |  |

*Notes:* Notes: Columns (1) and (2) display mean values of the survey variables depending on the time in the recruitment process when the survey was sent to applicants. Column (3) displays p-values obtained using a t-test.

### Table B.14 (p. 66) — Predicting applicants’ interviewer choices

Cells found on the page: 9/9 (table_cells).

|  | (1) | (2) |
|---|---|---|
| Perceived impact of AI on applicant (direction) | 0.058 | 0.108 ** |
| Perceived impact of AI on applicant (direction) (SE) | (0.040) | (0.043) |
| Controls and fixed effects | – | Yes |
| Observations | 186 | 177 |
| R2 | 0.011 | 0.241 |

*Notes:* Notes: The table shows OLS estimates predicting applicants’ interviewer choices in the Choice of interviewer treatment using their survey responses. The outcome variable is an indicator variable equal to one if an applicant chose the AI interviewer and zero otherwise. Higher values of “Perceived impact of AI on applicant” indicate a more positive impact of AI on applicants themselves. Controls include an applicant’s gender, source of application, and pre-treatment engagement score. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an applicant. Standard errors in parentheses are clustered at the applicant level. Significance levels: ∗ p < 0.1,∗∗ p < 0.05, ∗∗∗ p < 0.01.

### Table B.15 (p. 67) — Differences in test scores depending on applicants' choice of interviewer

Cells found on the page: 21/21 (table_cells).

|  | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Has chosen AI | -0.227*** | -0.170*** | -2.228*** | -1.665** |
| Has chosen AI (SE) | (0.040) | (0.044) | (0.689) | (0.775) |
| Mean DV when human is chosen | 3.37 | 3.37 | 49.77 | 49.82 |
| Controls and fixed effects | – | Yes | – | Yes |
| Observations | 3,377 | 3,318 | 3,435 | 3,374 |
| R2 | 0.009 | 0.046 | 0.003 | 0.036 |

*Notes:* Notes: The table shows OLS estimates predicting applicants’ test scores using their interviewer choice. “Has chosen AI” is an indicator variable equal to one if an applicant in theChoice of Interviewercondition chose the AI voice agent and zero if they chose the human interviewer. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: ∗ p < 0.1,∗∗ p < 0.05, ∗∗∗ p < 0.01.

### Table B.16 (p. 68) — Differences in test scores when applicants choose instead of being assigned either the human or AI interviewer

Cells found on the page: 42/42 (table_cells).

**Panel Panel A: Choice of AI versus assigned AI interviewer**

**Panel A: Choice of AI versus assigned AI interviewer**
|  | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Has chosen AI | -0.040* | -0.005 | -1.179*** | -0.686* |
| Has chosen AI (SE) | (0.022) | (0.022) | (0.374) | (0.376) |
| Mean DV in assigned AI | 3.18 | 3.18 | 48.72 | 48.62 |
| Controls and fixed effects | – | Yes | – | Yes |
| Observations | 13,857 | 13,601 | 14,120 | 13,861 |
| R2 | 0.000 | 0.033 | 0.001 | 0.025 |

**Panel Panel B: Choice of human versus assigned human interviewer**

**Panel B: Choice of human versus assigned human interviewer**
|  | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Has chosen human | 0.099 ** | 0.036 | 0.598 | -0.091 |
| Has chosen human (SE) | (0.039) | (0.040) | (0.683) | (0.713) |
| Mean DV in assigned human | 3.27 | 3.26 | 49.17 | 49.11 |
| Controls and fixed effects | – | Yes | – | Yes |
| Observations | 3,672 | 3,583 | 3,740 | 3,649 |
| R2 | 0.002 | 0.059 | 0.000 | 0.044 |

*Notes:* Notes: The table shows OLS estimates predicting applicants’ test scores using their interviewer choice. In Panel A, “Has chosen AI” is an indicator variable equal to one if an application was in the Choice of Interviewer condition and the applicant chose the AI voice agent and zero if the application was in theAI interviewer condition instead, where applicants were interviewed by the AI voice agent without a choice. In Panel B, “Has chosen human” is an indicator variable equal to one if an application was in the Choice of Interviewer condition and the applicant chose the human interviewer and zero if the application was in the Human interviewer condition instead, where applicants were interviewed by a human recruiter without a choice. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: ∗ p < 0.1,∗∗ p < 0.05, ∗∗∗ p < 0.01.

### Table B.17 (p. 69) — Treatment differences on transcript data

Cells found on the page: 11/11 (table_cells).

|  | (1) | (2) |
|---|---|---|
| Direct AI Interview | 0.0299*** | 0.0482*** |
| Direct AI Interview (SE) | (0.0116) | (0.0099) |
| Mean DV in Human Interviewer | 0.3879 | 0.3880 |
| Controls and fixed effects | – | Yes |
| Observations | 29,221 | 28,785 |
| R2 | 0.0002 | 0.2086 |

*Notes:* Notes: The table shows OLS estimates analyzing treatment differences between receiving an AI voice agent instead of a human recruiter in an interview on the type of interview. The dependent variable is an indicator variable equal to one if the interview is classified asComprehensive interview and zero otherwise. Comprehensive interview means it opens and closes organically and covers at least eight canonical topics. Controls include an applicant’s gender, source of application, pretreatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: ∗ p < 0.1,∗∗ p < 0.05, ∗∗∗ p < 0.01.

### Table D.1 (p. 86) — Transcript type classification

Cells found on the page: 6/6 (table_cells).

| Category | Definition | Duration | Topic Coverage |
|---|---|---|---|
| Comprehensive Interview | Interview has a natural opening and closure, a high-quality engagement, and contains ≥ eight expected topics. | Average | High ( ≥ 8) |
| AI Aversion | The candidate explicitly expresses an unwillingness to continue speaking with an AI recruiter. | Short | Low |
| Early Screen-Out | Interview ends early because the candidate is immediately disqualified based on a nonnegotiable requirement related to the job (e.g., location). | Short | Very Low (0–2) |
| Midway Screen-Out | Interview ends after some initial engagement due to a mismatch discovered during the conversation (e.g., conflicting school plans). | Medium | Moderate (3–7) |
| Late Screen-Out | Interview proceeds nearly to completion but the candidate fails a final, critical criterion (e.g., rehire status). | Long | High (8+) |
| Telephony Failure | Interview ends due to issues with cellular network, signal loss, or VOIP instability. | Varies | Varies |
| AI System Failure | LLM/voice agent stalls, crashes, or fails to respond in the interview. | Varies | Varies |
| Disengaged Interaction | Applicant is disinterested, unresponsive, and/or distracted during the interview, and the interview has poor continuity. | Varies | Low-Moderate ( < 8) |
| Candidate Unavailability | Applicant states they are unable to talk, and the interview ends for this reason. | Short | Very Low (0–2) |
| Others | Interview type that does not fit in any other category. | Varies | Varies |

### Table E.1 (p. 90) — Association of review experience with job offer rate among recruiters

Cells found on the page: 15/15 (table_cells).

|  | (1) | (2) |
|---|---|---|
| Number of applications assigned to recruiter | -0.00006*** | -0.00013*** |
| Number of applications assigned to recruiter (SE) | (0.00001) | (0.00004) |
| AI Interviewer |  | 0.01862 |
| AI Interviewer (SE) |  | (0.02150) |
| Number of applications assigned to recruiter × AI Interviewer |  | 0.00007** |
| Number of applications assigned to recruiter × AI Interviewer (SE) |  | (0.00003) |
| Recruiters | 112 | 112 |
| Observations | 224 | 224 |
| R2 | 0.03181 | 0.04271 |

*Notes:* Notes: The table shows OLS estimates. The dependent variable is a recruiter’s job offer rate (0-1), i.e., the sum of offers a recruiter gave to applicants during the experiment divided by the total sum of applications evaluated by the recruiter. “Number of applications assigned to recruiter” is the total number of applications a recruiter received per treatment as part of the experiment. In column (1), we pool bothAI interviewer and Human interviewer conditions. In column (2), we add an indicator variable indicating treatment status. An observation is a recruiter-treatment unit. Standard errors in parentheses are clustered at the recruiter level. Significance levels: ∗ p < 0.1,∗∗ p < 0.05, ∗∗∗ p < 0.01.

### Figure 1 (p. 19) — Treatment effect on key recruiting outcomes in the unconditional sample

Bar charts depicting fractions for various job outcomes, separated by AI Interviewer and Human Interviewer conditions. P-values (p < 0.001) are annotated on the figure.

### Figure 2 (p. 24) — Recruiter behavior with respect to standardization

Histograms showing the distribution of topic coverage, sequence correlation, and guideline similarity for both treatments.

### Figure 3 (p. 27) — Recruiter behavior with respect to adaptiveness

Plots of likelihood of follow-up questions and number of unique information elements elicited. P-values are annotated on the chart.

### Figure 4 (p. 32) — Transcript communication signals analysis

Coefficient plots and box plots comparing applicant communication signals.

### Figure A.1 (p. 47) — Recruitment process

A flowchart showing the recruitment stages; does not estimate an effect or describe an arm.

### Figure A.2 (p. 47) — Distribution of applications by recruitment center location

Bar chart of the number of applications per geographical region.

### Figure A.3 (p. 48) — Treatment effect on key recruiting outcomes in the conditional sample

Bar charts depicting fractions for job outcomes among those who accepted offers. P-values are annotated.

### Figure A.4 (p. 49) — Distribution of interviewers' language averaged per interviewer across interviews

Scatter plots of average topic coverage, topic order, and guideline question similarity.

### Figure A.5 (p. 50) — The distribution of hiring-relevant information pieces per treatment and question type

Histograms of unique information elements elicited per interview.

### Figure A.6 (p. 51) — Distribution of follow-up question rates averaged per interviewer across interviews

Scatter plots representing interviewer-level average rates of follow-up.

### Figure A.7 (p. 52) — Transcript variables per treatment

Bar chart with explicit text percentages characterizing the distribution of interview types.

| label | value |
|---|---|
| Human Interviewer: Comprehensive Interview | 39% |
| AI Interviewer: Comprehensive Interview | 42% |
| Human Interviewer: Candidate Unavailability | 9% |
| AI Interviewer: Candidate Unavailability | 14% |
| Human Interviewer: Disengaged Interaction | 9% |
| AI Interviewer: Disengaged Interaction | 12% |
| Human Interviewer: Telephony Failure | 7% |
| AI Interviewer: Telephony Failure | 0% |
| Human Interviewer: AI System Failure | 0% |
| AI Interviewer: AI System Failure | 7% |
| Human Interviewer: AI Aversion | 0% |
| AI Interviewer: AI Aversion | 5% |
| Human Interviewer: Early Screen-Out | 4% |
| AI Interviewer: Early Screen-Out | 12% |
| Human Interviewer: Late Screen-Out | 2% |
| AI Interviewer: Late Screen-Out | 3% |
| Human Interviewer: Midway Screen-Out | 1% |
| AI Interviewer: Midway Screen-Out | 10% |
| Human Interviewer: Others | 1% |
| AI Interviewer: Others | 11% |

Numbers found on the page: 20/20.

### Figure A.8 (p. 52) — Distribution of interview scores across treatments

Bar charts indicating fraction of applicants by interview score (1, 2, 3), across full sample and modes.

| label | value |
|---|---|
| Panel A: Human Interviewer (Score 3) | 14% |
| Panel A: Human Interviewer (Score 2) | 43% |
| Panel A: Human Interviewer (Score 1) | 43% |
| Panel A: AI Interviewer (Score 3) | 14% |
| Panel A: AI Interviewer (Score 2) | 64% |
| Panel A: AI Interviewer (Score 1) | 22% |
| Panel B: Human Interviewer (Score 3) | 18% |
| Panel B: Human Interviewer (Score 2) | 54% |
| Panel B: Human Interviewer (Score 1) | 28% |
| Panel B: AI Interviewer (Score 3) | 17% |
| Panel B: AI Interviewer (Score 2) | 68% |
| Panel B: AI Interviewer (Score 1) | 15% |
| Panel C: Human Interviewer (Score 3) | 6% |
| Panel C: Human Interviewer (Score 2) | 23% |
| Panel C: Human Interviewer (Score 1) | 71% |
| Panel C: AI Interviewer (Score 3) | 10% |
| Panel C: AI Interviewer (Score 2) | 60% |
| Panel C: AI Interviewer (Score 1) | 30% |

Numbers found on the page: 18/18.

### Figure A.9 (p. 53) — Average offer rate of recruiters across treatments

Scatter plots of individual recruiter offer rates across the AI and Human conditions.

### Figure A.10 (p. 54) — Choices of interviewer in the Choice of interviewer condition over time

Bar charts indicating the percentage share of applicants choosing human vs AI over the 14 experimental weeks.

| label | value |
|---|---|
| Panel A: Week 1, Chosen Human | 48% |
| Panel A: Week 1, Chosen AI | 52% |
| Panel A: Week 2, Chosen Human | 35% |
| Panel A: Week 2, Chosen AI | 65% |
| Panel A: Week 3, Chosen Human | 42% |
| Panel A: Week 3, Chosen AI | 58% |
| Panel A: Week 4, Chosen Human | 42% |
| Panel A: Week 4, Chosen AI | 58% |
| Panel A: Week 5, Chosen Human | 29% |
| Panel A: Week 5, Chosen AI | 71% |
| Panel A: Week 6, Chosen Human | 39% |
| Panel A: Week 6, Chosen AI | 61% |
| Panel A: Week 7, Chosen Human | 22% |
| Panel A: Week 7, Chosen AI | 78% |
| Panel A: Week 8, Chosen Human | 27% |
| Panel A: Week 8, Chosen AI | 73% |
| Panel A: Week 9, Chosen Human | 26% |
| Panel A: Week 9, Chosen AI | 74% |
| Panel A: Week 10, Chosen Human | 24% |
| Panel A: Week 10, Chosen AI | 76% |
| Panel A: Week 11, Chosen Human | 25% |
| Panel A: Week 11, Chosen AI | 75% |
| Panel A: Week 12, Chosen Human | 28% |
| Panel A: Week 12, Chosen AI | 72% |
| Panel A: Week 13, Chosen Human | 28% |
| Panel A: Week 13, Chosen AI | 72% |
| Panel A: Week 14, Chosen Human | 40% |
| Panel A: Week 14, Chosen AI | 60% |
| Panel B: Week 1, Chosen Human | 18% |
| Panel B: Week 1, Chosen AI | 82% |
| Panel B: Week 2, Chosen Human | 15% |
| Panel B: Week 2, Chosen AI | 85% |
| Panel B: Week 3, Chosen Human | 17% |
| Panel B: Week 3, Chosen AI | 83% |
| Panel B: Week 4, Chosen Human | 17% |
| Panel B: Week 4, Chosen AI | 83% |
| Panel B: Week 5, Chosen Human | 17% |
| Panel B: Week 5, Chosen AI | 83% |
| Panel B: Week 6, Chosen Human | 20% |
| Panel B: Week 6, Chosen AI | 80% |
| Panel B: Week 7, Chosen Human | 16% |
| Panel B: Week 7, Chosen AI | 84% |
| Panel B: Week 8, Chosen Human | 20% |
| Panel B: Week 8, Chosen AI | 80% |
| Panel B: Week 9, Chosen Human | 19% |
| Panel B: Week 9, Chosen AI | 81% |
| Panel B: Week 10, Chosen Human | 16% |
| Panel B: Week 10, Chosen AI | 84% |
| Panel B: Week 11, Chosen Human | 17% |
| Panel B: Week 11, Chosen AI | 83% |
| Panel B: Week 12, Chosen Human | 18% |
| Panel B: Week 12, Chosen AI | 82% |
| Panel B: Week 13, Chosen Human | 18% |
| Panel B: Week 13, Chosen AI | 82% |
| Panel B: Week 14, Chosen Human | 25% |
| Panel B: Week 14, Chosen AI | 75% |

Numbers found on the page: 40/40.

### Figure A.11 (p. 55) — Distribution of standardized test scores depending on applicants' choice of interviewer

Histograms showing distributions of language and analytical test scores.

### Numbers stated in the text

- p. 5 ✓ “We conducted our natural field experiment in partnership with a recruitment firm2 involving 70,884 applications for entry-level customer service jobs” — Total number of applications in the sample
- p. 5 ✓ “We find that applicants in the Human Interviewer condition receive a job offer in 8.70% of cases, compared with 9.73% in the AI Interviewer condition – a 12% higher likelihood of receiving a job offer.” — Job offer rates across conditions
- p. 5 ✓ “Among all applicants randomized into either treatment, applicants in the AI Interviewer condition also have an 18% higher likelihood of starting their job (p < 0.001) and an 18% higher likelihood of having an employment spell lasting at least 2PSG Global Solutions” — Likelihoods of starting job and retention
- p. 6 ✓ “These positive effects persist at longer horizons: applicants are 19% more likely to be employed after two months, 18% after three months, and 19% after four months.” — Longer term employment likelihoods
- p. 6 ✓ “Conditional on accepting an offer, applicants in the AI Interviewer condition have a 7% higher likelihood of starting their job (p = 0.003) and a 6% higher likelihood of still being employed after one month (p = 0.025), showing that the increases in retention are not solely driven by offer-stage selection.” — Job start and retention rates conditionally on accepted offers
- p. 6 ✓ “In addition, 96% of recruiters state in our recruiter survey that they consider interview performance at least as important as test scores in their offer decisions.” — Recruiter stated importance of interview performance
- p. 7 ✓ “When given the choice, most applicants prefer an AI interviewer over a human recruiter: in the Choice of interviewer condition, 78% choose the AI voice agent.” — Preference rate for AI interviewer
- p. 7 ✓ “A total of 131 recruiters evaluated applicants, with a core group of 43 handling most of them.” — Number of human recruiters evaluating applicants
- p. 10 ✓ “A full-length interview takes between 10 and 20 minutes.” — Duration of an interview
- p. 10 ✓ “There is a maximum of 14 topics that can be covered in each interview (see Appendix Table B.1 for details), and questions are a mix of verification and open-ended questions.” — Number of topics in an interview
- p. 12 ✓ “In our setting, more than 30% of all involuntary separations are due to failed performance reviews according to the company’s records.” — Fraction of involuntary separations due to poor performance
- p. 14 ✓ “Our full sample consists of 70,884 applications that the firm received from March 7 to June 7, 2025.” — Total applications in the sample
- p. 14 ✓ “In total, 17,621 applications are in the Walk-in mode and 53,263 in the Remote mode.” — Applications by recruitment mode
- p. 14 ✓ “Applications were received for 48 different job postings and 41 different client accounts, which operate in technology, insurance, telecommunications, retail, finance, healthcare, and transportation (see Appendix Table B.3 for the full breakdown).” — Number of job postings and clients
- p. 14 ✓ “Applications were processed by 26 different application sites in 19 cities.” — Number of application sites and cities
- p. 14 ✓ “Of the 70,884 applications, 67,056 were found to be eligible and were therefore randomized to one of the three treatment conditions described above.” — Applications eligible and randomized
- p. 14 ✓ “In total, 40,103 applications (59.81%) were randomized into the AI Interviewer condition (10,421 in Walk-in, 29,682 in Remote), 13,557 applications (20.22%) were randomized into the Human Interviewer condition (3,478 in Walk-in, 10,079 in Remote), and 13,396 (19.98%) into the Choice of Interviewer condition (3,469 in Walk-in, 9,927 in Remote).” — Treatment assignment breakdowns
- p. 14 ✓ “In total, 6,319 applications received job offers, and 4,294 successfully started their job and passed the training so that we can match their applications with employee data.” — Number of offers made and jobs started
- p. 15 ✓ “Of all applications, 64,556 were submitted by unique individuals, which means that 5,341 applicants submitted more than one application during the experiment.” — Unique individuals and re-applicants
- p. 15 ✓ “In total, 58% of applicants learn about the job through digital job postings, 19% of applications are submitted through referrals, and the rest through other sources such as word of mouth.” — Sources of applications
- p. 15 ✓ “In total, 60% of applicants were female.” — Percentage of female applicants
- p. 15 ✓ “Applicants were compensated with $2 for answering all questions in the survey, a payment that implies an hourly wage six times higher than the minimum wage.” — Compensation for survey
- p. 15 ✓ “The short version took approximately 2 minutes to complete, was offered without compensation, and contained only a subset of questions (11 in total).” — Short survey features
- p. 15 ✓ “The survey was sent to 19,200 applicants, of whom 2,764 completed it.” — Number of surveys sent and completed
- p. 15 ✓ “This implies a completion rate of 14%.” — Survey completion rate
- p. 15 ✓ “Our sample of applications was assessed by a total of 131 recruiters.” — Number of recruiters
- p. 15 ✓ “On average, each recruiter had 512 applicants assigned to them throughout the experiment (Median = 121, SD = 1,153).” — Average applicants assigned per recruiter
- p. 15 ✓ “A core team of 43 recruiters was assigned 90% of all applications.” — Concentration of applicants assigned to core recruiters
- p. 15 ✓ “The survey was completed by 173 recruiters.” — Recruiters who completed survey
- p. 15 ✓ “Of these, 133 evaluated AI-led interviews and 98 evaluated applicants who participated in the experiment.” — Surveying recruiters evaluating AI
- p. 15 ✓ “These 98 recruiters evaluated 82% of the applicants in our experiment.” — Applications evaluated by surveyed recruiters
- p. 16 ✓ “For offer rates, 36% of recruiters expected applicants to receive lower rates under AI, 49% expected equal rates, and 15% expected higher rates.” — Recruiters' predictions for offer rates
- p. 16 ✓ “For retention, 48% expected workers hired through AI to have lower retention, 39% expected equal retention, and 13% expected higher retention.” — Recruiters' predictions for retention
- p. 16 ✓ “Moreover, 61% expected AI-led interviews to be of lower quality.” — Recruiter prediction of interview quality
- p. 16 ✓ “The likelihood of receiving a job offer is 8.70% in the Human Interviewer condition (1,179 out of 13,557 applicants) and 9.73% in the AI Interviewer condition (3,904 out of 40,103 applicants).” — Job offer probability unconditional
- p. 16 ✓ “Thus, applicants interviewed by the AI voice agent have a 1.03 percentage point, or 12%, higher likelihood of receiving a job offer ( p < 0.001, two-sample proportion test).” — Treatment difference in job offers
- p. 16 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job (p < 0.001, two-sample proportion test).” — Likelihood of job start unconditional
- p. 16 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” — Likelihood of employment one month after start
- p. 19 ✓ “Applicants interviewed by the AI voice agent therefore have an 18% higher unconditional retention rate, corresponding to 0.91 percentage points ( p < 0.001, two-sample proportion test).” — Treatment difference in retention
- p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months, 18% higher after three months, and 19% higher after four months (p < 0.001, p < 0.001, and p < 0.001, respectively, two-sample proportion tests).” — Treatment effect on long-term retention
- p. 17 ✓ “In total, 8.14% of applicants in Human Interviewer accept a job offer (1,104), while this fraction is 8.99% in the AI Interviewer treatment (3,604).” — Job offer acceptance percentages
- p. 17 ✓ “Among applicants who accepted an offer, 68.84% in Human Interviewer and 73.36% in AI Interviewer successfully start their job.” — Job start fraction among accepted offers
- p. 17 ✓ “After one month, 60.60% and 64.32%, respectively, are still employed.” — One-month employment conditional on acceptance
- p. 20 ✓ “in AI Interviewer who accepted their job offer have significantly higher fractions of job starts and one-month employment ( p = 0.003 and p = 0.025, respectively, two-sample proportion test” — Significance of conditional treatment effects
- p. 17 ✓ “The same pattern holds at longer horizons: after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed (p = 0.034); after three months, these numbers are 53.71% and 56.96% ( p = 0.057); and after four months, they are 53.26% and 56.60% ( p = 0.050).” — Conditional effects at longer horizons
- p. 17 ✓ “Accordingly, retention rates are consistently higher in the AI Interviewer condition, and the percentage improvement is stable over time (one month: 6.14%, two months: 6.37%, three months: 6.05%, four months: 6.27%).” — Percentage improvement stability in retention
- p. 18 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” — Voluntary separation rates
- p. 18 ✓ “The corresponding involuntary separation rates are 41.75% and 41.19%, respectively.” — Involuntary separation rates
- p. 21 ✓ “Our dataset consists of raw verbatim transcripts from 34,109 interviews conducted in the Human Interviewer and AI Interviewer conditions.” — Number of raw verbatim transcripts analyzed
- p. 21 ✓ “When asked about the importance of interview performance relative to test scores in determining offers, 33% of recruiters say interview performance is more important, 63% say they are equally important, and only 4% consider test scores more important.” — Recruiters evaluating importance of interview vs test score
- p. 22 ✓ “Each increase in interview score is associated with a 25 percentage-point increase in offer likelihood.” — Predictive power of interview score
- p. 22 ✓ “Conditional on test score performance and our other controls and fixed effects, the increase remains highly significant at 15 percentage points.” — Predictive power of interview score with controls
- p. 23 ✓ “Starting with Panels A and D, which display the percentage of topics covered , we find that an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference ( p < 0.001, two-sample t-test).” — Percentage of topics covered across treatments
- p. 23 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer (p < 0.001, two-sample t-test).” — Correlation of guideline topic order
- p. 23 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer, again a significant difference (p < 0.001, two-sample t-test).” — Similarity of recruiter questions to guideline questions
- p. 24 ✓ “Importantly, when comparing the distribution of recruiter averages with the average of the AI voice agent, we find that the latter achieves a higher similarity to the guideline topic order and questions than 83% and 100% of human recruiters, respectively.” — Comparision of AI standard adherence to human recruiters
- p. 24 ✓ “For the percentage of topic coverage, the AI voice agent achieves higher scores than 61% of human recruiters.” — Topic coverage comparison
- p. 24 ✓ “For comparison, the 25% of human recruiters scoring highest within the respective variable score on average a topic coverage of 61%, a similarity with the guideline topic order and questions of 0.61 and 0.49, respectively.” — Stats for top human recruiters
- p. 24 ✓ “This produces a dataset containing 747,696 conversational moves.” — Size of conversational moves dataset
- p. 27 ✓ “Among all interviewer question types from the AI voice agent, 76.53% are Topic-opening questions, and 22.95% are Adaptive follow-up questions.” — Question types for AI
- p. 27 ✓ “Among human interviewers, these shares are 62.35% and 34.03%, respectively.” — Question types for human recruiters
- p. 27 ✓ “The remaining 0.52% of conversational moves by the AI voice agent and 3.62% of moves by human interviewers are off-topic.” — Fraction of off-topic conversational moves
- p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview; including Adaptive follow-up questions increases this number to 10.06.” — Information elements elicited in human interviews
- p. 27 ✓ “In AI Interviewer, the corresponding numbers are 13.02 and 14.67.” — Information elements elicited in AI interviews
- p. 28 ✓ “Comparing the AI voice agent with human recruiters, we find that only 5% (8%) of human recruiters follow up less often than the AI agent after responses with no specificity (substantive) deficit.” — Comparison of follow-up rates for non-deficient responses
- p. 28 ✓ “By contrast, after responses with a specificity (substantive) deficit, the AI agent follows up more often than 18% (51%) of human recruiters.” — Comparison of follow-up rates for deficient responses
- p. 30 ✓ “For a total of 15,303 applications (88% of all applications in Walk-in), we observe the interview score (1,2,3) with which a recruiter rated an applicant’s interview performance.” — Number of applications observing interview scores
- p. 30 ✓ “For a subset of 10,779 applications, we also observe their justification for the score in an open-ended text format.” — Subset size for text justification
- p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference ( p < 0.001, two-sample t-test).” — Mean interview score across treatments
- p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” — Positive sentiment frequency in interview justification
- p. 31 ✓ “In contrast, the fraction of justifications that have negative sentiment is 28% in the former and 38% in the latter.” — Negative sentiment frequency in interview justification
- p. 31 ✓ “At the same time, the fraction of neutral sentiment justifications is roughly similar across conditions ( AI Interviewer: 41%; Human Interviewer: 38%).” — Neutral sentiment frequency in interview justification
- p. 31 ✓ “Specifically, a one standard deviation increase in interview score is associated with an 8.9 percentage point higher likelihood of offer, keeping performance in language and analytical tests constant, controlling for baseline characteristics and including fixed effects.” — Effect size of interview score on offer likelihood
- p. 31 ✓ “In contrast, a one standard deviation increase in the language and analytical score is associated with an increase of 10.8 and 3.5 percentage points, respectively.” — Effect sizes of test scores on offer likelihood
- p. 33 ✓ “We focus on recruiters who were assigned to review at least 25 applications in Human Interviewer and at least 25 applications in AI Interviewer.” — Minimum reviews criteria for recruiter analysis
- p. 33 ✓ “This leaves us with 61 recruiters out of 131 in the full sample.” — Number of recruiters passing threshold criteria
- p. 33 ✓ “In terms of aggregate offer behavior, we find that 69% of recruiters have a higher average offer rate when reviewing interviews conducted by the AI voice agent relative to reviewing human interviews, while 31% of recruiters have the reverse.” — Proportion of recruiters differentiating offer rates across treatments
- p. 34 ✓ “In total, of the 6,319 job offers made, applicants accepted 5,854, implying a 92.64% acceptance rate.” — Global job offer acceptance rate
- p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%.” — Acceptance rate in Human Interviewer condition
- p. 34 ✓ “The rate is slightly lower in AI Interviewer, at 92.14%.” — Acceptance rate in AI Interviewer condition
- p. 34 ✓ “In the Choice of interviewer condition, 92.73% of applicants who chose the human interviewer accepted an offer, compared to 92.57% of those who chose the AI interviewer.” — Acceptance rates broken down by chosen condition
- p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” — Net Promoter Score across conditions
- p. 35 ✓ “In total, 9.60% of applicants in the Human Interviewer and AI Interviewer conditions provided a response.” — Response rate for open-ended feedback
- p. 35 ✓ “We find that of those applicants who provide a response, in AI Interviewer 71% of the responses have a positive, 14% a negative, and the remaining 14% a neutral sentiment.” — Sentiment breakdown for AI Interviewer
- p. 35 ✓ “In contrast, in the Human Interviewer condition, 52%, 30%, and 19% of responses exhibit positive, negative, and neutral sentiment, respectively.” — Sentiment breakdown for Human Interviewer
- p. 36 ✓ “In total, 45% of responses in AI Interviewer and 19% in Human Interviewer mention a comfortable and positive interview experience.” — Fraction mentioning comfortable and positive experience
- p. 36 ✓ “In total, 10% (13% ) of responses in AI Interviewer (Human Interviewer) mention problems with the audio, questions in general, or the AI voice agent specifically.” — Fraction mentioning audio and question problems
- p. 36 ✓ “In the Walk-in mode, out of the 3,469 applicants that were randomized into the Choice of Interviewer treatment, 3,420 (98.59%) made a choice between the human recruiter and the AI voice agent.” — Choice response rate in Walk-in
- p. 36 ✓ “Of those, 2,370 (69.30%) chose the AI voice agent as interviewer.” — Choice for AI in Walk-in
- p. 36 ✓ “In the Remote mode, out of the 9,927 applicants that were randomized into the Choice of Interviewer treatment, 9,659 (97.30%) made a choice between the human interviewer and the AI voice agent.” — Choice response rate in Remote mode
- p. 36 ✓ “Of those making a choice, 7,885 (81.63%) chose the AI voice agent as the interviewer.” — Choice for AI in Remote
- p. 36 ✓ “Aggregating across modes, we have that 78.41% of applicants choose the AI voice agent.” — Aggregate choice rate for AI
- p. 37 ✓ “Among all survey respondents, 48% believe that AI will have a major impact on themselves personally, 34% believe that the impact is minor, and 18% believe that AI will have no impact.” — Applicant perceived personal impact of AI
- p. 37 ✓ “A total of 47% of the survey respondents think that the impact of AI on them in the workplace will be positive, 34% think that the positive and negative impact will be roughly balanced, and only 19% think AI will have a negative impact on them.” — Applicant perceived direction of AI impact
- p. 37 ✓ “We asked the same questions in the recruiter survey and found that 68% of recruiters believe AI will have a significant personal impact, whereas only 12% believe the impact will be generally positive.” — Recruiters' perceived impact of AI
- p. 37 ✓ “Importantly, for those survey takers in the Choice of Interviewer condition, among those believing in a positive impact, 77% choose the AI voice agent, among those believing in a balanced impact, 72% choose the AI voice agent, and among those believing in a negative impact, 65% choose the AI voice agent.” — AI choice fractions broken down by perceived impact
- p. 37 ✓ “Applicants who selected the AI voice agent scored an average of 3.14 (out of 6) on the language test and 47.54 (out of 100) on the analytical test.” — Average test scores for applicants choosing AI
- p. 37 ✓ “In contrast, applicants who chose the human interviewer obtained higher test scores of 3.37 and 49.77 on the language and analytical tests, respectively.” — Average test scores for applicants choosing humans
- p. 83 ✓ “In total, 42% of interviews conducted by the AI voice agent and 39% of interviews conducted by a human recruiter are classified in this way.” — Fraction of comprehensive interviews
- p. 83 ✓ “In total, 7% of AI and 25% of human interviews are Screen-outs, in which the interview is ended by the recruiter because the applicant does not meet certain requirements.” — Fraction of Screen-out interviews
- p. 83 ✓ “Instances of Disengaged interactions, where applicants are unresponsive, distracted, or disinterested, account for 12% and 9% of interviews, respectively, whereas instances of applicants being unavailable account for 14% and 9% of interviews.” — Fraction of disengaged or unavailable interactions
- p. 83 ✓ “In 7% of AI-led interviews, the interview is aborted due to a technical failure of the AI voice agent, and in 5% of interviews, the applicant explicitly expresses the unwillingness to continue speaking with the AI voice agent.” — Fractions of AI technical failure and aversion cases
- p. 88 ✓ “We find a significant association: regressing offer rates on the total number reveals that, on average, reviewing 10 additional interviews is associated with a -0.06 percentage point lower offer rate.” — Association between interviews reviewed and offer rate

## c. The estimates mapped to the estimands

### est_job_offer_all — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Received job offer, for all applicants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_offer_all_1 | main | text | Unconditional proportion test | 13557 | 8.7 |  | 40103 | 9.73 |  |  | 1.03 percentage point | 1.03 | mean_difference | percentage points |  |  |  | < 0.001 |  |  | p. 16 ✓ “The likelihood of receiving a job offer is 8.70% in the Human Interviewer condition (1,179 out of 13,557 applicants) and 9.73% in the AI Interviewer condition (3,904 out of 40,103 applicants). Thus, applicants interviewed by the AI voice agent have a 1.03 percentage point, or 12%, higher likelihood of receiving a job offer ( p < 0.001, two-sample proportion test).” |  |
| est_job_offer_all_2 | robustness | Table B.5, panel Panel A:, col (2), row AI Interviewer | OLS with controls and applicant-level clustering |  | 0.087 |  |  |  |  | 52367 | 0.0101*** | 0.0101 | regression_coefficient | fraction | 0.0026 |  |  | *** |  | App. | p. 59 ✗ “0.0101***” |  |

*Why est_job_offer_all_1 is the main estimate:* The text leads with this unconditional difference.

### est_job_started_all — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Started job, for all applicants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_started_all_1 | main | text | Unconditional proportion test | 766 | 5.65 |  | 2691 | 6.71 |  |  |  |  | mean_difference |  |  |  |  | < 0.001 |  |  | p. 16 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job (p < 0.001, two-sample proportion test).” |  |
| est_job_started_all_2 | robustness | Table B.5, panel Panel A:, col (5), row AI Interviewer | OLS with controls and applicant-level clustering |  | 0.0571 |  |  |  |  | 52367 | 0.0102*** | 0.0102 | regression_coefficient | fraction | 0.0023 |  |  | *** |  | App. | p. 59 ✗ “0.0102***” |  |

*Why est_job_started_all_1 is the main estimate:* Authors present the unconditional difference in the text.

### est_retention_30d_all — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after one month, for all applicants, at after one month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_30d_all_1 | main | text | Unconditional proportion test | 675 | 4.98 |  | 2363 | 5.89 |  |  | 0.91 percentage points | 0.91 | mean_difference | percentage points |  |  |  | < 0.001 |  |  | p. 18 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed. Applicants interviewed by the AI voice agent therefore have an 18% higher unconditional retention rate, corresponding to 14Forecasts may be driven by genuine predictions about the” |  |

*Why est_retention_30d_all_1 is the main estimate:* The text highlights this percentage point difference directly.

### est_retention_60d_all — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after two months, for all applicants, at after two months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_60d_all_1 | main | text | Unconditional proportion test |  |  |  |  |  |  |  | 19% | 19 | percent_change | percent |  |  |  | < 0.001 |  |  | p. 17 ✓ “the likelihood that applicants are still employed is 19% higher after two months” |  |

*Why est_retention_60d_all_1 is the main estimate:* Primary estimate provided in the text.

### est_retention_90d_all — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after three months, for all applicants, at after three months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_90d_all_1 | main | text | Unconditional proportion test |  |  |  |  |  |  |  | 18% | 18 | percent_change | percent |  |  |  | < 0.001 |  |  | p. 17 ✓ “18% higher after three months” |  |

*Why est_retention_90d_all_1 is the main estimate:* Primary estimate provided in the text.

### est_retention_120d_all — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after four months, for all applicants, at after four months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_120d_all_1 | main | text | Unconditional proportion test |  |  |  |  |  |  |  | 19% | 19 | percent_change | percent |  |  |  | < 0.001 |  |  | p. 17 ✓ “and 19% higher after four months (p < 0.001, p < 0.001, and p < 0.001, respectively, two-sample proportion tests).” |  |

*Why est_retention_120d_all_1 is the main estimate:* Primary estimate provided in the text.

### est_job_started_cond — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Started job, for applicants who accepted an offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_started_cond_1 | main | text | Unconditional proportion test |  | 68.84 |  |  | 73.36 |  |  | 7% | 7 | percent_change | percent |  |  | 0.003 | = 0.003 |  |  | p. 6 ✓ “Conditional on accepting an offer, applicants in the AI Interviewer condition have a 7% higher likelihood of starting their job (p = 0.003)” |  |

*Why est_job_started_cond_1 is the main estimate:* Main conditional result stated in text.

### est_retention_30d_cond — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after one month, for applicants who accepted an offer, at after one month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_30d_cond_1 | main | text | Unconditional proportion test |  | 60.6 |  |  | 64.32 |  |  | 6% | 6 | percent_change | percent |  |  | 0.025 | = 0.025 |  |  | p. 19 ✓ “After one month, 60.60% and 64.32%, respectively, are still employed. Thus, applicants” |  |

*Why est_retention_30d_cond_1 is the main estimate:* Main conditional result stated in text.

### est_retention_60d_cond — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after two months, for applicants who accepted an offer, at after two months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_60d_cond_1 | main | text | Unconditional proportion test |  | 56.34 |  |  | 59.93 |  |  |  |  | mean_difference |  |  |  | 0.034 | = 0.034 |  |  | p. 17 ✓ “after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed (p = 0.034)” |  |

*Why est_retention_60d_cond_1 is the main estimate:* Main conditional result stated in text.

### est_retention_90d_cond — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after three months, for applicants who accepted an offer, at after three months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_90d_cond_1 | main | text | Unconditional proportion test |  | 53.71 |  |  | 56.96 |  |  |  |  | mean_difference |  |  |  | 0.057 | = 0.057 |  |  | p. 17 ✓ “after three months, these numbers are 53.71% and 56.96% ( p = 0.057)” |  |

*Why est_retention_90d_cond_1 is the main estimate:* Main conditional result stated in text.

### est_retention_120d_cond — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Employed after four months, for applicants who accepted an offer, at after four months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_120d_cond_1 | main | text | Unconditional proportion test |  | 53.26 |  |  | 56.6 |  |  |  |  | mean_difference |  |  |  | 0.05 | = 0.050 |  |  | p. 17 ✓ “and after four months, they are 53.26% and 56.60% ( p = 0.050).” |  |

*Why est_retention_120d_cond_1 is the main estimate:* Main conditional result stated in text.

### est_voluntary_sep — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Voluntary separation rate, for employees who left their jobs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_voluntary_sep_1 | main | text | Simple difference in proportions |  | 58.25 |  |  | 58.81 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” |  |

*Why est_voluntary_sep_1 is the main estimate:* Stated directly in the text.

### est_aht — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Average handle time, for applicants hired

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_aht_1 | main | Table 1, col (2), row AI Interviewer | OLS with Client, Month & tenure FE |  | 23.992 |  |  |  |  | 7560 | 1.332 | 1.332 | regression_coefficient | minutes | 1.005 |  |  |  |  | worker level | p. 22 ✗ “1.332” |  |

*Why est_aht_1 is the main estimate:* Column 2 includes the full set of controls the text mentions they apply.

### est_qa_score — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Quality assurance score, for applicants hired

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qa_score_1 | main | Table 1, col (4), row AI Interviewer | OLS with Client, Month & tenure FE |  | 86.265 |  |  |  |  | 4512 | -0.318 | -0.318 | regression_coefficient | points | 0.516 |  |  |  |  | worker level | p. 22 ✗ “-0.318” |  |

*Why est_qa_score_1 is the main estimate:* Column 4 includes the full set of controls.

### est_csat — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Customer satisfaction score, for applicants hired

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_csat_1 | main | Table 1, col (6), row AI Interviewer | OLS with Client, Month & tenure FE |  | 66.946 |  |  |  |  | 3877 | 1.444 | 1.444 | regression_coefficient | points | 0.971 |  |  |  |  | worker level | p. 22 ✗ “1.444” |  |

*Why est_csat_1 is the main estimate:* Column 6 includes the full set of controls.

### est_offer_acc — In Job application and employment outcomes, AI Interviewer condition versus Human Interviewer condition on Job offer acceptance rate, for applicants who received job offers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_offer_acc_1 | main | text | Simple difference |  | 93.64 |  |  | 92.14 |  |  |  |  | mean_difference |  |  |  | 0.086 | = 0.086 |  |  | p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%. However, we cannot reject the equality of acceptance rates between the two treatments at the 5% level (p = 0.086, two-sample proportion test).” |  |

*Why est_offer_acc_1 is the main estimate:* Rates presented in text directly.

### est_offer_acc_choice — In Job application and employment outcomes, Chose AI Interviewer versus Chose Human Interviewer on Job offer acceptance rate, for applicants who received job offers in the Choice condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_offer_acc_choice_1 | main | text | Simple difference |  | 92.73 |  |  | 92.57 |  |  |  |  | mean_difference |  |  |  | 0.92 | = 0.92 |  |  | p. 34 ✓ “In the Choice of interviewer condition, 92.73% of applicants who chose the human interviewer accepted an offer, compared to 92.57% of those who chose the AI interviewer.” |  |

*Why est_offer_acc_choice_1 is the main estimate:* Rates presented in text directly.

### est_offer_acc_human_choice_vs_assigned — In Job application and employment outcomes, Chose Human Interviewer versus Human Interviewer condition on Job offer acceptance rate, for applicants who received job offers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_offer_acc_human_choice_vs_assigned_1 | main | text | Two-sample test of proportions |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.55 | = 0.55 |  |  | p. 34 ✓ “We find no significant differences in acceptance rates when comparing theHuman Interviewer condition with applicants who selected the human interviewer, or the AI Interviewer condition with those who selected the AI voice agent (Human: p = 0.55; AI: p = 0.67; two-sample test of proportions).” |  |

*Why est_offer_acc_human_choice_vs_assigned_1 is the main estimate:* Stated directly in the text.

### est_offer_acc_ai_choice_vs_assigned — In Job application and employment outcomes, Chose AI Interviewer versus AI Interviewer condition on Job offer acceptance rate, for applicants who received job offers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_offer_acc_ai_choice_vs_assigned_1 | main | text | Two-sample test of proportions |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.67 | = 0.67 |  |  | p. 34 ✓ “We find no significant differences in acceptance rates when comparing theHuman Interviewer condition with applicants who selected the human interviewer, or the AI Interviewer condition with those who selected the AI voice agent (Human: p = 0.55; AI: p = 0.67; two-sample test of proportions).” |  |

*Why est_offer_acc_ai_choice_vs_assigned_1 is the main estimate:* Stated directly in the text.

### est_lang_score_choice — In Job application and employment outcomes, Chose AI Interviewer versus Chose Human Interviewer on Language test score, for Choice of Interviewer condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_score_choice_1 | main | Table B.15, col (2), row Has chosen AI | OLS with controls and fixed effects |  | 3.37 |  |  |  |  | 3318 | -0.170*** | -0.17 | regression_coefficient | points | 0.044 |  |  | *** |  | applicant level | p. 67 ✗ “-0.170***” |  |

*Why est_lang_score_choice_1 is the main estimate:* Regression with controls is the preferred specification in the text for detailed estimates.

### est_analytical_score_choice — In Job application and employment outcomes, Chose AI Interviewer versus Chose Human Interviewer on Analytical test score, for Choice of Interviewer condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_analytical_score_choice_1 | main | Table B.15, col (4), row Has chosen AI | OLS with controls and fixed effects |  | 49.82 |  |  |  |  | 3374 | -1.665** | -1.665 | regression_coefficient | points | 0.775 |  |  | ** |  | applicant level | p. 67 ✗ “-1.665**” |  |

*Why est_analytical_score_choice_1 is the main estimate:* Regression with controls is the preferred specification.

### est_lang_score_ai_choice_vs_assigned — In Job application and employment outcomes, Chose AI Interviewer versus AI Interviewer condition on Language test score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_score_ai_choice_vs_assigned_1 | main | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (2), row Has chosen AI | OLS with controls and fixed effects |  | 3.18 |  |  |  |  | 13601 | -0.005 | -0.005 | regression_coefficient | points | 0.022 |  |  |  |  | applicant level | p. 68 ✗ “-0.005” |  |

*Why est_lang_score_ai_choice_vs_assigned_1 is the main estimate:* Regression with controls is preferred.

### est_analytical_score_ai_choice_vs_assigned — In Job application and employment outcomes, Chose AI Interviewer versus AI Interviewer condition on Analytical test score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_analytical_score_ai_choice_vs_assigned_1 | main | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (4), row Has chosen AI | OLS with controls and fixed effects |  | 48.62 |  |  |  |  | 13861 | -0.686* | -0.686 | regression_coefficient | points | 0.376 |  |  | * |  | applicant level | p. 68 ✗ “-0.686*” |  |

*Why est_analytical_score_ai_choice_vs_assigned_1 is the main estimate:* Regression with controls is preferred.

### est_lang_score_human_choice_vs_assigned — In Job application and employment outcomes, Chose Human Interviewer versus Human Interviewer condition on Language test score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_score_human_choice_vs_assigned_1 | main | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (2), row Has chosen human | OLS with controls and fixed effects |  | 3.26 |  |  |  |  | 3583 | 0.036 | 0.036 | regression_coefficient | points | 0.04 |  |  |  |  | applicant level | p. 68 ✗ “0.036” |  |

*Why est_lang_score_human_choice_vs_assigned_1 is the main estimate:* Regression with controls is preferred.

### est_analytical_score_human_choice_vs_assigned — In Job application and employment outcomes, Chose Human Interviewer versus Human Interviewer condition on Analytical test score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_analytical_score_human_choice_vs_assigned_1 | main | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (4), row Has chosen human | OLS with controls and fixed effects |  | 49.11 |  |  |  |  | 3649 | -0.091 | -0.091 | regression_coefficient | points | 0.713 |  |  |  |  | applicant level | p. 68 ✗ “-0.091” |  |

*Why est_analytical_score_human_choice_vs_assigned_1 is the main estimate:* Regression with controls is preferred.

### est_topics_covered — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Percentage of topics covered, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_topics_covered_1 | main | text | Simple comparison of means |  | 38 |  |  | 45 |  |  |  |  | mean_difference |  |  |  |  | < 0.001 |  |  | p. 23 ✓ “we find that an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference ( p < 0.001, two-sample t-test).” |  |

*Why est_topics_covered_1 is the main estimate:* Percentages reported directly in the text.

### est_var_topics_covered — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Variance of topics covered, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_var_topics_covered_1 | main | text | Levene test for equality of variances |  |  |  |  |  |  |  |  |  | other |  |  |  |  | < 0.001 |  |  | p. 23 ✓ “Moreover, the variance of topics covered is significantly lower relative to theHuman Interviewer condition (p < 0.001, Levene test).” |  |

*Why est_var_topics_covered_1 is the main estimate:* Reported directly in the text as a p-value.

### est_topic_order_corr — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Correlation actual with guideline topic order, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_topic_order_corr_1 | main | text | Simple comparison of means |  | 0.33 |  |  | 0.53 |  |  |  |  | mean_difference |  |  |  |  | < 0.001 |  |  | p. 23 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer (p < 0.001, two-sample t-test).” |  |

*Why est_topic_order_corr_1 is the main estimate:* Reported directly in the text.

### est_var_topic_order_corr — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Variance of correlation actual with guideline topic order, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_var_topic_order_corr_1 | main | text | Levene test for equality of variances |  |  |  |  |  |  |  |  |  | other |  |  |  |  | < 0.001 |  |  | p. 23 ✓ “leading to significantly lower variance in the correlation between the actual and guideline order of topics (p < 0.001, Levene test).” |  |

*Why est_var_topic_order_corr_1 is the main estimate:* Reported directly in the text as a p-value.

### est_guideline_similarity — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Similarity actual with guideline questions, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_guideline_similarity_1 | main | text | Simple comparison of means |  | 0.43 |  |  | 0.59 |  |  |  |  | mean_difference |  |  |  |  | < 0.001 |  |  | p. 23 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer, again a significant difference (p < 0.001, two-sample t-test).” |  |

*Why est_guideline_similarity_1 is the main estimate:* Reported directly in the text.

### est_question_distance — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Question distance score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_question_distance_1 | main | Table B.8, col H0: (2) = (3) p-value, row Introduction | Topic: Introduction |  | 0.217 |  |  | 0.103 |  |  |  |  | mean_difference |  |  |  |  | p <0.001 |  |  | p. 61 ✗ “p <0.001” |  |

*Why est_question_distance_1 is the main estimate:* Using the first row in Table B.8 as a representative estimate.

### est_followup_spec_def — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Likelihood that interviewer next move is follow-up question, for responses with specificity deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_followup_spec_def_1 | main | text | Two-sample comparison |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  |  | < 0.001 |  |  | p. 27 ✓ “and only a small, albeit statistically significant, difference for specificity deficit (p < 0.001).” |  |

*Why est_followup_spec_def_1 is the main estimate:* Significance reported in text.

### est_followup_no_spec_def — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Likelihood that interviewer next move is follow-up question, for responses with no specificity deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_followup_no_spec_def_1 | main | text | Two-sample comparison |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  |  | < 0.001 |  |  | p. 27 ✓ “human interviewers have a significantly higher Adaptive follow-up rate for answers classified as sufficient, i.e., without either a specificity deficit or a substantive deficit (p < 0.001).” |  |

*Why est_followup_no_spec_def_1 is the main estimate:* Significance reported in text.

### est_followup_sub_def — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Likelihood that interviewer next move is follow-up question, for responses with substantive deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_followup_sub_def_1 | main | text | Two-sample comparison |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.69 | = 0.69 |  |  | p. 27 ✓ “For insufficient answers, we find no difference between AI and human interviewers for substantive deficit (p = 0.69)” |  |

*Why est_followup_sub_def_1 is the main estimate:* Significance reported in text.

### est_followup_no_sub_def — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Likelihood that interviewer next move is follow-up question, for responses with no substantive deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_followup_no_sub_def_1 | main | text | Two-sample comparison |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  |  | < 0.001 |  |  | p. 27 ✓ “human interviewers have a significantly higher Adaptive follow-up rate for answers classified as sufficient, i.e., without either a specificity deficit or a substantive deficit (p < 0.001).” |  |

*Why est_followup_no_sub_def_1 is the main estimate:* Significance reported in text.

### est_info_elements — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Number of unique information elements elicited per interview, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_info_elements_1 | main | text | Simple difference in means including adaptive follow-up questions |  | 10.06 |  |  | 14.67 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview; including Adaptive follow-up questions increases this number to 10.06. In AI Interviewer, the corresponding numbers are 13.02 and 14.67.” |  |

*Why est_info_elements_1 is the main estimate:* Means stated directly in text for the total (with follow-ups) setup.

### est_comm_signals — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Applicant communication signals, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_comm_signals_1 | main | text | Kolmogorov–Smirnov tests |  |  |  |  |  |  |  |  |  | other |  |  |  |  | < 0.01 |  |  | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance ( p < 0.01, Kolmogorov–Smirnov test, Bonferroni corrected).” |  |

*Why est_comm_signals_1 is the main estimate:* Significance of multiple tests stated compactly in text.

### est_interview_comprehensive — In Interview transcript analysis, AI Interviewer condition versus Human Interviewer condition on Interview is comprehensive, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interview_comprehensive_1 | main | Table B.17, col (2), row Direct AI Interview | OLS with controls and fixed effects |  | 0.388 |  |  |  |  | 28785 | 0.0482*** | 0.0482 | regression_coefficient | fraction | 0.0099 |  |  | *** |  | applicant level | p. 69 ✗ “0.0482***” |  |

*Why est_interview_comprehensive_1 is the main estimate:* Regression with controls presented in appendix.

### est_interview_score_walkin — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Interview score, for Walk-in mode

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interview_score_walkin_1 | main | text | Simple difference in means |  | 1.9 |  |  | 2.01 |  | 15303 |  |  | mean_difference |  |  |  |  | < 0.001 |  |  | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference ( p < 0.001, two-sample t-test).” |  |

*Why est_interview_score_walkin_1 is the main estimate:* Mean scores stated directly in text.

### est_interview_score_full — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Interview score, for full sample

*No estimate mapped.*

### est_positive_sentiment — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Positive sentiment of interview justification, for Walk-in mode

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_positive_sentiment_1 | main | text | Test of proportions |  | 24 |  |  | 31 |  |  |  |  | mean_difference |  |  |  |  | < 0.001 |  |  | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition. This difference is statistically significant ( p < 0.001, two-sample test of proportions).” |  |

*Why est_positive_sentiment_1 is the main estimate:* Fractions reported directly in the text.

### est_negative_sentiment — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Negative sentiment of interview justification, for Walk-in mode

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_negative_sentiment_1 | main | text | Test of proportions |  | 38 |  |  | 28 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 31 ✓ “In contrast, the fraction of justifications that have negative sentiment is 28% in the former and 38% in the latter.” |  |

*Why est_negative_sentiment_1 is the main estimate:* Fractions reported directly in the text.

### est_interaction_interview_score — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Walk-in mode

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_interview_score_1 | main | Table 2, col (2), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 9864 | -0.029** | -0.029 | interaction | fraction | 0.012 |  |  | ** |  | applicant level | p. 34 ✗ “-0.029**” |  |

*Why est_interaction_interview_score_1 is the main estimate:* Regression with controls included.

### est_interaction_lang_score — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Walk-in mode

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_lang_score_1 | main | Table 2, col (2), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 9864 | 0.022* | 0.022 | interaction | fraction | 0.011 |  |  | * |  | applicant level | p. 34 ✗ “0.022*” |  |

*Why est_interaction_lang_score_1 is the main estimate:* Regression with controls included.

### est_interaction_analytical_score — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Walk-in mode

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_analytical_score_1 | main | Table 2, col (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 9864 | 0.001 | 0.001 | interaction | fraction | 0.012 |  |  |  |  | applicant level | p. 34 ✗ “0.001” |  |

*Why est_interaction_analytical_score_1 is the main estimate:* Regression with controls included.

### est_interaction_interview_score_full — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_interview_score_full_1 | main | Table B.10, col (2), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 12732 | -0.026** | -0.026 | interaction | fraction | 0.011 |  |  | ** |  | applicant level | p. 63 ✗ “-0.026**” |  |

*Why est_interaction_interview_score_full_1 is the main estimate:* Regression with controls included.

### est_interaction_lang_score_full — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_lang_score_full_1 | main | Table B.10, col (2), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 12732 | 0.015 | 0.015 | interaction | fraction | 0.01 |  |  |  |  | applicant level | p. 63 ✗ “0.015” |  |

*Why est_interaction_lang_score_full_1 is the main estimate:* Regression with controls included.

### est_interaction_analytical_score_full — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_analytical_score_full_1 | main | Table B.10, col (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 12732 | 0.001 | 0.001 | interaction | fraction | 0.011 |  |  |  |  | applicant level | p. 63 ✗ “0.001” |  |

*Why est_interaction_analytical_score_full_1 is the main estimate:* Regression with controls included.

### est_interaction_interview_score_sub1 — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview <= test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_interview_score_sub1_1 | main | Table B.11, col (2), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 4538 | -0.024 | -0.024 | interaction | fraction | 0.017 |  |  |  |  | applicant level | p. 64 ✗ “-0.024” |  |

*Why est_interaction_interview_score_sub1_1 is the main estimate:* Regression with controls included.

### est_interaction_lang_score_sub1 — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview <= test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_lang_score_sub1_1 | main | Table B.11, col (2), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 4538 | 0.036** | 0.036 | interaction | fraction | 0.016 |  |  | ** |  | applicant level | p. 64 ✗ “0.036**” |  |

*Why est_interaction_lang_score_sub1_1 is the main estimate:* Regression with controls included.

### est_interaction_analytical_score_sub1 — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview <= test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_analytical_score_sub1_1 | main | Table B.11, col (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 4538 | 0.006 | 0.006 | interaction | fraction | 0.017 |  |  |  |  | applicant level | p. 64 ✗ “0.006” |  |

*Why est_interaction_analytical_score_sub1_1 is the main estimate:* Regression with controls included.

### est_interaction_interview_score_sub2 — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview > test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_interview_score_sub2_1 | main | Table B.11, col (4), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 2091 | -0.059* | -0.059 | interaction | fraction | 0.031 |  |  | * |  | applicant level | p. 64 ✗ “-0.059*” |  |

*Why est_interaction_interview_score_sub2_1 is the main estimate:* Regression with controls included.

### est_interaction_lang_score_sub2 — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview > test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_lang_score_sub2_1 | main | Table B.11, col (4), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 2091 | 0.038 | 0.038 | interaction | fraction | 0.032 |  |  |  |  | applicant level | p. 64 ✗ “0.038” |  |

*Why est_interaction_lang_score_sub2_1 is the main estimate:* Regression with controls included.

### est_interaction_analytical_score_sub2 — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Received job offer, for Recruiters who consider interview > test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interaction_analytical_score_sub2_1 | main | Table B.11, col (4), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 2091 | 0.031 | 0.031 | interaction | fraction | 0.031 |  |  |  |  | applicant level | p. 64 ✗ “0.031” |  |

*Why est_interaction_analytical_score_sub2_1 is the main estimate:* Regression with controls included.

### est_nps — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Net promoter score, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nps_1 | main | text | Simple difference in means |  | 8.84 |  |  | 8.97 |  |  |  |  | mean_difference |  |  |  | 0.25 | = 0.25 |  |  | p. 36 ✗ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the Human Interviewer condition. Accordingly, AI voice agents yield a small and insignificant increase in the NPS score (p = 0.25, t-test).” |  |

*Why est_nps_1 is the main estimate:* Mean scores stated directly in text.

### est_recruiter_knowledge_company — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived recruiter knowledge about company, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_recruiter_knowledge_company_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.58 | = 0.58 |  |  | p. 35 ✓ “how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm (p = 0.58, t-test)” |  |

*Why est_recruiter_knowledge_company_1 is the main estimate:* Reported as p-value directly in the text.

### est_recruiter_knowledge_role — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived recruiter knowledge about role, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_recruiter_knowledge_role_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.11 | = 0.11 |  |  | p. 35 ✓ “or the role (p = 0.11, t-test)” |  |

*Why est_recruiter_knowledge_role_1 is the main estimate:* Reported as p-value directly in the text.

### est_time_valued — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived time valued by recruiter, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_valued_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.24 | = 0.24 |  |  | p. 35 ✓ “extent to which applicants felt their time was valued by the recruiter (p = 0.24, t-test)” |  |

*Why est_time_valued_1 is the main estimate:* Reported as p-value directly in the text.

### est_relevance_questions — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived relevance of questions, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_relevance_questions_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.044 | = 0.044 |  |  | p. 35 ✓ “with applicants rating the AI voice agent as asking slightly more relevant questions (p = 0.044, t-test)” |  |

*Why est_relevance_questions_1 is the main estimate:* Reported as p-value directly in the text.

### est_recruiter_quality_index — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived recruiter quality index, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_recruiter_quality_index_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.92 | = 0.92 |  |  | p. 35 ✓ “The index of perceived recruiter quality, which averages the individual items, also shows no difference between treatments (p = 0.92, t-test).” |  |

*Why est_recruiter_quality_index_1 is the main estimate:* Reported as p-value directly in the text.

### est_stressful — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived interview quality - stressful, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_stressful_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.65 | = 0.65 |  |  | p. 35 ✓ “stressful: p = 0.65” |  |

*Why est_stressful_1 is the main estimate:* Reported as p-value directly in the text.

### est_comfortable — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived interview quality - comfortable, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_comfortable_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.69 | = 0.69 |  |  | p. 35 ✓ “comfortable: p = 0.69” |  |

*Why est_comfortable_1 is the main estimate:* Reported as p-value directly in the text.

### est_naturalness — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived interview quality - naturalness, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_naturalness_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.014 | = 0.014 |  |  | p. 35 ✓ “In terms of naturalness, applicants rate the interview experience with the AI voice agent as significantly less natural ( p = 0.014, t-test).” |  |

*Why est_naturalness_1 is the main estimate:* Reported as p-value directly in the text.

### est_interview_quality_index — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived interview quality index, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interview_quality_index_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.076 | = 0.076 |  |  | p. 35 ✓ “This results in a higher index of perceived interview quality for human-led interviews than for AI-led interviews ( p = 0.076, t-test).” |  |

*Why est_interview_quality_index_1 is the main estimate:* Reported as p-value directly in the text.

### est_followup_flow — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived follow-up flow, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_followup_flow_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.78 | = 0.78 |  |  | p. 35 ✓ “follow-up flow: p = 0.78” |  |

*Why est_followup_flow_1 is the main estimate:* Reported as p-value directly in the text.

### est_frequency_feedback — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived frequency of feedback, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_frequency_feedback_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.25 | = 0.25 |  |  | p. 35 ✓ “frequency of feedback: p = 0.25” |  |

*Why est_frequency_feedback_1 is the main estimate:* Reported as p-value directly in the text.

### est_fairness — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Perceived fairness, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fairness_1 | main | text | T-test |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.68 | = 0.68 |  |  | p. 35 ✓ “applicants rate it similarly across both treatments (p = 0.68, t-test).” |  |

*Why est_fairness_1 is the main estimate:* Reported as p-value directly in the text.

### est_survey_positive_sentiment — In Applicant interview experience survey, AI Interviewer condition versus Human Interviewer condition on Positive sentiment in open-ended feedback, for survey respondents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_survey_positive_sentiment_1 | main | text | Two-sample test of proportion |  | 52 |  |  | 71 |  |  |  |  | mean_difference |  |  |  | 0.005 | = 0.005 |  |  | p. 35 ✓ “We find that of those applicants who provide a response, in AI Interviewer 71% of the responses have a positive... In contrast, in the Human Interviewer condition, 52%... (p = 0.005, two-sample test of proportion).” |  |

*Why est_survey_positive_sentiment_1 is the main estimate:* Proportions stated directly in the text.

### est_average_offer_rate — In Recruiter evaluation of applicants, AI Interviewer condition versus Human Interviewer condition on Average job offer rate, for recruiters

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_average_offer_rate_1 | main | Table E.1, col (2), row AI Interviewer | OLS with interaction |  |  |  |  |  |  | 224 | 0.01862 | 0.01862 | regression_coefficient | fraction | 0.0215 |  |  |  |  | recruiter level | p. 90 ✗ “0.01862” |  |

*Why est_average_offer_rate_1 is the main estimate:* Column 2 includes the treatment indicator estimating the impact on average offer rate.

### Estimands without a number

- est_interview_score_full: The paper provides the distribution of interview scores in the full sample in Figure A.8 Panel A, but neither the figure nor the text reports the mean difference or a corresponding effect estimate or p-value.

### Effect estimates in the exhibits that belong to no estimand

- Table B.7, Rows: Interview score by recruiter, Sentiment of interview justification by recruiter: Predicting job offer decisions with interview variables within the Human Interviewer condition.
- Table B.8, Rows beyond Introduction (e.g., Source verification, Location and commute, etc.): Treatment differences in the distance between average and actual recruiter question for various specific topics.
- Table B.9, Panels A and B: Predicting applicant outcomes (Received job offer, 30-day retention) with interview-process measures (Specificity deficit, Substantive deficit, Unique information elements elicited).
- Table B.14, Row: Perceived impact of AI on applicant (direction): Predicting applicants' interviewer choices using survey responses.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 12 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 5 ✓) |
| period_start_year | 2025 (p. 14 ✓) |
| period_start_month | 3 |
| period_end_year | 2025 (p. 14 ✓) |
| period_end_month | 6 |
| sample_size | 67056 (p. 14 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "not_stated" (p. 9 ✓) |
| focus_topic | ["productivity"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 38 ✓) |
| study_notes | "The study examines how automated AI voice agents interviewing job applicants impact the applicants' likelihood to be hired and retained, as well as the hiring outcomes evaluated by human recruiters." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Job application and employment outcomes" |
| task_label | "persuasion_negotiation" (p. 10 ✗) |
| soc_major_group | "43" (p. 9 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Applicants aim to persuade recruiters to hire them based on verbal communication." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "applicants" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "intermediate" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Assigned to be interviewed by a human recruiter." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer condition" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "applicants" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "intermediate" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Assigned to be interviewed by an AI voice agent." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "other" [proposed: ai_interviewer] (p. 13 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Choice of Interviewer condition" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "applicants" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "intermediate" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13396 (p. 14 ✓) |
| arm_description | "Assigned the choice to be interviewed by a human recruiter or an AI voice agent." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "other" [proposed: ai_interviewer] (p. 13 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Chose AI Interviewer" |
| is_baseline | false |
| control_type | null (p. 36 ✓) |
| sample_population | "applicants" (p. 36 ✗) |
| sample_population_type | "general_population" (p. 36 ✗) |
| sample_expertise | "intermediate" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 36 ✗) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 10255 (p. 36 ✓) |
| arm_description | "Self-selected to be interviewed by the AI voice agent." (p. 36 ✓) |
| arm_notes | "Sum of 2370 and 7885." |
| ai_model | null (p. 36 ✗) |
| ai_role | "other" [proposed: ai_interviewer] (p. 36 ✗) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 36 ✗) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Chose Human Interviewer" |
| is_baseline | false |
| control_type | null (p. 37 ✓) |
| sample_population | "applicants" (p. 37 ✓) |
| sample_population_type | "general_population" (p. 37 ✓) |
| sample_expertise | "intermediate" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 37 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | null (p. 37 ✓) |
| arm_description | "Self-selected to be interviewed by a human recruiter." (p. 37 ✓) |
| arm_notes | null |
| ai_model | null (p. 37 ✓) |
| ai_role | "none" (p. 37 ✓) |
| is_agentic | null (p. 37 ✓) |
| ai_measure | null (p. 37 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Interview transcript analysis" |
| task_label | "persuasion_negotiation" (p. 10 ✗) |
| soc_major_group | "43" (p. 9 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Measures behaviors embedded in the job interview." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "applicants" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "intermediate" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Assigned to be interviewed by a human recruiter." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer condition" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "applicants" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "intermediate" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Assigned to be interviewed by an AI voice agent." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "other" [proposed: ai_interviewer] (p. 13 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Recruiter evaluation of applicants" |
| task_label | "evaluation_selection" (p. 11 ✓) |
| soc_major_group | "13" (p. 1 ✗) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 13 ✓) |
| task_notes | "Recruiters score and decide on employment." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "recruiters" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Assigned to be interviewed by a human recruiter." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer condition" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "recruiters" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Assigned to be interviewed by an AI voice agent." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Applicant interview experience survey" |
| task_label | "other" [proposed: survey] (p. 15 ✓) |
| soc_major_group | "not_applicable" (p. 15 ✓) |
| task_structure | "open_ended" (p. 15 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | "Survey regarding interview experience." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "applicants" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "intermediate" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Assigned to be interviewed by a human recruiter." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer condition" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "applicants" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "intermediate" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Assigned to be interviewed by an AI voice agent." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "other" [proposed: ai_interviewer] (p. 13 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

4 task(s), 11 arm(s), 129 result row(s) (59 reference-arm rows, 127 marked main). Quotes found: 364/376.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Received job offer | all applicants |  | reference | ✓ | 13557 | 8.7 |  |  |  |  | text |
| T1 | T1 | C | Received job offer | all applicants |  | main | ✓ | 40103 | 9.73 |  | 1.03 percentage point |  | < 0.001 | text |
| T1 | T1 | C | Received job offer | all applicants |  | robustness |  |  |  |  | 0.0101*** | 0.0026 | *** | Table B.5, panel Panel A:, col (2), row AI Interviewer |
| T1 | C |  | Started job | all applicants |  | reference | ✓ | 766 | 5.65 |  |  |  |  | text |
| T1 | T1 | C | Started job | all applicants |  | main | ✓ | 2691 | 6.71 |  |  |  | < 0.001 | text |
| T1 | T1 | C | Started job | all applicants |  | robustness |  |  |  |  | 0.0102*** | 0.0023 | *** | Table B.5, panel Panel A:, col (5), row AI Interviewer |
| T1 | C |  | Employed after one month | all applicants | after one month | reference | ✓ | 675 | 4.98 |  |  |  |  | text |
| T1 | T1 | C | Employed after one month | all applicants | after one month | main | ✓ | 2363 | 5.89 |  | 0.91 percentage points |  | < 0.001 | text |
| T1 | C |  | Employed after two months | all applicants | after two months | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Employed after two months | all applicants | after two months | main | ✓ |  |  |  | 19% |  | < 0.001 | text |
| T1 | C |  | Employed after three months | all applicants | after three months | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Employed after three months | all applicants | after three months | main | ✓ |  |  |  | 18% |  | < 0.001 | text |
| T1 | C |  | Employed after four months | all applicants | after four months | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Employed after four months | all applicants | after four months | main | ✓ |  |  |  | 19% |  | < 0.001 | text |
| T1 | C |  | Started job | applicants who accepted an offer |  | reference | ✓ |  | 68.84 |  |  |  |  | text |
| T1 | T1 | C | Started job | applicants who accepted an offer |  | main | ✓ |  | 73.36 |  | 7% |  | 0.003 | text |
| T1 | C |  | Employed after one month | applicants who accepted an offer | after one month | reference | ✓ |  | 60.6 |  |  |  |  | text |
| T1 | T1 | C | Employed after one month | applicants who accepted an offer | after one month | main | ✓ |  | 64.32 |  | 6% |  | 0.025 | text |
| T1 | C |  | Employed after two months | applicants who accepted an offer | after two months | reference | ✓ |  | 56.34 |  |  |  |  | text |
| T1 | T1 | C | Employed after two months | applicants who accepted an offer | after two months | main | ✓ |  | 59.93 |  |  |  | 0.034 | text |
| T1 | C |  | Employed after three months | applicants who accepted an offer | after three months | reference | ✓ |  | 53.71 |  |  |  |  | text |
| T1 | T1 | C | Employed after three months | applicants who accepted an offer | after three months | main | ✓ |  | 56.96 |  |  |  | 0.057 | text |
| T1 | C |  | Employed after four months | applicants who accepted an offer | after four months | reference | ✓ |  | 53.26 |  |  |  |  | text |
| T1 | T1 | C | Employed after four months | applicants who accepted an offer | after four months | main | ✓ |  | 56.6 |  |  |  | 0.05 | text |
| T1 | C |  | Voluntary separation rate | employees who left their jobs |  | reference | ✓ |  | 58.25 |  |  |  |  | text |
| T1 | T1 | C | Voluntary separation rate | employees who left their jobs |  | main | ✓ |  | 58.81 |  |  |  |  | text |
| T1 | C |  | Average handle time | applicants hired |  | reference | ✓ |  | 23.992 |  |  |  |  | Table 1, col (2), row AI Interviewer |
| T1 | T1 | C | Average handle time | applicants hired |  | main | ✓ |  |  |  | 1.332 | 1.005 |  | Table 1, col (2), row AI Interviewer |
| T1 | C |  | Quality assurance score | applicants hired |  | reference | ✓ |  | 86.265 |  |  |  |  | Table 1, col (4), row AI Interviewer |
| T1 | T1 | C | Quality assurance score | applicants hired |  | main | ✓ |  |  |  | -0.318 | 0.516 |  | Table 1, col (4), row AI Interviewer |
| T1 | C |  | Customer satisfaction score | applicants hired |  | reference | ✓ |  | 66.946 |  |  |  |  | Table 1, col (6), row AI Interviewer |
| T1 | T1 | C | Customer satisfaction score | applicants hired |  | main | ✓ |  |  |  | 1.444 | 0.971 |  | Table 1, col (6), row AI Interviewer |
| T1 | C |  | Job offer acceptance rate | applicants who received job offers |  | reference | ✓ |  | 93.64 |  |  |  |  | text |
| T1 | T1 | C | Job offer acceptance rate | applicants who received job offers |  | main | ✓ |  | 92.14 |  |  |  | 0.086 | text |
| T1 | T4 |  | Job offer acceptance rate | applicants who received job offers in the Choice condition |  | reference | ✓ |  | 92.73 |  |  |  |  | text |
| T1 | T3 | T4 | Job offer acceptance rate | applicants who received job offers in the Choice condition |  | main | ✓ |  | 92.57 |  |  |  | 0.92 | text |
| T1 | T4 | C | Job offer acceptance rate | applicants who received job offers |  | main | ✓ |  |  |  |  |  | 0.55 | text |
| T1 | T1 |  | Job offer acceptance rate | applicants who received job offers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | T1 | Job offer acceptance rate | applicants who received job offers |  | main | ✓ |  |  |  |  |  | 0.67 | text |
| T1 | T4 |  | Language test score | Choice of Interviewer condition |  | reference | ✓ |  | 3.37 |  |  |  |  | Table B.15, col (2), row Has chosen AI |
| T1 | T3 | T4 | Language test score | Choice of Interviewer condition |  | main | ✓ |  |  |  | -0.170*** | 0.044 | *** | Table B.15, col (2), row Has chosen AI |
| T1 | T4 |  | Analytical test score | Choice of Interviewer condition |  | reference | ✓ |  | 49.82 |  |  |  |  | Table B.15, col (4), row Has chosen AI |
| T1 | T3 | T4 | Analytical test score | Choice of Interviewer condition |  | main | ✓ |  |  |  | -1.665** | 0.775 | ** | Table B.15, col (4), row Has chosen AI |
| T1 | T1 |  | Language test score | full sample |  | reference | ✓ |  | 3.18 |  |  |  |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (2), row Has chosen AI |
| T1 | T3 | T1 | Language test score | full sample |  | main | ✓ |  |  |  | -0.005 | 0.022 |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (2), row Has chosen AI |
| T1 | T1 |  | Analytical test score | full sample |  | reference | ✓ |  | 48.62 |  |  |  |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (4), row Has chosen AI |
| T1 | T3 | T1 | Analytical test score | full sample |  | main | ✓ |  |  |  | -0.686* | 0.376 | * | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (4), row Has chosen AI |
| T1 | C |  | Language test score | full sample |  | reference | ✓ |  | 3.26 |  |  |  |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (2), row Has chosen human |
| T1 | T4 | C | Language test score | full sample |  | main | ✓ |  |  |  | 0.036 | 0.04 |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (2), row Has chosen human |
| T1 | C |  | Analytical test score | full sample |  | reference | ✓ |  | 49.11 |  |  |  |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (4), row Has chosen human |
| T1 | T4 | C | Analytical test score | full sample |  | main | ✓ |  |  |  | -0.091 | 0.713 |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (4), row Has chosen human |
| T2 | C |  | Percentage of topics covered | full sample |  | reference | ✓ |  | 38 |  |  |  |  | text |
| T2 | T1 | C | Percentage of topics covered | full sample |  | main | ✓ |  | 45 |  |  |  | < 0.001 | text |
| T2 | C |  | Variance of topics covered | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Variance of topics covered | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T2 | C |  | Correlation actual with guideline topic order | full sample |  | reference | ✓ |  | 0.33 |  |  |  |  | text |
| T2 | T1 | C | Correlation actual with guideline topic order | full sample |  | main | ✓ |  | 0.53 |  |  |  | < 0.001 | text |
| T2 | C |  | Variance of correlation actual with guideline topic order | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Variance of correlation actual with guideline topic order | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T2 | C |  | Similarity actual with guideline questions | full sample |  | reference | ✓ |  | 0.43 |  |  |  |  | text |
| T2 | T1 | C | Similarity actual with guideline questions | full sample |  | main | ✓ |  | 0.59 |  |  |  | < 0.001 | text |
| T2 | C |  | Question distance score | full sample |  | reference | ✓ |  | 0.217 |  |  |  |  | Table B.8, col H0: (2) = (3) p-value, row Introduction |
| T2 | T1 | C | Question distance score | full sample |  | main | ✓ |  | 0.103 |  |  |  | p <0.001 | Table B.8, col H0: (2) = (3) p-value, row Introduction |
| T2 | C |  | Likelihood that interviewer next move is follow-up question | responses with specificity deficit |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Likelihood that interviewer next move is follow-up question | responses with specificity deficit |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T2 | C |  | Likelihood that interviewer next move is follow-up question | responses with no specificity deficit |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Likelihood that interviewer next move is follow-up question | responses with no specificity deficit |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T2 | C |  | Likelihood that interviewer next move is follow-up question | responses with substantive deficit |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Likelihood that interviewer next move is follow-up question | responses with substantive deficit |  | main | ✓ |  |  |  |  |  | 0.69 | text |
| T2 | C |  | Likelihood that interviewer next move is follow-up question | responses with no substantive deficit |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Likelihood that interviewer next move is follow-up question | responses with no substantive deficit |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T2 | C |  | Number of unique information elements elicited per interview | full sample |  | reference | ✓ |  | 10.06 |  |  |  |  | text |
| T2 | T1 | C | Number of unique information elements elicited per interview | full sample |  | main | ✓ |  | 14.67 |  |  |  |  | text |
| T2 | C |  | Applicant communication signals | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Applicant communication signals | full sample |  | main | ✓ |  |  |  |  |  | < 0.01 | text |
| T2 | C |  | Interview is comprehensive | full sample |  | reference | ✓ |  | 0.388 |  |  |  |  | Table B.17, col (2), row Direct AI Interview |
| T2 | T1 | C | Interview is comprehensive | full sample |  | main | ✓ |  |  |  | 0.0482*** | 0.0099 | *** | Table B.17, col (2), row Direct AI Interview |
| T3 | C |  | Interview score | Walk-in mode |  | reference | ✓ |  | 1.9 |  |  |  |  | text |
| T3 | T1 | C | Interview score | Walk-in mode |  | main | ✓ |  | 2.01 |  |  |  | < 0.001 | text |
| T3 | C |  | Positive sentiment of interview justification | Walk-in mode |  | reference | ✓ |  | 24 |  |  |  |  | text |
| T3 | T1 | C | Positive sentiment of interview justification | Walk-in mode |  | main | ✓ |  | 31 |  |  |  | < 0.001 | text |
| T3 | C |  | Negative sentiment of interview justification | Walk-in mode |  | reference | ✓ |  | 38 |  |  |  |  | text |
| T3 | T1 | C | Negative sentiment of interview justification | Walk-in mode |  | main | ✓ |  | 28 |  |  |  |  | text |
| T3 | C |  | Received job offer | Walk-in mode |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | Walk-in mode |  | main | ✓ |  |  |  | -0.029** | 0.012 | ** | Table 2, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | Walk-in mode |  | main | ✓ |  |  |  | 0.022* | 0.011 | * | Table 2, col (2), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | Walk-in mode |  | main | ✓ |  |  |  | 0.001 | 0.012 |  | Table 2, col (2), row Analytical test score (std.) × AI Interviewer |
| T3 | C |  | Received job offer | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.10, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | full sample |  | main | ✓ |  |  |  | -0.026** | 0.011 | ** | Table B.10, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | full sample |  | main | ✓ |  |  |  | 0.015 | 0.01 |  | Table B.10, col (2), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | full sample |  | main | ✓ |  |  |  | 0.001 | 0.011 |  | Table B.10, col (2), row Analytical test score (std.) × AI Interviewer |
| T3 | C |  | Received job offer | Recruiters who consider interview <= test |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | Recruiters who consider interview <= test |  | main | ✓ |  |  |  | -0.024 | 0.017 |  | Table B.11, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | Recruiters who consider interview <= test |  | main | ✓ |  |  |  | 0.036** | 0.016 | ** | Table B.11, col (2), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | Recruiters who consider interview <= test |  | main | ✓ |  |  |  | 0.006 | 0.017 |  | Table B.11, col (2), row Analytical test score (std.) × AI Interviewer |
| T3 | C |  | Received job offer | Recruiters who consider interview > test |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (4), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | Recruiters who consider interview > test |  | main | ✓ |  |  |  | -0.059* | 0.031 | * | Table B.11, col (4), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | Recruiters who consider interview > test |  | main | ✓ |  |  |  | 0.038 | 0.032 |  | Table B.11, col (4), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Received job offer | Recruiters who consider interview > test |  | main | ✓ |  |  |  | 0.031 | 0.031 |  | Table B.11, col (4), row Analytical test score (std.) × AI Interviewer |
| T3 | C |  | Average job offer rate | recruiters |  | reference | ✓ |  |  |  |  |  |  | Table E.1, col (2), row AI Interviewer |
| T3 | T1 | C | Average job offer rate | recruiters |  | main | ✓ |  |  |  | 0.01862 | 0.0215 |  | Table E.1, col (2), row AI Interviewer |
| T4 | C |  | Net promoter score | survey respondents |  | reference | ✓ |  | 8.84 |  |  |  |  | text |
| T4 | T1 | C | Net promoter score | survey respondents |  | main | ✓ |  | 8.97 |  |  |  | 0.25 | text |
| T4 | C |  | Perceived recruiter knowledge about company | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived recruiter knowledge about company | survey respondents |  | main | ✓ |  |  |  |  |  | 0.58 | text |
| T4 | C |  | Perceived recruiter knowledge about role | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived recruiter knowledge about role | survey respondents |  | main | ✓ |  |  |  |  |  | 0.11 | text |
| T4 | C |  | Perceived time valued by recruiter | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived time valued by recruiter | survey respondents |  | main | ✓ |  |  |  |  |  | 0.24 | text |
| T4 | C |  | Perceived relevance of questions | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived relevance of questions | survey respondents |  | main | ✓ |  |  |  |  |  | 0.044 | text |
| T4 | C |  | Perceived recruiter quality index | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived recruiter quality index | survey respondents |  | main | ✓ |  |  |  |  |  | 0.92 | text |
| T4 | C |  | Perceived interview quality - stressful | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived interview quality - stressful | survey respondents |  | main | ✓ |  |  |  |  |  | 0.65 | text |
| T4 | C |  | Perceived interview quality - comfortable | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived interview quality - comfortable | survey respondents |  | main | ✓ |  |  |  |  |  | 0.69 | text |
| T4 | C |  | Perceived interview quality - naturalness | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived interview quality - naturalness | survey respondents |  | main | ✓ |  |  |  |  |  | 0.014 | text |
| T4 | C |  | Perceived interview quality index | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived interview quality index | survey respondents |  | main | ✓ |  |  |  |  |  | 0.076 | text |
| T4 | C |  | Perceived follow-up flow | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived follow-up flow | survey respondents |  | main | ✓ |  |  |  |  |  | 0.78 | text |
| T4 | C |  | Perceived frequency of feedback | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived frequency of feedback | survey respondents |  | main | ✓ |  |  |  |  |  | 0.25 | text |
| T4 | C |  | Perceived fairness | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived fairness | survey respondents |  | main | ✓ |  |  |  |  |  | 0.68 | text |
| T4 | C |  | Positive sentiment in open-ended feedback | survey respondents |  | reference | ✓ |  | 52 |  |  |  |  | text |
| T4 | T1 | C | Positive sentiment in open-ended feedback | survey respondents |  | main | ✓ |  | 71 |  |  |  | 0.005 | text |

### Checks: 55 failing, 180 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 10): "The interview starts with questions about the suitability of applicants for the position... recruiters provide additiona"
- **fail** `tasks[0].arms[3].sample_population` quote_not_found: quote not found in the PDF text (p. 36): "applicants who chose the AI voice agent as the interviewer"
- **fail** `tasks[0].arms[3].sample_population_type` quote_not_found: quote not found in the PDF text (p. 36): "applicants who chose the AI voice agent as the interviewer"
- **fail** `tasks[0].arms[3].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 36): "applicants who chose the AI voice agent as the interviewer"
- **fail** `tasks[0].arms[3].ai_model` quote_not_found: quote not found in the PDF text (p. 36): "applicants who chose the AI voice agent as the interviewer"
- **fail** `tasks[0].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 36): "applicants who chose the AI voice agent as the interviewer"
- **fail** `tasks[0].arms[3].ai_measure` quote_not_found: quote not found in the PDF text (p. 36): "applicants who chose the AI voice agent as the interviewer"
- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 10): "The interview starts with questions about the suitability of applicants for the position... recruiters provide additiona"
- **fail** `tasks[2].soc_major_group` quote_not_found: quote not found in the PDF text (p. 1): "HR recruiters"
- **fail** `tasks[3].results[0].stats` quote_not_found: quote not found in the PDF text (p. 36): "We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.8"
- **fail** `tasks[3].results[1].stats` quote_not_found: quote not found in the PDF text (p. 36): "We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.8"
- **fail** `tasks[3].results[1].effect` quote_not_found: quote not found in the PDF text (p. 36): "We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.8"
- **fail** `tasks[0].arms[3].n_arm` number_not_in_quote: n_arm = 10255 does not appear in its quote
- **fail** `tasks[0].results[7].effect:effect_value` number_not_in_quote: effect_value = 0.91 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 68.84 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 73.36 does not appear in its quote
- **fail** `tasks[0].results[17].effect:effect_value` number_not_in_quote: effect_value = 6 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 23.992 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 86.265 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 66.946 does not appear in its quote
- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 3.37 does not appear in its quote
- **fail** `tasks[0].results[41].stats:mean` number_not_in_quote: mean = 49.82 does not appear in its quote
- **fail** `tasks[0].results[43].stats:mean` number_not_in_quote: mean = 3.18 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 48.62 does not appear in its quote
- **fail** `tasks[0].results[47].stats:mean` number_not_in_quote: mean = 3.26 does not appear in its quote
- **fail** `tasks[0].results[49].stats:mean` number_not_in_quote: mean = 49.11 does not appear in its quote
- **fail** `tasks[1].results[10].stats:mean` number_not_in_quote: mean = 0.217 does not appear in its quote
- **fail** `tasks[1].results[11].stats:mean` number_not_in_quote: mean = 0.103 does not appear in its quote
- **fail** `tasks[1].results[24].stats:mean` number_not_in_quote: mean = 0.388 does not appear in its quote
- **fail** `tasks[2].results[8]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[9]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[12]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[13]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[16]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[17]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[20]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[21]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[32].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[33].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[34].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[35].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[36].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[37].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[38].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[1].results[12].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[1].results[13].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[1].results[14].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[1].results[15].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[1].results[16].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[1].results[17].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[1].results[18].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[1].results[19].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[22].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[23].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].arms[4].confidence.arm` low_confidence: Exact count not provided as a single figure.
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0026 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0023 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:p_value` number_on_page_not_in_quote: p_value = 0.025 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 7560 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 1.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 4512 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.516 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 3877 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.971 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 3318 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 3374 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.775 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 13601 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.022 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 13861 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.376 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 3583 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 3649 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 0.713 is on the cited page but not in the quote
- **warn** `tasks[1].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 28785 is on the cited page but not in the quote
- **warn** `tasks[1].results[25].effect:se` number_on_page_not_in_quote: se = 0.0099 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` n_not_in_quote: n_obs = 15303 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 9864 is on the cited page but not in the quote
- **warn** `tasks[2].results[7].effect:se` number_on_page_not_in_quote: se = 0.012 is on the cited page but not in the quote
- **warn** `tasks[2].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 9864 is on the cited page but not in the quote
- **warn** `tasks[2].results[8].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[2].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 9864 is on the cited page but not in the quote
- **warn** `tasks[2].results[9].effect:se` number_on_page_not_in_quote: se = 0.012 is on the cited page but not in the quote
- **warn** `tasks[2].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 12732 is on the cited page but not in the quote
- **warn** `tasks[2].results[11].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[2].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 12732 is on the cited page but not in the quote
- **warn** `tasks[2].results[12].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[2].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 12732 is on the cited page but not in the quote
- **warn** `tasks[2].results[13].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[2].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 4538 is on the cited page but not in the quote
- **warn** `tasks[2].results[15].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[2].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 4538 is on the cited page but not in the quote
- **warn** `tasks[2].results[16].effect:se` number_on_page_not_in_quote: se = 0.016 is on the cited page but not in the quote
- **warn** `tasks[2].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 4538 is on the cited page but not in the quote
- **warn** `tasks[2].results[17].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[2].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 2091 is on the cited page but not in the quote
- **warn** `tasks[2].results[19].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[2].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 2091 is on the cited page but not in the quote
- **warn** `tasks[2].results[20].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[2].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 2091 is on the cited page but not in the quote
- **warn** `tasks[2].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 224 is on the cited page but not in the quote
- **warn** `tasks[2].results[23].effect:se` number_on_page_not_in_quote: se = 0.0215 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[1].results[4].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[1].results[5].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[1].results[7].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[1].results[8].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[1].results[9].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[1].results[10].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[1].results[11].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[1].results[22].finding_type` other_without_term: finding_type is other without a proposed term
- …
