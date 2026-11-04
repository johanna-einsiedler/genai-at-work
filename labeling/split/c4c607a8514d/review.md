# Split extraction, a trial — Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews (c4c607a8514d)

Four passes run 2026-11-04 01:03 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 330,057 input and 156,809 output tokens, about $2.54. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Job application and hiring process | Applicants go through screening, interviews, and potential hiring, with their outcomes and interview transcripts analyzed. | applicants | p. 5 ✓ “We conducted our natural field experiment in partnership with a recruitment firm2 involving 70,884 applications for entry-level customer service jobs” |
| T2 | Working as customer service representative | Hired applicants work in customer service jobs and their performance is tracked. | hired applicants | p. 19 ✓ “For a subset of employees, we also observe job performance. We focus on three variables that are commonly considered to jointly determine a customer service worker’s productivity” |
| T3 | Evaluating applicant interviews | Recruiters evaluate candidate interviews, assign scores, and make hiring decisions. | recruiters | p. 31 ✓ “To determine whether to extend an offer to an applicant, recruiters have three signals about an applicant’s quality available to them” |
| T4 | Completing applicant experience survey | Applicants respond to survey questions about their interview experience and views on AI. | survey respondents | p. 15 ✓ “To collect more detailed data on applicants’ beliefs and experiences, the firm invited applicants to participate in a customer experience survey.” |
| T5 | Completing standardized tests | Applicants complete standardized language and analytical tests. | applicants | p. 11 ✓ “If an interview is successfully completed, applicants are invited to a standardized test. The test takes about 30 minutes and contains a language and a quantitative skill component” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5 | yes | no_ai_concurrent | Human Interviewer | Interviewed by a human recruiter | applicants | 13557 | p. 14 ✓ “13,557 applications (20.22%) were randomized into the Human Interviewer condition” | p. 13 ✓ “In the Human Interviewer condition, applicants are interviewed by a human recruiter.” |
| T1 | T1, T2, T3, T4, T5 |  |  | AI Interviewer | Interviewed by an AI voice agent | applicants | 40103 | p. 14 ✓ “In total, 40,103 applications (59.81%) were randomized into the AI Interviewer condition” | p. 13 ✓ “In the AI Interviewer condition, applicants are instead interviewed by an AI voice agent.” |
| T2 | T5, T1 | yes | no_ai_concurrent | Choice of Human | Applicant chose the human interviewer in the Choice condition | applicants in Choice condition |  |  | p. 37 ✓ “Applicants who chose the human interviewer obtained higher test scores of 3.37 and 49.77 on the language and analytical tests, respectively.” |
| T3 | T5, T1 |  |  | Choice of AI | Applicant chose the AI voice agent in the Choice condition | applicants in Choice condition |  |  | p. 37 ✓ “Applicants who selected the AI voice agent scored an average of 3.14 (out of 6) on the language test and 47.54 (out of 100) on the analytical test.” |
| T4 | T5 | yes | other_ai | Assigned AI | Assigned to the AI voice agent condition | applicants |  |  | p. 38 ✓ “That is, we compare applicants who got assigned the AI voice agent in AI Interviewer with those who chose it in Choice of Interviewer” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_offer | Received job offer | share | up | labour_market |  | employment_hiring | worker | firm records | p. 16 ✓ “The likelihood of receiving a job offer is 8.70% in the Human Interviewer condition (1,179 out of 13,557 applicants) and 9.73% in the AI Interviewer condition” |
| out_start | Started job | share | up | labour_market |  | employment_hiring | worker | firm records | p. 16 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job” |
| out_retention | Employed after X months | share | up | labour_market |  | employment_hiring | worker | firm records | p. 16 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” |
| out_accept | Accepted job offer | share | up | labour_market |  | employment_hiring | worker | firm records | p. 34 ✓ “In total, of the 6,319 job offers made, applicants accepted 5,854, implying a 92.64% acceptance rate.” |
| out_aht | Average handle time | minutes | down | performance | duration | productivity_time | worker | system data | p. 19 ✓ “The first is average handle time, the average number of minutes a worker spends handling a customer request from start to finish.” |
| out_qa | Quality assurance | score | up | performance | rating | productivity_quality | worker | employer assessment | p. 19 ✓ “The second is the quality assurance score (between 0 and 100), the employer’s assessment of a worker’s quality in handling customer requests” |
| out_csat | Customer satisfaction | score | up | performance | rating | productivity_quality | worker | customer feedback | p. 21 ✓ “The third is the customer satisfaction score (between 0 and 100),15 which measures customer feedback elicited after a request” |
| out_vol_sep | Voluntary separation | share | neutral | labour_market |  | employment_hiring | worker | firm records | p. 18 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily” |
| out_topic_cov | Percentage of topics covered | share | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | NLP on transcript | p. 23 ✓ “Starting with Panels A and D, which display the percentage of topics covered, we find that an average AI-led interview covers 45% of all possible topics” |
| out_topic_ord | Correlation actual with guideline topic order | Kendall's tau | up | performance | rating | productivity_quality | output | NLP on transcript | p. 23 ✓ “We next turn to the correlation of the actual with guideline topic order, displayed in Panels B and E.” |
| out_q_sim | Similarity actual with guideline questions | cosine similarity | up | performance | rating | productivity_quality | output | NLP on transcript | p. 23 ✓ “Third, in Panels C and F, we compare the similarity of the actual with guideline questions asked by the recruiters across conditions.” |
| out_q_dist | Question distance score | distance score | down | performance | dispersion | performance_dispersion | output | NLP on transcript | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer (see Appendix Table B.8 for details).” |
| out_follow_up | Likelihood interviewer next move is follow-up question | share | up | behaviour |  | productivity_quality | worker | NLP on transcript | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question depending on whether the applicant’s response showed a specificity deficit or a substantive deficit.” |
| out_info | Unique information elements elicited | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | NLP on transcript | p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview; including Adaptive follow-up questions increases this number to 10.06.” |
| out_exchanges | Number of exchanges interviewer-applicant | count | up | behaviour |  | productivity_time | worker | NLP on transcript | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| out_vocab | Vocabulary richness score | score | up | performance | rating | productivity_quality | worker | NLP on transcript | p. 29 ✓ “we find that the number of exchanges between the interviewer and the applicant, as well as the richness of applicants’ vocabulary and the syntactic complexity, are significantly positive predictors.” |
| out_syntax | Syntactic complexity score | score | up | performance | rating | productivity_quality | worker | NLP on transcript | p. 29 ✓ “we find that the number of exchanges between the interviewer and the applicant, as well as the richness of applicants’ vocabulary and the syntactic complexity, are significantly positive predictors.” |
| out_disc_mark | Discourse marker frequency | count per minute | up | behaviour |  | productivity_time | worker | NLP on transcript | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| out_style | Linguistic style match index | index | up | behaviour |  | productivity_quality | worker | NLP on transcript | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| out_filler | Filler word frequency | count per minute | down | behaviour |  | productivity_time | worker | NLP on transcript | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| out_q_applicant | Number of questions by applicant | count | neutral | behaviour |  | productivity_time | worker | NLP on transcript | p. 29 ✓ “In contrast, the frequency with which applicants use backchannel cues and the number of questions they pose are negative predictors.” |
| out_backchannel | Backchannel cue frequency | count per minute | down | behaviour |  | productivity_time | worker | NLP on transcript | p. 29 ✓ “In contrast, the frequency with which applicants use backchannel cues and the number of questions they pose are negative predictors.” |
| out_comp | Interview is comprehensive | share | up | performance | pass_rate | productivity_quality | output | NLP on transcript | p. 83 ✓ “In total, 42% of interviews conducted by the AI voice agent and 39% of interviews conducted by a human recruiter are classified in this way.” |
| out_int_score | Interview score | score | up | performance | rating | productivity_quality | output | recruiter rating | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference” |
| out_int_sent | Sentiment of interview justification (positive/negative) | share | up | subjective |  | productivity_quality | worker | NLP on text | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” |
| out_w_int | Weight of interview score on job offer | coefficient | neutral | behaviour |  | other | worker | regression interaction | p. 31 ✓ “Importantly, we find a significant interaction when comparing the influence of each signal in Human Interviewer relative to AI Interviewer.” |
| out_w_lang | Weight of language test score on job offer | coefficient | neutral | behaviour |  | other | worker | regression interaction | p. 31 ✓ “Importantly, we find a significant interaction when comparing the influence of each signal in Human Interviewer relative to AI Interviewer.” |
| out_w_anal | Weight of analytical test score on job offer | coefficient | neutral | behaviour |  | other | worker | regression interaction | p. 31 ✓ “Importantly, we find a significant interaction when comparing the influence of each signal in Human Interviewer relative to AI Interviewer.” |
| out_nps | Net promoter score | rating | up | subjective |  | secondary_outcome | worker | survey | p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” |
| out_surv_rec_qual | Perceived recruiter quality measures | rating | up | subjective |  | secondary_outcome | worker | survey | p. 35 ✓ “Applicants rated recruiter quality similarly in the AI Interviewer and Human Interviewer conditions. In particular, there were no significant differences in how knowledgeable applicants thought the recruiter was” |
| out_surv_int_qual | Perceived interview quality measures | rating | up | subjective |  | secondary_outcome | worker | survey | p. 35 ✓ “We find that applicants rate interviews conducted with the AI voice agent as slightly less stressful and more comfortable” |
| out_surv_pos | Positive sentiment in open-ended feedback | share | up | subjective |  | secondary_outcome | worker | NLP on survey | p. 35 ✓ “In total, 9.60% of applicants in the Human Interviewer and AI Interviewer conditions provided a response. We use sentiment analysis to classify whether applicants express negative, positive, or neutral sentiment in their text.” |
| out_lang | Language test score | score | up | performance | rating | productivity_quality | worker | standardized test | p. 37 ✓ “We start by analyzing the association between applicants’ choices in Choice of Interviewer and their test scores. Applicants who selected the AI voice agent scored an average of 3.14 (out of 6) on the language test” |
| out_anal | Analytical test score | score | up | performance | rating | productivity_quality | worker | standardized test | p. 37 ✓ “We start by analyzing the association between applicants’ choices in Choice of Interviewer and their test scores. Applicants who selected the AI voice agent scored an average of 3.14 (out of 6) on the language test and 47.54 (out of 100) on the analytical test.” |
| out_exp | Weight of review experience on job offer rate | coefficient | neutral | behaviour |  | other | worker | regression interaction | p. 88 ✓ “we interact the number of interviews reviewed with a treatment dummy. We find a significant and positive interaction effect” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_offer_unc | T1 | T1 vs C | out_offer | unconditional sample |  | ai_vs_no_ai | itt | Figure 1, Table B.5 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Received job offer, for unconditional sample. | p. 16 ✓ “The likelihood of receiving a job offer is 8.70% in the Human Interviewer condition (1,179 out of 13,557 applicants) and 9.73% in the AI Interviewer condition (3,904 out of 40,103 applicants).” |
| est_start_unc | T1 | T1 vs C | out_start | unconditional sample |  | ai_vs_no_ai | itt | Figure 1, Table B.5 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Started job, for unconditional sample. | p. 16 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job” |
| est_ret1_unc | T1 | T1 vs C | out_retention | unconditional sample | 1 month | ai_vs_no_ai | itt | Figure 1, Table B.5 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for unconditional sample, at 1 month. | p. 16 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” |
| est_ret2_unc | T1 | T1 vs C | out_retention | unconditional sample | 2 months | ai_vs_no_ai | itt | Figure 1, Table B.5 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for unconditional sample, at 2 months. | p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months, 18% higher after three months, and 19% higher after four months” |
| est_ret3_unc | T1 | T1 vs C | out_retention | unconditional sample | 3 months | ai_vs_no_ai | itt | Figure 1, Table B.5 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for unconditional sample, at 3 months. | p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months, 18% higher after three months, and 19% higher after four months” |
| est_ret4_unc | T1 | T1 vs C | out_retention | unconditional sample | 4 months | ai_vs_no_ai | itt | Figure 1, Table B.5 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for unconditional sample, at 4 months. | p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months, 18% higher after three months, and 19% higher after four months” |
| est_start_cond | T1 | T1 vs C | out_start | applicants who accepted an offer |  | ai_vs_no_ai | itt | Figure A.3, Table B.6 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Started job, for applicants who accepted an offer. | p. 4 ✓ “Conditional on accepting an offer, applicants in the AI Interviewer condition have a 7% higher likelihood of starting their job (p = 0.003) and a 6% higher likelihood of still being employed after one month (p = 0.025)” |
| est_ret1_cond | T1 | T1 vs C | out_retention | applicants who accepted an offer | 1 month | ai_vs_no_ai | itt | Figure A.3, Table B.6 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for applicants who accepted an offer, at 1 month. | p. 4 ✓ “Conditional on accepting an offer, applicants in the AI Interviewer condition have a 7% higher likelihood of starting their job (p = 0.003) and a 6% higher likelihood of still being employed after one month (p = 0.025)” |
| est_ret2_cond | T1 | T1 vs C | out_retention | applicants who accepted an offer | 2 months | ai_vs_no_ai | itt | Figure A.3, Table B.6 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for applicants who accepted an offer, at 2 months. | p. 18 ✓ “after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed (p = 0.034); after three months, these numbers are 53.71% and 56.96% (p = 0.057); and after four months, they are 53.26% and 56.60% (p = 0.050).” |
| est_ret3_cond | T1 | T1 vs C | out_retention | applicants who accepted an offer | 3 months | ai_vs_no_ai | itt | Figure A.3, Table B.6 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for applicants who accepted an offer, at 3 months. | p. 18 ✓ “after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed (p = 0.034); after three months, these numbers are 53.71% and 56.96% (p = 0.057); and after four months, they are 53.26% and 56.60% (p = 0.050).” |
| est_ret4_cond | T1 | T1 vs C | out_retention | applicants who accepted an offer | 4 months | ai_vs_no_ai | itt | Figure A.3, Table B.6 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for applicants who accepted an offer, at 4 months. | p. 18 ✓ “after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed (p = 0.034); after three months, these numbers are 53.71% and 56.96% (p = 0.057); and after four months, they are 53.26% and 56.60% (p = 0.050).” |
| est_accept | T1 | T1 vs C | out_accept | applicants who receive job offers |  | ai_vs_no_ai | itt |  | In Job application and hiring process, AI Interviewer versus Human Interviewer on Accepted job offer, for applicants who receive job offers. | p. 34 ✓ “In total, of the 6,319 job offers made, applicants accepted 5,854, implying a 92.64% acceptance rate. In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%.” |
| est_accept_choice | T1 | T3 vs T2 | out_accept | applicants who receive job offers in Choice condition |  | association | not_applicable |  | In Job application and hiring process, Choice of AI versus Choice of Human on Accepted job offer, for applicants who receive job offers in Choice condition. | p. 34 ✓ “In the Choice of interviewer condition, 92.73% of applicants who chose the human interviewer accepted an offer, compared to 92.57% of those who chose the AI interviewer.” |
| est_perf_aht | T2 | T1 vs C | out_aht | applicants hired |  | ai_vs_no_ai | itt | Table 1 | In Working as customer service representative, AI Interviewer versus Human Interviewer on Average handle time, for applicants hired. | p. 19 ✓ “We compare these productivity measures between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition. We estimate OLS regressions controlling for client, month and worker tenure fixed effects.” |
| est_perf_qa | T2 | T1 vs C | out_qa | applicants hired |  | ai_vs_no_ai | itt | Table 1 | In Working as customer service representative, AI Interviewer versus Human Interviewer on Quality assurance, for applicants hired. | p. 19 ✓ “We compare these productivity measures between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition. We estimate OLS regressions controlling for client, month and worker tenure fixed effects.” |
| est_perf_csat | T2 | T1 vs C | out_csat | applicants hired |  | ai_vs_no_ai | itt | Table 1 | In Working as customer service representative, AI Interviewer versus Human Interviewer on Customer satisfaction, for applicants hired. | p. 19 ✓ “We compare these productivity measures between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition. We estimate OLS regressions controlling for client, month and worker tenure fixed effects.” |
| est_sep | T2 | T1 vs C | out_vol_sep | employees who left their jobs |  | ai_vs_no_ai | itt |  | In Working as customer service representative, AI Interviewer versus Human Interviewer on Voluntary separation, for employees who left their jobs. | p. 18 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” |
| est_top_cov | T1 | T1 vs C | out_topic_cov | unconditional sample |  | ai_vs_no_ai | itt | Figure 2 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Percentage of topics covered, for unconditional sample. | p. 23 ✓ “Starting with Panels A and D, which display the percentage of topics covered, we find that an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%” |
| est_top_ord | T1 | T1 vs C | out_topic_ord | unconditional sample |  | ai_vs_no_ai | itt | Figure 2 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Correlation actual with guideline topic order, for unconditional sample. | p. 23 ✓ “We next turn to the correlation of the actual with guideline topic order, displayed in Panels B and E.” |
| est_q_sim | T1 | T1 vs C | out_q_sim | unconditional sample |  | ai_vs_no_ai | itt | Figure 2 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Similarity actual with guideline questions, for unconditional sample. | p. 23 ✓ “Third, in Panels C and F, we compare the similarity of the actual with guideline questions asked by the recruiters across conditions.” |
| est_q_dist | T1 | T1 vs C | out_q_dist | unconditional sample |  | ai_vs_no_ai | itt | Table B.8 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Question distance score, for unconditional sample. | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer (see Appendix Table B.8 for details).” |
| est_follow_no_spec | T1 | T1 vs C | out_follow_up | applicant response with no specificity deficit |  | ai_vs_no_ai | itt | Figure 3 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Likelihood interviewer next move is follow-up question, for applicant response with no specificity deficit. | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question depending on whether the applicant’s response showed a specificity deficit or a substantive deficit.” |
| est_follow_spec | T1 | T1 vs C | out_follow_up | applicant response with specificity deficit |  | ai_vs_no_ai | itt | Figure 3 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Likelihood interviewer next move is follow-up question, for applicant response with specificity deficit. | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question depending on whether the applicant’s response showed a specificity deficit or a substantive deficit.” |
| est_follow_no_subs | T1 | T1 vs C | out_follow_up | applicant response with no substantive deficit |  | ai_vs_no_ai | itt | Figure 3 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Likelihood interviewer next move is follow-up question, for applicant response with no substantive deficit. | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question depending on whether the applicant’s response showed a specificity deficit or a substantive deficit.” |
| est_follow_subs | T1 | T1 vs C | out_follow_up | applicant response with substantive deficit |  | ai_vs_no_ai | itt | Figure 3 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Likelihood interviewer next move is follow-up question, for applicant response with substantive deficit. | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question depending on whether the applicant’s response showed a specificity deficit or a substantive deficit.” |
| est_info | T1 | T1 vs C | out_info | unconditional sample |  | ai_vs_no_ai | itt | Figure 3, Figure A.5 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Unique information elements elicited, for unconditional sample. | p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview; including Adaptive follow-up questions increases this number to 10.06. In AI Interviewer, the corresponding numbers are 13.02 and 14.67.” |
| est_exchanges | T1 | T1 vs C | out_exchanges | unconditional sample |  | ai_vs_no_ai | itt | Figure 4 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Number of exchanges interviewer-applicant, for unconditional sample. | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| est_vocab | T1 | T1 vs C | out_vocab | unconditional sample |  | ai_vs_no_ai | itt | Figure 4 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Vocabulary richness score, for unconditional sample. | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| est_syntax | T1 | T1 vs C | out_syntax | unconditional sample |  | ai_vs_no_ai | itt | Figure 4 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Syntactic complexity score, for unconditional sample. | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| est_disc | T1 | T1 vs C | out_disc_mark | unconditional sample |  | ai_vs_no_ai | itt | Figure 4 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Discourse marker frequency, for unconditional sample. | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| est_style | T1 | T1 vs C | out_style | unconditional sample |  | ai_vs_no_ai | itt | Figure 4 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Linguistic style match index, for unconditional sample. | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| est_filler | T1 | T1 vs C | out_filler | unconditional sample |  | ai_vs_no_ai | itt | Figure 4 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Filler word frequency, for unconditional sample. | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| est_q_app | T1 | T1 vs C | out_q_applicant | unconditional sample |  | ai_vs_no_ai | itt | Figure 4 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Number of questions by applicant, for unconditional sample. | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| est_backchannel | T1 | T1 vs C | out_backchannel | unconditional sample |  | ai_vs_no_ai | itt | Figure 4 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Backchannel cue frequency, for unconditional sample. | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| est_comp | T1 | T1 vs C | out_comp | unconditional sample |  | ai_vs_no_ai | itt | Table B.17 | In Job application and hiring process, AI Interviewer versus Human Interviewer on Interview is comprehensive, for unconditional sample. | p. 83 ✓ “In total, 42% of interviews conducted by the AI voice agent and 39% of interviews conducted by a human recruiter are classified in this way.” |
| est_score_walkin | T3 | T1 vs C | out_int_score | Walk-in mode |  | ai_vs_no_ai | itt | Figure A.8 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Interview score, for Walk-in mode. | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference” |
| est_score_remote | T3 | T1 vs C | out_int_score | Remote mode |  | ai_vs_no_ai | itt | Figure A.8 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Interview score, for Remote mode. | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference” |
| est_score_full | T3 | T1 vs C | out_int_score | Full sample |  | ai_vs_no_ai | itt | Figure A.8 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Interview score, for Full sample. | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference” |
| est_sent | T3 | T1 vs C | out_int_sent | applicants with text justification |  | ai_vs_no_ai | itt |  | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Sentiment of interview justification (positive/negative), for applicants with text justification. | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” |
| est_w_int_walkin | T3 | T1 vs C | out_w_int | Walk-in mode |  | interaction | itt | Table 2 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of interview score on job offer, for Walk-in mode. | p. 31 ✓ “Importantly, we find a significant interaction when comparing the influence of each signal in Human Interviewer relative to AI Interviewer.” |
| est_w_lang_walkin | T3 | T1 vs C | out_w_lang | Walk-in mode |  | interaction | itt | Table 2 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of language test score on job offer, for Walk-in mode. | p. 31 ✓ “Importantly, we find a significant interaction when comparing the influence of each signal in Human Interviewer relative to AI Interviewer.” |
| est_w_anal_walkin | T3 | T1 vs C | out_w_anal | Walk-in mode |  | interaction | itt | Table 2 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of analytical test score on job offer, for Walk-in mode. | p. 31 ✓ “Importantly, we find a significant interaction when comparing the influence of each signal in Human Interviewer relative to AI Interviewer.” |
| est_w_int_full | T3 | T1 vs C | out_w_int | Full sample |  | interaction | itt | Table B.10 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of interview score on job offer, for Full sample. | p. 31 ✓ “In Table 2, we regress the recruiters’ decisions about whether to extend a job offer to an applicant on interview, analytical, and language scores.” |
| est_w_lang_full | T3 | T1 vs C | out_w_lang | Full sample |  | interaction | itt | Table B.10 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of language test score on job offer, for Full sample. | p. 31 ✓ “In Table 2, we regress the recruiters’ decisions about whether to extend a job offer to an applicant on interview, analytical, and language scores.” |
| est_w_anal_full | T3 | T1 vs C | out_w_anal | Full sample |  | interaction | itt | Table B.10 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of analytical test score on job offer, for Full sample. | p. 31 ✓ “In Table 2, we regress the recruiters’ decisions about whether to extend a job offer to an applicant on interview, analytical, and language scores.” |
| est_w_int_less | T3 | T1 vs C | out_w_int | recruiters who consider interview <= test |  | interaction | itt | Table B.11 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of interview score on job offer, for recruiters who consider interview <= test. | p. 32 ✓ “We exploit this heterogeneity by repeating the analysis of Table 2 separately for the sample of recruiters who state in the recruiter survey that the interview score is equally or less important than the test scores in determining their offer decisions, and recruiters who state that interview scores are more important.” |
| est_w_int_more | T3 | T1 vs C | out_w_int | recruiters who consider interview > test |  | interaction | itt | Table B.11 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of interview score on job offer, for recruiters who consider interview > test. | p. 32 ✓ “We exploit this heterogeneity by repeating the analysis of Table 2 separately for the sample of recruiters who state in the recruiter survey that the interview score is equally or less important than the test scores in determining their offer decisions, and recruiters who state that interview scores are more important.” |
| est_w_lang_less | T3 | T1 vs C | out_w_lang | recruiters who consider interview <= test |  | interaction | itt | Table B.11 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of language test score on job offer, for recruiters who consider interview <= test. | p. 32 ✓ “We exploit this heterogeneity by repeating the analysis of Table 2 separately for the sample of recruiters who state in the recruiter survey that the interview score is equally or less important than the test scores in determining their offer decisions, and recruiters who state that interview scores are more important.” |
| est_w_lang_more | T3 | T1 vs C | out_w_lang | recruiters who consider interview > test |  | interaction | itt | Table B.11 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of language test score on job offer, for recruiters who consider interview > test. | p. 32 ✓ “We exploit this heterogeneity by repeating the analysis of Table 2 separately for the sample of recruiters who state in the recruiter survey that the interview score is equally or less important than the test scores in determining their offer decisions, and recruiters who state that interview scores are more important.” |
| est_w_anal_less | T3 | T1 vs C | out_w_anal | recruiters who consider interview <= test |  | interaction | itt | Table B.11 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of analytical test score on job offer, for recruiters who consider interview <= test. | p. 32 ✓ “We exploit this heterogeneity by repeating the analysis of Table 2 separately for the sample of recruiters who state in the recruiter survey that the interview score is equally or less important than the test scores in determining their offer decisions, and recruiters who state that interview scores are more important.” |
| est_w_anal_more | T3 | T1 vs C | out_w_anal | recruiters who consider interview > test |  | interaction | itt | Table B.11 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of analytical test score on job offer, for recruiters who consider interview > test. | p. 32 ✓ “We exploit this heterogeneity by repeating the analysis of Table 2 separately for the sample of recruiters who state in the recruiter survey that the interview score is equally or less important than the test scores in determining their offer decisions, and recruiters who state that interview scores are more important.” |
| est_nps | T4 | T1 vs C | out_nps | survey respondents |  | ai_vs_no_ai | itt |  | In Completing applicant experience survey, AI Interviewer versus Human Interviewer on Net promoter score, for survey respondents. | p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” |
| est_surv_rec | T4 | T1 vs C | out_surv_rec_qual | survey respondents |  | ai_vs_no_ai | itt |  | In Completing applicant experience survey, AI Interviewer versus Human Interviewer on Perceived recruiter quality measures, for survey respondents. | p. 35 ✓ “Applicants rated recruiter quality similarly in the AI Interviewer and Human Interviewer conditions. In particular, there were no significant differences in how knowledgeable applicants thought the recruiter was” |
| est_surv_int | T4 | T1 vs C | out_surv_int_qual | survey respondents |  | ai_vs_no_ai | itt |  | In Completing applicant experience survey, AI Interviewer versus Human Interviewer on Perceived interview quality measures, for survey respondents. | p. 35 ✓ “We find that applicants rate interviews conducted with the AI voice agent as slightly less stressful and more comfortable” |
| est_surv_pos | T4 | T1 vs C | out_surv_pos | survey respondents |  | ai_vs_no_ai | itt |  | In Completing applicant experience survey, AI Interviewer versus Human Interviewer on Positive sentiment in open-ended feedback, for survey respondents. | p. 35 ✓ “In total, 9.60% of applicants in the Human Interviewer and AI Interviewer conditions provided a response. We use sentiment analysis to classify whether applicants express negative, positive, or neutral sentiment in their text.” |
| est_lang_choice | T5 | T3 vs T2 | out_lang | applicants in Choice condition |  | association | not_applicable | Table B.15, Figure A.11 | In Completing standardized tests, Choice of AI versus Choice of Human on Language test score, for applicants in Choice condition. | p. 37 ✓ “We start by analyzing the association between applicants’ choices in Choice of Interviewer and their test scores. Applicants who selected the AI voice agent scored an average of 3.14 (out of 6) on the language test” |
| est_anal_choice | T5 | T3 vs T2 | out_anal | applicants in Choice condition |  | association | not_applicable | Table B.15, Figure A.11 | In Completing standardized tests, Choice of AI versus Choice of Human on Analytical test score, for applicants in Choice condition. | p. 37 ✓ “We start by analyzing the association between applicants’ choices in Choice of Interviewer and their test scores. Applicants who selected the AI voice agent scored an average of 3.14 (out of 6) on the language test and 47.54 (out of 100) on the analytical test.” |
| est_lang_ai_ass | T5 | T3 vs T4 | out_lang | applicants assigned to or choosing AI |  | other | not_applicable | Table B.16 | In Completing standardized tests, Choice of AI versus Assigned AI on Language test score, for applicants assigned to or choosing AI. | p. 38 ✓ “We regress on test scores a dummy that is equal to one if the applicant has chosen the respective interviewer and zero if the applicant got assigned the interviewer. We find that applicants who choose AI have lower test scores than those assigned to it” |
| est_anal_ai_ass | T5 | T3 vs T4 | out_anal | applicants assigned to or choosing AI |  | other | not_applicable | Table B.16 | In Completing standardized tests, Choice of AI versus Assigned AI on Analytical test score, for applicants assigned to or choosing AI. | p. 38 ✓ “We regress on test scores a dummy that is equal to one if the applicant has chosen the respective interviewer and zero if the applicant got assigned the interviewer. We find that applicants who choose AI have lower test scores than those assigned to it” |
| est_lang_hum_ass | T5 | T2 vs C | out_lang | applicants assigned to or choosing human |  | other | not_applicable | Table B.16 | In Completing standardized tests, Choice of Human versus Human Interviewer on Language test score, for applicants assigned to or choosing human. | p. 38 ✓ “whereas applicants who choose the human interviewer have higher test scores.” |
| est_anal_hum_ass | T5 | T2 vs C | out_anal | applicants assigned to or choosing human |  | other | not_applicable | Table B.16 | In Completing standardized tests, Choice of Human versus Human Interviewer on Analytical test score, for applicants assigned to or choosing human. | p. 38 ✓ “whereas applicants who choose the human interviewer have higher test scores.” |
| est_exp_interaction | T3 | T1 vs C | out_exp | Full sample |  | interaction | itt | Table E.1 | In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of review experience on job offer rate, for Full sample. | p. 88 ✓ “we interact the number of interviews reviewed with a treatment dummy. We find a significant and positive interaction effect” |

## b. The exhibits as printed

### Table 1 (p. 22) — Job performance of applicants hired

Cells found on the page: 31/31 (table_cells).

|  | Average handle time (minutes) (1) | Average handle time (minutes) (2) | Quality assurance (0-100) (3) | Quality assurance (0-100) (4) | Customer satisfaction (0-100) (5) | Customer satisfaction (0-100) (6) |
|---|---|---|---|---|---|---|
| AI Interviewer | 1.519 | 1.332 | -0.293 | -0.318 | 1.618 | 1.444 |
| AI Interviewer (SE) | (1.027) | (1.005) | (0.535) | (0.516) | (0.990) | (0.971) |
| Dependent variable mean | 23.992 | 23.992 | 86.265 | 86.265 | 66.946 | 66.946 |
| Observations | 7,560 | 7,560 | 4,512 | 4,512 | 3,877 | 3,877 |
| R2 | 0.295 | 0.303 | 0.361 | 0.380 | 0.450 | 0.470 |
| Client FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Month & tenure FE | – | Yes | – | Yes | – | Yes |

*Notes:* Notes: The table shows OLS estimates of differences in worker job performance by treatment condition. AI interviewer is an indicator equal to one if the interview leading to the hiring of the worker was AI-led, and zero if it was human-led. The dependent variable in columns (1)-(2) denotes the time (in minutes) a worker spent handling a customer service request, averaged across a month among all requests handled by the worker. The dependent variable in (3)-(4) is a monthly quality assurance score (from 0 to 100) by the employer about the worker, where higher scores indicate better performance by the worker. The dependent variable in (5)-(6) is satisfaction reported by customers for requests handled by a worker (from 0 to 100), averaged across a month. Observations for this regression are at the worker-month level, and all standard errors are clustered at the worker level. Significance levels: * p <0.1, ** p <0.05, *** p <0.01.

### Table 2 (p. 34) — Predicting job offer decisions of recruiters

Cells found on the page: 31/31 (table_cells).

| Dependent variable: Job Offer Made | (1) | (2) |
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

*Notes:* Notes: The table shows OLS estimates predicting job offer decisions of recruiters using standardized test scores and interview scores. The dependent variable is a dummy equal to one if an application led to a job offer. Test scores are standardized. "AI Interviewer" is a dummy equal to one if the application was in the AI Interviewer condition, and zero if the application was in the Human Interviewer condition. Controls include an applicant's gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm's job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.1 (p. 56) — Topics covered in the interviews

Cells found on the page: 1/1 (table_cells).

| Topic | Applicability | Example of question | Key signal(s) |
|---|---|---|---|
| Introduction | All | "Hi [name], thanks for applying to [Employer]. Is now still a good time to chat about your experience?" | Professionalism; applicant readiness |
| Source verification | All | "Out of curiosity, where did you see this opening advertised?" | Channel efficacy; genuine interest |
| Location and commute | On-site roles | "Where are you based and roughly how long would the drive to our [city] site take?" | Commute feasibility; punctuality risk |
| Motivation & attrition risks | All | "What attracted you to this opportunity and how does it align with your longer-term goals?" | Engagement; values alignment; |
| Availability |  |  |  |
| Education verification | All | "Let's talk education—what's the highest level you finished, and do you foresee returning to school?" | Job readiness; upskilling intent |
| Compensation expectations | All | "The role pays between [range]. Where do your salary expectations sit?" | Pay realism; negotiation stance |
| Employment history | ≥1 prior job | "Walk me through your recent call-center roles—volumes handled, key results, and why you moved on." | Experience depth; performance flags |
| Re-hire eligibility check | Former employees | "Have you worked for [Employer] before? If so, where and who was your supervisor?" | Prior standing; boomerang potential |
| Availability | All | "If selected, when could you start? Are you deep in any other interview processes?" | Speed-to-hire; offer risk |
| Data verification | All | "For our records, could you confirm the best phone, Viber, and an emergency contact?" | Contact accuracy; compliance |
| Needs assessment | Remote | "Do you have reliable internet and a laptop/PC at home for assessments?" | Tech readiness |
| Profiling | All | "Have you ever worked for [firm] before?" | Experience depth |
| Further procedure | All | [Explanation of further procedure] | Tech readiness |
| Wrap-up & referrals | All | "That's everything from my side—any questions for me? And do you know anyone else who might thrive here?" | Applicant curiosity; referral leads |

### Table B.2 (p. 57) — Interview performance scoring system

Cells found on the page: 3/3 (table_cells).

| Score | Label | Assessment | Applicant engagement | Outcome predictions |
|---|---|---|---|---|
| 3 | Good | Clear, concise communication; strong problem-solving and critical thinking; solid grasp of role and firm | Shows keen interest; asks relevant questions | High probability of accepting offer and high job show rates and performance |
| 2 | Medium | Adequate communication; basic problem-solving; satisfactory but improvable grasp of role and firm | Moderate interest; engages intermittently | Uncertain acceptance; average job show rates and performance |
| 1 | Poor | Incoherent or disorganised answers; weak problem-solving; little grasp of role or firm | Low interest; few or irrelevant questions | Low acceptance likelihood; high likelihood of low job show rates and performance |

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

*Notes:* Notes: Columns (1) - (3) display mean values of variables for the three treatments. "Source is referral" and "Source is digital ad" are binary variables equal to one if the applicant applied through a referral or a digital job advertisement, respectively. Columns (4) - (6) display p-values obtained using pairwise t-tests (variable "Initial engagement score") or proportion tests (all other variables).

### Table B.5 (p. 59) — Treatment effect on key recruiting outcomes among all applicants

Cells found on the page: 60/60 (table_cells).

**Panel Panel A:**

**Panel A:**
| Dependent variable: | Received job offer (1) | Received job offer (2) | Received job offer (3) | Started job (4) | Started job (5) | Started job (6) | Employed after one month (7) | Employed after one month (8) | Employed after one month (9) |
|---|---|---|---|---|---|---|---|---|---|
| AI Interviewer | 0.0104*** | 0.0101*** | 0.0101*** | 0.0106*** | 0.0102*** | 0.0102*** | 0.0091*** | 0.0088*** | 0.0088*** |
| AI Interviewer (SE) | (0.0028) | (0.0026) | (0.0037) | (0.0023) | (0.0023) | (0.0032) | (0.0022) | (0.0021) | (0.0031) |
| Mean DV Human Interviewer | 0.0870 | 0.0870 | 0.0870 | 0.0565 | 0.0571 | 0.0571 | 0.0498 | 0.0504 | 0.0504 |
| Controls and fixed effects | – | Yes | Yes | – | Yes | Yes | – | Yes | Yes |
| Clustering | App. | App. | Rec. | App. | App. | Rec. | App. | App. | Rec. |
| Observations | 53,660 | 52,367 | 52,367 | 53,660 | 52,367 | 52,367 | 53,660 | 52,367 | 52,367 |
| R2 | 0.0002 | 0.1683 | 0.1683 | 0.0004 | 0.1098 | 0.1098 | 0.0003 | 0.0984 | 0.0984 |

**Panel Panel B:**

**Panel B:**
| Dependent variable: | Employed after two months (1) | Employed after two months (2) | Employed after two months (3) | Employed after three months (4) | Employed after three months (5) | Employed after three months (6) | Employed after four months (7) | Employed after four months (8) | Employed after four months (9) |
|---|---|---|---|---|---|---|---|---|---|
| AI Interviewer | 0.0087*** | 0.0081*** | 0.0081*** | 0.0081*** | 0.0076*** | 0.0076*** | 0.0082*** | 0.0077*** | 0.0077*** |
| AI Interviewer (SE) | (0.0021) | (0.0021) | (0.0030) | (0.0021) | (0.0020) | (0.0028) | (0.0021) | (0.0020) | (0.0026) |
| Mean DV Human Interviewer | 0.0463 | 0.0469 | 0.0469 | 0.0442 | 0.0448 | 0.0448 | 0.0438 | 0.0444 | 0.0444 |
| Controls and fixed effects | – | Yes | Yes | – | Yes | Yes | – | Yes | Yes |
| Clustering | App. | App. | Rec. | App. | App. | Rec. | App. | App. | Rec. |
| Observations | 53,660 | 52,367 | 52,367 | 53,660 | 52,367 | 52,367 | 53,660 | 52,367 | 52,367 |
| R2 | 0.0003 | 0.0893 | 0.0893 | 0.0003 | 0.0843 | 0.0843 | 0.0003 | 0.0836 | 0.0836 |

*Notes:* Notes: The table shows OLS estimates analyzing the treatment effect of receiving an AI voice agent instead of a human recruiter in an interview on several recruitment outcome variables. Controls include an applicant's gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm's job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are either clustered at the applicant level (“App.“ in row “Clustering”) or recruiter level (“Rec”). Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.6 (p. 60) — Treatment effect on key recruiting outcomes among applicants who accepted an offer

Cells found on the page: 60/60 (table_cells).

**Panel Panel A:**

**Panel A:**
| Dependent variable: | Started job (4) | Started job (5) | Started job (6) | Employed after one month (7) | Employed after one month (8) | Employed after one month (9) |
|---|---|---|---|---|---|---|
| AI Interviewer | 0.0452*** | 0.0364** | 0.0364* | 0.0372** | 0.0351** | 0.0351* |
| AI Interviewer (SE) | (0.0158) | (0.0156) | (0.0219) | (0.0167) | (0.0166) | (0.0194) |
| Mean DV Human Interviewer | 0.6884 | 0.6962 | 0.6962 | 0.6060 | 0.6132 | 0.6132 |
| Controls and fixed effects | – | Yes | Yes | – | Yes | Yes |
| Clustering | App. | App. | Rec. | App. | App. | Rec. |
| Observations | 4,708 | 4,575 | 4,575 | 4,708 | 4,575 | 4,575 |
| R2 | 0.0018 | 0.0700 | 0.0700 | 0.0011 | 0.0611 | 0.0611 |

**Panel Panel B:**

**Panel B:**
| Dependent variable: | Employed after two months (1) | Employed after two months (2) | Employed after two months (3) | Employed after three months (4) | Employed after three months (5) | Employed after three months (6) | Employed after four months (7) | Employed after four months (8) | Employed after four months (9) |
|---|---|---|---|---|---|---|---|---|---|
| AI Interviewer | 0.0359** | 0.0326* | 0.0326 | 0.0325* | 0.0287* | 0.0287 | 0.0334* | 0.0297* | 0.0297* |
| AI Interviewer (SE) | (0.0170) | (0.0170) | (0.0201) | (0.0171) | (0.0171) | (0.0183) | (0.0171) | (0.0172) | (0.0172) |
| Mean DV Human Interviewer | 0.5634 | 0.5708 | 0.5708 | 0.5371 | 0.5443 | 0.5443 | 0.5326 | 0.5396 | 0.5396 |
| Controls and fixed effects | – | Yes | Yes | – | Yes | Yes | – | Yes | Yes |
| Clustering | App. | App. | Rec. | App. | App. | Rec. | App. | App. | Rec. |
| Observations | 4,708 | 4,575 | 4,575 | 4,708 | 4,575 | 4,575 | 4,708 | 4,575 | 4,575 |
| R2 | 0.0010 | 0.0525 | 0.0525 | 0.0008 | 0.0518 | 0.0518 | 0.0008 | 0.0522 | 0.0522 |

*Notes:* Notes: The table shows OLS estimates analyzing the treatment effect of receiving an AI voice agent instead of a human recruiter in an interview on several recruitment outcome variables. The sample is restricted to those applicants who accepted a job offer. Controls include an applicant's gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm's job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are either clustered at the applicant level (“App.“ in row “Clustering”) or recruiter level (“Rec”). Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.7 (p. 61) — Predicting job offer decisions with interview variables

Cells found on the page: 25/25 (table_cells).

| Dependent variable: Received job offer (within Human Interviewer condition) | (1) | (2) | (3) | (4) | (5) | (6) |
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

*Notes:* Notes: The table shows OLS estimates analyzing the predictive power of interview variables on job offer decisions in the Human Interviewer condition. The dependent variable is an indicator equal to one if an application leads to a job offer, and zero otherwise. "Interview score by recruiter" is the 1,2,3 score that recruiters assign to applicants' interview performance, with higher values indicating higher performance. "Sentiment of interview text assessment by recruiter" is a 1, 0, -1 coded variable indicating whether the sentiment of the text with which recruiters describe applicants' interview performance is positive, neutral or negative, respectively. In columns (2) and (4), we additionally include control variables, fixed effects, and applicants' test scores in the standardized language and analytical test. Controls include an applicant's gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm's job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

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

*Notes:* Notes: P-values are obtained from pairwise t-tests and adjusted for multiple hypothesis testing using the Bonferroni correction.

### Table B.9 (p. 62) — Information elicited during interviews and applicant outcomes

Cells found on the page: 50/50 (table_cells).

**Panel Panel A: Response deficits**

**Panel A: Response deficits**
| Dependent variable: | Received job offer (1) | Received job offer (2) | 30-day retention (3) | 30-day retention (4) |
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
| Dependent variable: | Received job offer (1) | Received job offer (2) | 30-day retention (3) | 30-day retention (4) |
|---|---|---|---|---|
| Unique information elements elicited | 0.0064 *** | 0.0064*** | 0.0040*** | 0.0040*** |
| Unique information elements elicited (SE) | (0.0002) | (0.0006) | (0.0002) | (0.0005) |
| Mean dependent variable | 0.1571 | 0.1571 | 0.0961 | 0.0961 |
| Pre-treatment controls | Yes | Yes | Yes | Yes |
| Fixed effects | Yes | Yes | Yes | Yes |
| Clustering | App. | Rec. | App. | Rec. |
| Observations | 23,396 | 23,396 | 23,396 | 23,396 |
| R2 | 0.1975 | 0.1975 | 0.1259 | 0.1259 |

*Notes:* Notes: The table shows OLS estimates predicting applicant outcomes with interview-process measures. Panel A includes the interview-average specificity deficit and substantive response deficit across applicant responses. Panel B includes the number of unique information elements elicited during the interviews. "Received job offer" is an indicator equal to one if an applicant received a job offer. "30-day retention" is an indicator equal to one if the applicant met the 30-day retention threshold. All columns include an applicant's gender, source of application, pre-treatment engagement score, and whether the applicant previously applied to any firm job posting, as well as week, recruiter, application site, and job posting fixed effects. Treatment is not included as a regressor. An observation is an application. Standard errors in parentheses are clustered at the applicant level in Columns (1) and (3), and at the recruiter level in Columns (2) and (4), in each panel. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.10 (p. 63) — Predicting job offer decisions of recruiters in the full sample

Cells found on the page: 31/31 (table_cells).

| Dependent variable: Job Offer Made | (1) | (2) |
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

*Notes:* Notes: The table shows OLS estimates predicting job offer decisions of recruiters using standardized test scores and interview scores. The dependent variable is a dummy equal to one if an application led to a job offer. Test scores are standardized. "AI Interviewer" is a dummy equal to one if the application was in the AI Interviewer condition, and zero if the application was in the Human Interviewer condition. Controls include an applicant's gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm's job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.11 (p. 64) — Heterogeneity in predicting job offer decisions of recruiters

Cells found on the page: 60/60 (table_cells).

| Dependent variable: Job Offer Made | Recruiters who consider interview ≤ test (survey) (1) | Recruiters who consider interview ≤ test (survey) (2) | Recruiters who consider interview > test (survey) (3) | Recruiters who consider interview > test (survey) (4) |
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

*Notes:* Notes: The table shows OLS estimates predicting job offer decisions of recruiters using standardized test scores and interview scores. The dependent variable is an indicator variable equal to one if an application led to a job offer. Test scores are standardized. "AI Interviewer" is an indicator variable equal to one if the application was in the AI Interviewer condition, and zero if the application was in the Human Interviewer condition. We split the sample by recruiters who state in the recruiter survey that interview scores are equally or less important than the test scores for offer decisions (columns (1)-(2)) and recruiters who state that interview scores are more important (columns (3)-(4)). Controls include an applicant's gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm's job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.12 (p. 65) — Categories of open-ended survey responses

Cells found on the page: 0/0 (empty).

| Category | Definition | Example response |
|---|---|---|
| Comfortable and positive experience | Applicant mentions that they had a comfortable and positive experience. | "Yes, thank you, I just want to say I really appreciated how welcoming and professional the interview felt. The questions were thoughtful, and it gave me a clear picture of the role and firm culture. It made me even more interested in being part of the team. Thanks again for the opportunity!" |
| Short uninformative response | Applicant gave a short answer, expressing that they have nothing to add. | "Nothing else." |
| Problems with audio or questions | Applicant mentions a problematic interview experience due to misunderstanding of answers, frequent interruptions, or imperfect audio quality. | "The line is getting cut a lot and I haven't answered the question yet but the interviewer is already asking another question." |
| Clear audio and instructions | Applicant mentions that instructions and speaker audio were clear. | "I love how AI speaks clearly and how he/she ask about specific questions that need to be clear." |
| Excitement to join firm | Applicant mentions their interest and excitement in joining the firm. | "It's great and i hope I can join the team" |
| Problems with AI voice agent | Applicant mentions problems with the AI voice agent, such as a lack of understanding of applicant input, clarity or emotional cues. | "AI is a useful tool for interviews and makes the process easier. However, it's different from talking to a real person. Sometimes, when I reply, the AI doesn't fully understand me, which can lead to misunderstandings. That makes communication a bit challenging at times." |
| Feeling nervous | Applicant mentions that they were nervous for their first job interview. | "It's good, I didn't really give my best answers to the interview since I was nervous because its my first time interview but for first timer it was good." |
| Feeling unfairly judged | Applicant feels or expresses concern about being unfairly judged by the interviewer | "Aside of not having a bpo experiences, there were questions that I felt and think may impact my application. I just hope my application be considered nor not discriminate of how I speak in English" |
| Prefer human interviewer | Applicant prefers to be interviewed by a human interviewer. | "Sometimes, you would need to have human interaction on these types of interviews." |
| Discussed follow-up | Applicant discusses follow-up procedures. | "From the day i passed my final interview until now i didnt received any notification from you." |
| Other | Applicant responses that could not be classified into the other categories. | "What can you advice of the people got hired in BPO" |

### Table B.13 (p. 66) — Timing of survey invitation balance tests

Cells found on the page: 23/23 (table_cells).

| Variable | Survey fielded Post interview (1) | Survey fielded Post recruitment (2) | H0: (1) = (2) p-value (3) |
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

### Table B.14 (p. 66) — Predicting applicants' interviewer choices

Cells found on the page: 9/9 (table_cells).

| Dependent variable: Choice of Interviewer (AI = 1) | (1) | (2) |
|---|---|---|
| Perceived impact of AI on applicant (direction) | 0.058 | 0.108 ** |
| Perceived impact of AI on applicant (direction) (SE) | (0.040) | (0.043) |
| Controls and fixed effects | – | Yes |
| Observations | 186 | 177 |
| R2 | 0.011 | 0.241 |

*Notes:* Notes: The table shows OLS estimates predicting applicants' interviewer choices in the Choice of interviewer treatment using their survey responses. The outcome variable is an indicator variable equal to one if an applicant chose the AI interviewer and zero otherwise. Higher values of "Perceived impact of AI on applicant" indicate a more positive impact of AI on applicants themselves. Controls include an applicant's gender, source of application, and pre-treatment engagement score. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an applicant. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.15 (p. 67) — Differences in test scores depending on applicants' choice of interviewer

Cells found on the page: 21/21 (table_cells).

| Dependent variable: | Language test score (1-6) (1) | Language test score (1-6) (2) | Analytical test score (0-100) (3) | Analytical test score (0-100) (4) |
|---|---|---|---|---|
| Has chosen AI | -0.227*** | -0.170*** | -2.228*** | -1.665** |
| Has chosen AI (SE) | (0.040) | (0.044) | (0.689) | (0.775) |
| Mean DV when human is chosen | 3.37 | 3.37 | 49.77 | 49.82 |
| Controls and fixed effects | – | Yes | – | Yes |
| Observations | 3,377 | 3,318 | 3,435 | 3,374 |
| R2 | 0.009 | 0.046 | 0.003 | 0.036 |

*Notes:* Notes: The table shows OLS estimates predicting applicants' test scores using their interviewer choice. "Has chosen AI" is an indicator variable equal to one if an applicant in the Choice of Interviewer condition chose the AI voice agent and zero if they chose the human interviewer. Controls include an applicant's gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm's job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.16 (p. 68) — Differences in test scores when applicants choose instead of being assigned either the human or AI interviewer

Cells found on the page: 42/42 (table_cells).

**Panel Panel A: Choice of AI versus assigned AI interviewer**

**Panel A: Choice of AI versus assigned AI interviewer**
| Dependent variable: | Language test score (1-6) (1) | Language test score (1-6) (2) | Analytical test score (0-100) (3) | Analytical test score (0-100) (4) |
|---|---|---|---|---|
| Has chosen AI | -0.040* | -0.005 | -1.179*** | -0.686* |
| Has chosen AI (SE) | (0.022) | (0.022) | (0.374) | (0.376) |
| Mean DV in assigned AI | 3.18 | 3.18 | 48.72 | 48.62 |
| Controls and fixed effects | – | Yes | – | Yes |
| Observations | 13,857 | 13,601 | 14,120 | 13,861 |
| R2 | 0.000 | 0.033 | 0.001 | 0.025 |

**Panel Panel B: Choice of human versus assigned human interviewer**

**Panel B: Choice of human versus assigned human interviewer**
| Dependent variable: | Language test score (1-6) (1) | Language test score (1-6) (2) | Analytical test score (0-100) (3) | Analytical test score (0-100) (4) |
|---|---|---|---|---|
| Has chosen human | 0.099 ** | 0.036 | 0.598 | -0.091 |
| Has chosen human (SE) | (0.039) | (0.040) | (0.683) | (0.713) |
| Mean DV in assigned human | 3.27 | 3.26 | 49.17 | 49.11 |
| Controls and fixed effects | – | Yes | – | Yes |
| Observations | 3,672 | 3,583 | 3,740 | 3,649 |
| R2 | 0.002 | 0.059 | 0.000 | 0.044 |

*Notes:* Notes: The table shows OLS estimates predicting applicants' test scores using their interviewer choice. In Panel A, "Has chosen AI" is an indicator variable equal to one if an application was in the Choice of Interviewer condition and the applicant chose the AI voice agent and zero if the application was in the AI interviewer condition instead, where applicants were interviewed by the AI voice agent without a choice. In Panel B, "Has chosen human" is an indicator variable equal to one if an application was in the Choice of Interviewer condition and the applicant chose the human interviewer and zero if the application was in the Human interviewer condition instead, where applicants were interviewed by a human recruiter without a choice. Controls include an applicant's gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm's job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.17 (p. 69) — Treatment differences on transcript data

Cells found on the page: 11/11 (table_cells).

| Dependent variable: Interview is comprehensive | (1) | (2) |
|---|---|---|
| Direct AI Interview | 0.0299*** | 0.0482*** |
| Direct AI Interview (SE) | (0.0116) | (0.0099) |
| Mean DV in Human Interviewer | 0.3879 | 0.3880 |
| Controls and fixed effects | – | Yes |
| Observations | 29,221 | 28,785 |
| R2 | 0.0002 | 0.2086 |

*Notes:* Notes: The table shows OLS estimates analyzing treatment differences between receiving an AI voice agent instead of a human recruiter in an interview on the type of interview. The dependent variable is an indicator variable equal to one if the interview is classified as Comprehensive interview and zero otherwise. Comprehensive interview means it opens and closes organically and covers at least eight canonical topics. Controls include an applicant's gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm's job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table D.1 (p. 86) — Transcript type classification

Cells found on the page: 6/6 (table_cells).

| Category | Definition | Duration | Topic Coverage |
|---|---|---|---|
| Comprehensive Interview | Interview has a natural opening and closure, a high-quality engagement, and contains ≥ eight expected topics. | Average | High ( ≥ 8) |
| AI Aversion | The candidate explicitly expresses an unwillingness to continue speaking with an AI recruiter. | Short | Low |
| Early Screen-Out | Interview ends early because the candidate is immediately disqualified based on a non-negotiable requirement related to the job (e.g., location). | Short | Very Low (0–2) |
| Midway Screen-Out | Interview ends after some initial engagement due to a mismatch discovered during the conversation (e.g., conflicting school plans). | Medium | Moderate (3–7) |
| Late Screen-Out | Interview proceeds nearly to completion but the candidate fails a final, critical criterion (e.g., rehire status). | Long | High (8+) |
| Telephony Failure | Interview ends due to issues with cellular network, signal loss, or VOIP instability. | Varies | Varies |
| AI System Failure | LLM/voice agent stalls, crashes, or fails to respond in the interview. | Varies | Varies |
| Disengaged Interaction | Applicant is disinterested, unresponsive, and/or distracted during the interview, and the interview has poor continuity. | Varies | Low-Moderate ( < 8) |
| Candidate Unavailability | Applicant states they are unable to talk, and the interview ends for this reason. | Short | Very Low (0–2) |
| Others | Interview type that does not fit in any other category. | Varies | Varies |

### Table E.1 (p. 90) — Association of review experience with job offer rate among recruiters

Cells found on the page: 15/15 (table_cells).

| Dependent variable: Average job offer rate (%) | (1) | (2) |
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

*Notes:* Notes: The table shows OLS estimates. The dependent variable is a recruiter's job offer rate (0-1), i.e., the sum of offers a recruiter gave to applicants during the experiment divided by the total sum of applications evaluated by the recruiter. "Number of applications assigned to recruiter" is the total number of applications a recruiter received per treatment as part of the experiment. In column (1), we pool both AI interviewer and Human interviewer conditions. In column (2), we add an indicator variable indicating treatment status. An observation is a recruiter-treatment unit. Standard errors in parentheses are clustered at the recruiter level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Figure 1 (p. 19) — Treatment effect on key recruiting outcomes in the unconditional sample

Notes: The figure displays the recruiting outcomes of applicants. Each panel displays the fraction of applicants who realize the specific outcome. Fractions are displayed separately for the Human Interviewer condition, in which applicants are interviewed by a human, and for the AI Interviewer condition, in which applicants are interviewed by an AI voice agent. Bars indicate 95% confidence intervals; p-values are calculated from a two-sample proportion test.

| label | value |
|---|---|
| Panel A: Offers made | p < 0.001 |
| Panel B: Job started | p < 0.001 |
| Panel C: 30-day retention met | p < 0.001 |
| Panel D: 60-day retention met | p < 0.001 |
| Panel E: 90-day retention met | p < 0.001 |
| Panel F: 120-day retention met | p < 0.001 |

Numbers found on the page: 6/6.

### Figure 2 (p. 24) — Recruiter behavior with respect to standardization

Notes: The figure displays the distribution of several recruiter variables inferred from transcript data. "Topic coverage" denotes the percentage share of the 14 guideline topics that are covered during an interview. "Following topic order" is defined as the Kendall's τ correlation between the actual and guideline topic sequences. "Following guideline questions" denotes the similarity between the questions asked and the guideline questions. Distributions are displayed separately for the Human Interviewer condition, in which applicants are interviewed by a human, and for the AI Interviewer condition, in which applicants are interviewed by an AI voice agent. The dashed lines display mean values.

### Figure 3 (p. 27) — Recruiter behavior with respect to adaptiveness

Notes: The figure compares interviewer behavior in the AI Interviewer and Human Interviewer conditions. In Panels A and B, the unit of observation is an initial applicant response to a topic-opening question. The outcome is an indicator equal to one if the interviewer responded with a follow-up question rather than opening a new topic. Panel A splits applicant responses based on whether they exhibit a specificity deficit, defined as insufficient detail. Panel B splits responses based on whether they exhibit a substantive deficit, defined as insufficient engagement with the question's topic. In Panel C, the unit of observation is an interview. The panel reports the mean number of unique information elements elicited per interview, first considering only applicant responses to topic-opening questions, then including information elicited through adaptive follow-up questions. Error bars show 95% confidence intervals. In Panels A and B, standard errors are clustered at the interview level.

| label | value |
|---|---|
| Panel A: No specificity deficit | p < 0.001 |
| Panel A: Specificity deficit | p < 0.001 |
| Panel B: No substantive deficit | p < 0.001 |
| Panel B: Substantive deficit | p = 0.692 |
| Panel C: Topic-opening question only | p < 0.001 |
| Panel C: Topic-opening and follow-up questions | p < 0.001 |

Numbers found on the page: 6/6.

### Figure 4 (p. 30) — Transcript communication signals analysis

Notes: Panel A displays the coefficients of an OLS regression of job offer decisions on the displayed variables measuring the communication signals of applicants (all standardized) in the Human Interviewer condition. Error bars indicate the 95% confidence interval, obtained using standard errors clustered at the applicant level. For details on the variables, see Appendix Table D.3. Panel B displays the distribution of the variables split by treatment using box plots. Each box represents the interquartile range (25th-75th percentiles), with the horizontal line indicating the median. Whiskers extend to 1.5 times the interquartile range, and dots represent means. Stars indicate statistically significant differences in means between the two treatments (* p < 0.1, ** p < 0.05, *** p < 0.01), based on two-sided t-tests with Bonferroni correction.

### Figure A.1 (p. 47) — Recruitment process



### Figure A.2 (p. 47) — Distribution of applications by recruitment center location



### Figure A.3 (p. 48) — Treatment effect on key recruiting outcomes in the conditional sample

Notes: The figure displays the recruiting outcomes of applicants conditional on their acceptance of a job offer. Each panel displays the fraction of applicants who realize the specific outcome. Fractions are displayed separately for the Human Interviewer condition, in which applicants are interviewed by a human, and for the AI Interviewer condition, in which applicants are interviewed by an AI voice agent. Bars indicate 95% confidence intervals; p-values are calculated from a two-sample proportion test.

| label | value |
|---|---|
| Panel B: Job started | p = 0.0033 |
| Panel C: 30-day retention met | p = 0.025 |
| Panel D: 60-day retention met | p = 0.034 |
| Panel E: 90-day retention met | p = 0.057 |
| Panel F: 120-day retention met | p = 0.05 |

Numbers found on the page: 5/5.

### Figure A.4 (p. 49) — Distribution of interviewers' language averaged per interviewer across interviews

Notes: This figure shows the distribution of interviewer-level averages of three measures of interviewer language behavior. Each panel plots one variable at the recruiter level: (A) unique topic coverage, (B) topic order correlation, and (C) topic–question similarity. Each dot corresponds to a single human recruiter, with the size of the dot proportional to the number of interviews conducted by that recruiter in the Human Interviewer condition. The box plots summarize the distribution across recruiters: the box spans the interquartile range (25th to 75th percentile), the horizontal line indicates the median, and whiskers extend to 1.5 times the interquartile range. Dashed horizontal lines show the mean of the corresponding variable at the interview level in each treatment group. For definitions and construction of the variables, see Appendix Section D.2.

### Figure A.5 (p. 50) — The distribution of hiring-relevant information pieces per treatment and question type



### Figure A.6 (p. 51) — Distribution of follow-up question rates averaged per interviewer across interviews

Notes: This figure shows the distribution of recruiter-level averages of the rate of follow-up questions after applicants' initial responses to guideline questions. Each panel plots one measure at the recruiter level: (A) no specificity deficit, (B) specificity deficit, (C) no substantive deficit, and (D) substantive deficit. Each dot corresponds to a single human recruiter, with dot size proportional to the number of eligible interviews conducted by that recruiter in the Human Interviewer condition. The box plots summarize the distribution across recruiters: the box spans the interquartile range (25th to 75th percentile), the horizontal line indicates the median, and whiskers extend to 1.5 times the interquartile range. Dashed horizontal lines show the mean follow-up rate at the response level in each treatment group, separately for each condition. For definitions and construction of the variables, see Section 4.3.

### Figure A.7 (p. 52) — Transcript variables per treatment

Notes: The figure displays the fraction of interview transcripts that fall in each of a number of interview types. Appendix Table D.1 provides the details about each interview type's definition.

### Figure A.8 (p. 52) — Distribution of interview scores across treatments

Notes: The figure displays the distribution of the interview score with which recruiters assess each interview. The score is 1-poor, 2-medium, 3-good. For details on the scoring, see Appendix Table B.2. Panel A displays the full sample results. Panel B displays the Walk-in mode subsample, in which applicants approached the firm at one of the firm's recruitment centers. Panel C displays the Remote mode subsample, in which applicants approached the firm online.

### Figure A.9 (p. 53) — Average offer rate of recruiters across treatments

Notes: The unit of observation is a recruiter. Dot size indicates the total number of interviews assigned to each recruiter for review.

### Figure A.10 (p. 54) — Choices of interviewer in the Choice of interviewer condition over time

Notes: The figure displays applicants' interviewer choice in the Choice of interviewer condition over the course of the experiment. In the condition, applicants were given the choice between a human interviewer and the AI voice agent after being invited to the job interview. The experiment ran from March 7 to June 7, 2025. In the Walk-in mode (Panel A), applicants approached the firm at one of the firm's recruitment centers. In the Remote mode (Panel B), they approached the firm online.

### Figure A.11 (p. 55) — Distribution of standardized test scores depending on applicants' choice of interviewer

Notes: The figure displays the distribution of test score results of applicants, split by their interviewer choice in the Choice of interviewer condition. Panel A displays the results from the language test, which assesses applicants' writing and reading capabilities in English. Scores are based on the CEFR framework (A1 to C2). Panel B displays the results from the analytical test, which assesses in three parts applicants' attention to detail, verbal reasoning, and numerical ability. Scores are aggregated from each of the three parts and range from 0 to 100.

### Numbers stated in the text

- p. 5 ✓ “We conducted our natural field experiment in partnership with a recruitment firm2 involving 70,884 applications for entry-level customer service jobs” — Sample size.
- p. 5 ✓ “We find that applicants in the Human Interviewer condition receive a job offer in 8.70% of cases, compared with 9.73% in the AI Interviewer condition – a 12% higher likelihood of receiving a job offer.” — Offer rates.
- p. 5 ✓ “Among all applicants randomized into either treatment, applicants in the AI Interviewer condition also have an 18% higher likelihood of starting their job (p < 0.001) and an 18% higher likelihood of having an employment spell lasting at least 2PSG Global Solutions” — Job starts and retention.
- p. 6 ✓ “These positive effects persist at longer horizons: applicants are 19% more likely to be employed after two months, 18% after three months, and 19% after four months.” — Longer-horizon retention.
- p. 6 ✓ “Conditional on accepting an offer, applicants in the AI Interviewer condition have a 7% higher likelihood of starting their job (p = 0.003) and a 6% higher likelihood of still being employed after one month (p = 0.025), showing that the increases in retention are not solely driven by offer-stage selection.” — Conditional job starts and retention.
- p. 6 ✓ “In addition, 96% of recruiters state in our recruiter survey that they consider interview performance at least as important as test scores in their offer decisions.” — Recruiter survey result.
- p. 7 ✓ “A total of 131 recruiters evaluated applicants, with a core group of 43 handling most of them.” — Number of recruiters.
- p. 7 ✓ “In the Choice of interviewer condition, 78% choose the AI voice agent.” — Applicant choice.
- p. 9 ✓ “The jobs for which our firm recruits pay between Php 16,000 and Php 25,000 per month ( ≈ $280 to $435).” — Job pay range.
- p. 9 ✓ “As reference, at the time of the experiment, the minimum wage in the Philippines ranged from $125 to $260 per month, depending on the region.” — Minimum wage.
- p. 9 ✓ “The customer service industry in the Philippines is a major sector, estimated to employ more than 1.5 million workers (Hernandez, 2024).” — Industry size.
- p. 9 ✓ “Estimates from the US suggest that up to 60% of call center workers leave each year (Buesing et al., 2020), and similar numbers have been suggested for the Philippines (Sallaz, 2019).” — Attrition rate.
- p. 12 ✓ “In the Walk-in mode, interviews take place in person, while in the Remote mode, the interview takes place remotely by telephone. A full-length interview takes between 10 and 20 minutes.” — Interview duration.
- p. 12 ✓ “There is a maximum of 14 topics that can be covered in each interview (see Appendix Table B.1 for details), and questions are a mix of verification and open-ended questions.” — Interview structure.
- p. 14 ✓ “In our setting, more than 30% of all involuntary separations are due to failed performance reviews according to the company’s records.” — Reason for involuntary separations.
- p. 16 ✓ “Our full sample consists of 70,884 applications that the firm received from March 7 to June 7, 2025.” — Sample size and period.
- p. 16 ✓ “In total, 17,621 applications are in the Walk-in mode and 53,263 in the Remote mode.” — Applications by mode.
- p. 16 ✓ “Applications were received for 48 different job postings and 41 different client accounts, which operate in technology, insurance, telecommunications, retail, finance, healthcare, and transportation (see Appendix Table B.3 for the full breakdown).” — Job postings and accounts.
- p. 16 ✓ “Applications were processed by 26 different application sites in 19 cities.” — Application sites.
- p. 16 ✓ “Of the 70,884 applications, 67,056 were found to be eligible and were therefore randomized to one of the three treatment conditions described above.” — Eligible applications.
- p. 16 ✓ “In total, 40,103 applications (59.81%) were randomized into the AI Interviewer condition (10,421 in Walk-in, 29,682 in Remote), 13,557 applications (20.22%) were randomized into the Human Interviewer condition (3,478 in Walk-in, 10,079 in Remote), and 13,396 (19.98%) into the Choice of Interviewer condition (3,469 in Walk-in, 9,927 in Remote).” — Randomization breakdown.
- p. 16 ✓ “In total, 6,319 applications received job offers, and 4,294 successfully started their job and passed the training so that we can match their applications with employee data.” — Offers and starts.
- p. 17 ✓ “Of all applications, 64,556 were submitted by unique individuals, which means that 5,341 applicants submitted more than one application during the experiment.” — Unique applicants.
- p. 17 ✓ “In total, 58% of applicants learn about the job through digital job postings, 19% of applications are submitted through referrals, and the rest through other sources such as word of mouth.” — Application sources.
- p. 17 ✓ “In total, 60% of applicants were female. Most applicants were between 20 and 30 years old and had some prior experience in customer service jobs.” — Demographics.
- p. 17 ✓ “The long version took about 10 minutes and contained a total of 23 questions within the five blocks.” — Survey length.
- p. 17 ✓ “Applicants were compensated with $2 for answering all questions in the survey, a payment that implies an hourly wage six times higher than the minimum wage.” — Survey compensation.
- p. 17 ✓ “The survey was sent to 19,200 applicants, of whom 2,764 completed it. This implies a completion rate of 14%.” — Survey completion rate.
- p. 17 ✓ “Our sample of applications was assessed by a total of 131 recruiters.” — Recruiter sample.
- p. 17 ✓ “On average, each recruiter had 512 applicants assigned to them throughout the experiment (Median = 121, SD = 1,153).” — Applicants per recruiter.
- p. 17 ✓ “A core team of 43 recruiters was assigned 90% of all applications.” — Recruiter concentration.
- p. 17 ✓ “The survey was completed by 173 recruiters. Of these, 133 evaluated AI-led interviews and 98 evaluated applicants who participated in the experiment.” — Recruiter survey respondents.
- p. 17 ✓ “These 98 recruiters evaluated 82% of the applicants in our experiment.” — Applicants evaluated by surveyed recruiters.
- p. 18 ✓ “For offer rates, 36% of recruiters expected applicants to receive lower rates under AI, 49% expected equal rates, and 15% expected higher rates.” — Recruiter expectations of AI offer rates.
- p. 18 ✓ “For retention, 48% expected workers hired through AI to have lower retention, 39% expected equal retention, and 13% expected higher retention.” — Recruiter expectations of retention.
- p. 18 ✓ “Moreover, 61% expected AI-led interviews to be of lower quality.” — Expected interview quality.
- p. 18 ✓ “The likelihood of receiving a job offer is 8.70% in the Human Interviewer condition (1,179 out of 13,557 applicants) and 9.73% in the AI Interviewer condition (3,904 out of 40,103 applicants).” — Likelihood of receiving offer.
- p. 18 ✓ “Thus, applicants interviewed by the AI voice agent have a 1.03 percentage point, or 12%, higher likelihood of receiving a job offer ( p < 0.001, two-sample proportion test).” — Treatment effect on job offer.
- p. 18 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job (p < 0.001, two-sample proportion test).” — Job starts difference.
- p. 18 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” — Employment after one month.
- p. 19 ✓ “Applicants interviewed by the AI voice agent therefore have an 18% higher unconditional retention rate, corresponding to 0.91 percentage points ( p < 0.001, two-sample proportion test).” — Increase in unconditional retention.
- p. 19 ✓ “In total, 8.14% of applicants in Human Interviewer accept a job offer (1,104), while this fraction is 8.99% in the AI Interviewer treatment (3,604).” — Job offer acceptance.
- p. 19 ✓ “Among applicants who accepted an offer, 68.84% in Human Interviewer and 73.36% in AI Interviewer successfully start their job.” — Successful job starts conditional on offer.
- p. 19 ✓ “After one month, 60.60% and 64.32%, respectively, are still employed.” — Conditional employment after one month.
- p. 20 ✓ “...after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed (p = 0.034); after three months, these numbers are 53.71% and 56.96% ( p = 0.057); and after four months, they are 53.26% and 56.60% ( p = 0.050).” — Longer-term conditional employment.
- p. 20 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” — Voluntary separation rates.
- p. 20 ✓ “The corresponding involuntary separation rates are 41.75% and 41.19%, respectively.” — Involuntary separation rates.
- p. 22 ✓ “When asked about the importance of interview performance relative to test scores in determining offers, 33% of recruiters say interview performance is more important, 63% say they are equally important, and only 4% consider test scores more important.” — Recruiter opinions on interview importance.
- p. 23 ✓ “Each increase in interview score is associated with a 25 percentage-point increase in offer likelihood.” — Interview score predictiveness.
- p. 23 ✓ “Conditional on test score performance and our other controls and fixed effects, the increase remains highly significant at 15 percentage points.” — Interview score conditional predictiveness.
- p. 23 ✓ “Starting with Panels A and D, which display the percentage of topics covered , we find that an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference ( p < 0.001, two-sample t-test).” — Topic coverage difference.
- p. 23 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer (p < 0.001, two-sample t-test).” — Topic order correlation.
- p. 23 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer, again a significant difference (p < 0.001, two-sample t-test).” — Question similarity difference.
- p. 24 ✓ “For instance, some recruiters cover on average 60% of topics in their interviews, while others cover less than 40%.” — Interview topic coverage heterogeneity.
- p. 24 ✓ “Importantly, when comparing the distribution of recruiter averages with the average of the AI voice agent, we find that the latter achieves a higher similarity to the guideline topic order and questions than 83% and 100% of human recruiters, respectively.” — AI vs human recruiter metrics.
- p. 24 ✓ “For the percentage of topic coverage, the AI voice agent achieves higher scores than 61% of human recruiters.” — AI topic coverage vs humans.
- p. 24 ✓ “For comparison, the 25% of human recruiters scoring highest within the respective variable score on average a topic coverage of 61%, a similarity with the guideline topic order and questions of 0.61 and 0.49, respectively.” — Top quartile human recruiters.
- p. 24 ✓ “Using Gemini 2.5 Flash, we identify moves from the transcript data and record their sequential position within the interview. This produces a dataset containing 747,696 conversational moves.” — Conversational moves dataset.
- p. 27 ✓ “Among all interviewer question types from the AI voice agent, 76.53% are Topic-opening questions, and 22.95% are Adaptive follow-up questions.” — AI question types.
- p. 27 ✓ “Among human interviewers, these shares are 62.35% and 34.03%, respectively.” — Human question types.
- p. 27 ✓ “The remaining 0.52% of conversational moves by the AI voice agent and 3.62% of moves by human interviewers are off-topic.” — Off-topic conversational moves.
- p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview; including Adaptive follow-up questions increases this number to 10.06.” — Human info elements elicited.
- p. 27 ✓ “In AI Interviewer, the corresponding numbers are 13.02 and 14.67.” — AI info elements elicited.
- p. 28 ✓ “Comparing the AI voice agent with human recruiters, we find that only 5% (8%) of human recruiters follow up less often than the AI agent after responses with no specificity (substantive) deficit.” — Follow-up rate comparisons.
- p. 28 ✓ “By contrast, after responses with a specificity (substantive) deficit, the AI agent follows up more often than 18% (51%) of human recruiters.” — Follow-up rate comparisons for deficits.
- p. 29 ✓ “For a total of 15,303 applications (88% of all applications in Walk-in), we observe the interview score (1,2,3) with which a recruiter rated an applicant’s interview performance.” — Interview score observations.
- p. 30 ✓ “For a subset of 10,779 applications, we also observe their justification for the score in an open-ended text format.” — Text justification sample.
- p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference ( p < 0.001, two-sample t-test).” — Average interview scores.
- p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” — Positive sentiment in text assessment.
- p. 31 ✓ “In contrast, the fraction of justifications that have negative sentiment is 28% in the former and 38% in the latter.” — Negative sentiment in text assessment.
- p. 31 ✓ “At the same time, the fraction of neutral sentiment justifications is roughly similar across conditions ( AI Interviewer: 41%; Human Interviewer: 38%).” — Neutral sentiment in text assessment.
- p. 31 ✓ “Specifically, a one standard deviation increase in interview score is associated with an 8.9 percentage point higher likelihood of offer, keeping performance in language and analytical tests constant, controlling for baseline characteristics and including fixed effects.” — Marginal effect of interview score.
- p. 31 ✓ “In contrast, a one standard deviation increase in the language and analytical score is associated with an increase of 10.8 and 3.5 percentage points, respectively.” — Marginal effect of language and analytical scores.
- p. 33 ✓ “We focus on recruiters who were assigned to review at least 25 applications in Human Interviewer and at least 25 applications in AI Interviewer. This leaves us with 61 recruiters out of 131 in the full sample.” — Recruiter sample for heterogeneity.
- p. 33 ✓ “In terms of aggregate offer behavior, we find that 69% of recruiters have a higher average offer rate when reviewing interviews conducted by the AI voice agent relative to reviewing human interviews, while 31% of recruiters have the reverse.” — Offer behavior breakdown among recruiters.
- p. 34 ✓ “In total, of the 6,319 job offers made, applicants accepted 5,854, implying a 92.64% acceptance rate.” — Total offer acceptance rate.
- p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%.” — Acceptance rates by treatment.
- p. 34 ✓ “In the Choice of interviewer condition, 92.73% of applicants who chose the human interviewer accepted an offer, compared to 92.57% of those who chose the AI interviewer.” — Acceptance rates by chosen interviewer.
- p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” — Net promoter score by treatment.
- p. 35 ✓ “In total, 9.60% of applicants in the Human Interviewer and AI Interviewer conditions provided a response.” — Open-ended feedback response rate.
- p. 35 ✓ “We find that of those applicants who provide a response, in AI Interviewer 71% of the responses have a positive, 14% a negative, and the remaining 14% a neutral sentiment.” — AI interviewer feedback sentiment.
- p. 35 ✓ “In contrast, in the Human Interviewer condition, 52%, 30%, and 19% of responses exhibit positive, negative, and neutral sentiment, respectively.” — Human interviewer feedback sentiment.
- p. 36 ✓ “In total, 45% of responses in AI Interviewer and 19% in Human Interviewer mention a comfortable and positive interview experience.” — Mentions of positive experience.
- p. 36 ✓ “In total, 10% (13% ) of responses in AI Interviewer (Human Interviewer) mention problems with the audio, questions in general, or the AI voice agent specifically.” — Mentions of interview problems.
- p. 36 ✓ “In the Walk-in mode, out of the 3,469 applicants that were randomized into the Choice of Interviewer treatment, 3,420 (98.59%) made a choice between the human recruiter and the AI voice agent.” — Walk-in choice rate.
- p. 36 ✓ “Of those, 2,370 (69.30%) chose the AI voice agent as interviewer.” — Walk-in AI preference.
- p. 36 ✓ “In the Remote mode, out of the 9,927 applicants that were randomized into the Choice of Interviewer treatment, 9,659 (97.30%) made a choice between the human interviewer and the AI voice agent.” — Remote choice rate.
- p. 36 ✓ “Of those making a choice, 7,885 (81.63%) chose the AI voice agent as the interviewer.” — Remote AI preference.
- p. 36 ✓ “Aggregating across modes, we have that 78.41% of applicants choose the AI voice agent.” — Total AI preference.
- p. 37 ✓ “Among all survey respondents, 48% believe that AI will have a major impact on themselves personally, 34% believe that the impact is minor, and 18% believe that AI will have no impact.” — Expected personal impact of AI.
- p. 37 ✓ “A total of 47% of the survey respondents think that the impact of AI on them in the workplace will be positive, 34% think that the positive and negative impact will be roughly balanced, and only 19% think AI will have a negative impact on them.” — Sentiment of expected AI impact.
- p. 37 ✓ “We asked the same questions in the recruiter survey and found that 68% of recruiters believe AI will have a significant personal impact, whereas only 12% believe the impact will be generally positive.” — Recruiter expected AI impact.
- p. 37 ✓ “Importantly, for those survey takers in the Choice of Interviewer condition, among those believing in a positive impact, 77% choose the AI voice agent, among those believing in a balanced impact, 72% choose the AI voice agent, and among those believing in a negative impact, 65% choose the AI voice agent.” — Interviewer choice by AI attitude.
- p. 37 ✓ “Applicants who selected the AI voice agent scored an average of 3.14 (out of 6) on the language test and 47.54 (out of 100) on the analytical test.” — AI chooser test scores.
- p. 37 ✓ “In contrast, applicants who chose the human interviewer obtained higher test scores of 3.37 and 49.77 on the language and analytical tests, respectively.” — Human chooser test scores.
- p. 83 ✓ “In total, 42% of interviews conducted by the AI voice agent and 39% of interviews conducted by a human recruiter are classified in this way.” — Comprehensive interviews.
- p. 83 ✓ “In total, 7% of AI and 25% of human interviews are Screen-outs, in which the interview is ended by the recruiter because the applicant does not meet certain requirements.” — Screen-out rates.
- p. 83 ✓ “Instances of Disengaged interactions, where applicants are unresponsive, distracted, or disinterested, account for 12% and 9% of interviews, respectively, whereas instances of applicants being unavailable account for 14% and 9% of interviews.” — Disengaged and unavailable rates.
- p. 83 ✓ “In 7% of AI-led interviews, the interview is aborted due to a technical failure of the AI voice agent, and in 5% of interviews, the applicant explicitly expresses the unwillingness to continue speaking with the AI voice agent.” — AI specific failure and aversion rates.
- p. 88 ✓ “regressing offer rates on the total number reveals that, on average, reviewing 10 additional interviews is associated with a -0.06 percentage point lower offer rate.” — Association of reviews with offer rate.

## c. The estimates mapped to the estimands

### est_offer_unc — In Job application and hiring process, AI Interviewer versus Human Interviewer on Received job offer, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_offer_unc_text | main | text | Raw difference in job offer rates | 13557 | 8.7 |  | 40103 | 9.73 |  | 53660 | 1.03 | 1.03 | mean_difference | percentage points |  |  |  | < 0.001 |  |  | p. 18 ✓ “Thus, applicants interviewed by the AI voice agent have a 1.03 percentage point, or 12%, higher likelihood of receiving a job offer ( p < 0.001, two-sample proportion test).” |  |
| est_offer_unc_tab1 | robustness | Table B.5, panel Panel A, col (1), row AI Interviewer | OLS without controls, applicant-level clustering |  | 0.087 |  |  |  |  | 53660 | 0.0104*** | 0.0104 | mean_difference | share | 0.0028 |  |  |  |  | Applicant | p. 59 ✗ “0.0104***” |  |
| est_offer_unc_tab2 | robustness | Table B.5, panel Panel A, col (2), row AI Interviewer | OLS with controls and FE, applicant-level clustering |  | 0.087 |  |  |  |  | 52367 | 0.0101*** | 0.0101 | mean_difference | share | 0.0026 |  |  |  |  | Applicant | p. 59 ✗ “0.0101***” |  |
| est_offer_unc_tab3 | robustness | Table B.5, panel Panel A, col (3), row AI Interviewer | OLS with controls and FE, recruiter-level clustering |  | 0.087 |  |  |  |  | 52367 | 0.0101*** | 0.0101 | mean_difference | share | 0.0037 |  |  |  |  | Recruiter | p. 59 ✗ “0.0101***” |  |

*Why est_offer_unc_text is the main estimate:* The text leads with the raw difference in probability of receiving an offer, which is the primary finding of the paper.

### est_start_unc — In Job application and hiring process, AI Interviewer versus Human Interviewer on Started job, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_start_unc_text | main | text | Raw difference in job starts expressed as percent increase |  |  |  |  |  |  |  | 18 | 18 | percent_change | percent |  |  |  | < 0.001 |  |  | p. 5 ✓ “Among all applicants randomized into either treatment, applicants in the AI Interviewer condition also have an 18% higher likelihood of starting their job (p < 0.001)” |  |
| est_start_unc_tab4 | robustness | Table B.5, panel Panel A, col (4), row AI Interviewer | OLS without controls, applicant-level clustering |  | 0.0565 |  |  |  |  | 53660 | 0.0106*** | 0.0106 | mean_difference | share | 0.0023 |  |  |  |  | Applicant | p. 59 ✗ “0.0106***” |  |
| est_start_unc_tab5 | robustness | Table B.5, panel Panel A, col (5), row AI Interviewer | OLS with controls and FE, applicant-level clustering |  | 0.0571 |  |  |  |  | 52367 | 0.0102*** | 0.0102 | mean_difference | share | 0.0023 |  |  |  |  | Applicant | p. 59 ✗ “0.0102***” |  |
| est_start_unc_tab6 | robustness | Table B.5, panel Panel A, col (6), row AI Interviewer | OLS with controls and FE, recruiter-level clustering |  | 0.0571 |  |  |  |  | 52367 | 0.0102*** | 0.0102 | mean_difference | share | 0.0032 |  |  |  |  | Recruiter | p. 59 ✗ “0.0102***” |  |

*Why est_start_unc_text is the main estimate:* The text leads with the percent increase in job start likelihood.

### est_ret1_unc — In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for unconditional sample, at 1 month.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ret1_unc_text | main | text | Raw difference in one-month retention rate |  | 4.98 |  |  | 5.89 |  |  | 0.91 | 0.91 | mean_difference | percentage points |  |  |  | < 0.001 |  |  | p. 19 ✓ “Applicants interviewed by the AI voice agent therefore have an 18% higher unconditional retention rate, corresponding to 0.91 percentage points ( p < 0.001, two-sample proportion test).” |  |
| est_ret1_unc_tab7 | robustness | Table B.5, panel Panel A, col (7), row AI Interviewer | OLS without controls, applicant-level clustering |  | 0.0498 |  |  |  |  | 53660 | 0.0091*** | 0.0091 | mean_difference | share | 0.0022 |  |  |  |  | Applicant | p. 59 ✗ “0.0091***” |  |
| est_ret1_unc_tab8 | robustness | Table B.5, panel Panel A, col (8), row AI Interviewer | OLS with controls and FE, applicant-level clustering |  | 0.0504 |  |  |  |  | 52367 | 0.0088*** | 0.0088 | mean_difference | share | 0.0021 |  |  |  |  | Applicant | p. 59 ✗ “0.0088***” |  |
| est_ret1_unc_tab9 | robustness | Table B.5, panel Panel A, col (9), row AI Interviewer | OLS with controls and FE, recruiter-level clustering |  | 0.0504 |  |  |  |  | 52367 | 0.0088*** | 0.0088 | mean_difference | share | 0.0031 |  |  |  |  | Recruiter | p. 59 ✗ “0.0088***” |  |

*Why est_ret1_unc_text is the main estimate:* The text states the raw percentage point difference in retention.

### est_ret2_unc — In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for unconditional sample, at 2 months.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ret2_unc_text | main | text | Raw difference expressed as percent increase |  |  |  |  |  |  |  | 19 | 19 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “These positive effects persist at longer horizons: applicants are 19% more likely to be employed after two months” |  |
| est_ret2_unc_tab1 | robustness | Table B.5, panel Panel B, col (1), row AI Interviewer | OLS without controls, applicant-level clustering |  | 0.0463 |  |  |  |  | 53660 | 0.0087*** | 0.0087 | mean_difference | share | 0.0021 |  |  |  |  | Applicant | p. 59 ✗ “0.0087***” |  |
| est_ret2_unc_tab2 | robustness | Table B.5, panel Panel B, col (2), row AI Interviewer | OLS with controls and FE, applicant-level clustering |  | 0.0469 |  |  |  |  | 52367 | 0.0081*** | 0.0081 | mean_difference | share | 0.0021 |  |  |  |  | Applicant | p. 59 ✗ “0.0081***” |  |
| est_ret2_unc_tab3 | robustness | Table B.5, panel Panel B, col (3), row AI Interviewer | OLS with controls and FE, recruiter-level clustering |  | 0.0469 |  |  |  |  | 52367 | 0.0081*** | 0.0081 | mean_difference | share | 0.003 |  |  |  |  | Recruiter | p. 59 ✗ “0.0081***” |  |

*Why est_ret2_unc_text is the main estimate:* Text states the percent increase in retention.

### est_ret3_unc — In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for unconditional sample, at 3 months.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ret3_unc_text | main | text | Raw difference expressed as percent increase |  |  |  |  |  |  |  | 18 | 18 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “18% after three months” |  |
| est_ret3_unc_tab4 | robustness | Table B.5, panel Panel B, col (4), row AI Interviewer | OLS without controls, applicant-level clustering |  | 0.0442 |  |  |  |  | 53660 | 0.0081*** | 0.0081 | mean_difference | share | 0.0021 |  |  |  |  | Applicant | p. 59 ✗ “0.0081***” |  |
| est_ret3_unc_tab5 | robustness | Table B.5, panel Panel B, col (5), row AI Interviewer | OLS with controls and FE, applicant-level clustering |  | 0.0448 |  |  |  |  | 52367 | 0.0076*** | 0.0076 | mean_difference | share | 0.002 |  |  |  |  | Applicant | p. 59 ✗ “0.0076***” |  |
| est_ret3_unc_tab6 | robustness | Table B.5, panel Panel B, col (6), row AI Interviewer | OLS with controls and FE, recruiter-level clustering |  | 0.0448 |  |  |  |  | 52367 | 0.0076*** | 0.0076 | mean_difference | share | 0.0028 |  |  |  |  | Recruiter | p. 59 ✗ “0.0076***” |  |

*Why est_ret3_unc_text is the main estimate:* Text states the percent increase in retention.

### est_ret4_unc — In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for unconditional sample, at 4 months.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ret4_unc_text | main | text | Raw difference expressed as percent increase |  |  |  |  |  |  |  | 19 | 19 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “and 19% after four months.” |  |
| est_ret4_unc_tab7 | robustness | Table B.5, panel Panel B, col (7), row AI Interviewer | OLS without controls, applicant-level clustering |  | 0.0438 |  |  |  |  | 53660 | 0.0082*** | 0.0082 | mean_difference | share | 0.0021 |  |  |  |  | Applicant | p. 59 ✗ “0.0082***” |  |
| est_ret4_unc_tab8 | robustness | Table B.5, panel Panel B, col (8), row AI Interviewer | OLS with controls and FE, applicant-level clustering |  | 0.0444 |  |  |  |  | 52367 | 0.0077*** | 0.0077 | mean_difference | share | 0.002 |  |  |  |  | Applicant | p. 59 ✗ “0.0077***” |  |
| est_ret4_unc_tab9 | robustness | Table B.5, panel Panel B, col (9), row AI Interviewer | OLS with controls and FE, recruiter-level clustering |  | 0.0444 |  |  |  |  | 52367 | 0.0077*** | 0.0077 | mean_difference | share | 0.0026 |  |  |  |  | Recruiter | p. 59 ✗ “0.0077***” |  |

*Why est_ret4_unc_text is the main estimate:* Text states the percent increase in retention.

### est_start_cond — In Job application and hiring process, AI Interviewer versus Human Interviewer on Started job, for applicants who accepted an offer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_start_cond_text | main | text | Raw difference expressed as percent increase |  |  |  |  |  |  |  | 7 | 7 | percent_change | percent |  |  | 0.003 | p = 0.003 |  |  | p. 6 ✓ “Conditional on accepting an offer, applicants in the AI Interviewer condition have a 7% higher likelihood of starting their job (p = 0.003)” |  |
| est_start_cond_tab4 | robustness | Table B.6, panel Panel A, col (4), row AI Interviewer | OLS without controls, applicant-level clustering |  | 0.6884 |  |  |  |  | 4708 | 0.0452*** | 0.0452 | mean_difference | share | 0.0158 |  |  |  |  | Applicant | p. 60 ✗ “0.0452***” |  |
| est_start_cond_tab5 | robustness | Table B.6, panel Panel A, col (5), row AI Interviewer | OLS with controls and FE, applicant-level clustering |  | 0.6962 |  |  |  |  | 4575 | 0.0364** | 0.0364 | mean_difference | share | 0.0156 |  |  |  |  | Applicant | p. 60 ✗ “0.0364**” |  |
| est_start_cond_tab6 | robustness | Table B.6, panel Panel A, col (6), row AI Interviewer | OLS with controls and FE, recruiter-level clustering |  | 0.6962 |  |  |  |  | 4575 | 0.0364* | 0.0364 | mean_difference | share | 0.0219 |  |  |  |  | Recruiter | p. 60 ✗ “0.0364*” |  |

*Why est_start_cond_text is the main estimate:* The text highlights the percent increase for this condition.

### est_ret1_cond — In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for applicants who accepted an offer, at 1 month.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ret1_cond_text | main | text | Raw difference expressed as percent increase |  |  |  |  |  |  |  | 6 | 6 | percent_change | percent |  |  | 0.025 | p = 0.025 |  |  | p. 6 ✓ “and a 6% higher likelihood of still being employed after one month (p = 0.025)” |  |
| est_ret1_cond_tab7 | robustness | Table B.6, panel Panel A, col (7), row AI Interviewer | OLS without controls, applicant-level clustering |  | 0.606 |  |  |  |  | 4708 | 0.0372** | 0.0372 | mean_difference | share | 0.0167 |  |  |  |  | Applicant | p. 60 ✗ “0.0372**” |  |
| est_ret1_cond_tab8 | robustness | Table B.6, panel Panel A, col (8), row AI Interviewer | OLS with controls and FE, applicant-level clustering |  | 0.6132 |  |  |  |  | 4575 | 0.0351** | 0.0351 | mean_difference | share | 0.0166 |  |  |  |  | Applicant | p. 60 ✗ “0.0351**” |  |
| est_ret1_cond_tab9 | robustness | Table B.6, panel Panel A, col (9), row AI Interviewer | OLS with controls and FE, recruiter-level clustering |  | 0.6132 |  |  |  |  | 4575 | 0.0351* | 0.0351 | mean_difference | share | 0.0194 |  |  |  |  | Recruiter | p. 60 ✗ “0.0351*” |  |

*Why est_ret1_cond_text is the main estimate:* The text states the percent increase in retention conditionally.

### est_ret2_cond — In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for applicants who accepted an offer, at 2 months.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ret2_cond_text | main | text | Raw means and p-value for 2-month retention |  | 56.34 |  |  | 59.93 |  |  |  |  |  |  |  |  | 0.034 | p = 0.034 |  |  | p. 20 ✓ “...after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed (p = 0.034)” |  |
| est_ret2_cond_tab1 | robustness | Table B.6, panel Panel B, col (1), row AI Interviewer | OLS without controls, applicant-level clustering |  | 0.5634 |  |  |  |  | 4708 | 0.0359** | 0.0359 | mean_difference | share | 0.017 |  |  |  |  | Applicant | p. 60 ✗ “0.0359**” |  |
| est_ret2_cond_tab2 | robustness | Table B.6, panel Panel B, col (2), row AI Interviewer | OLS with controls and FE, applicant-level clustering |  | 0.5708 |  |  |  |  | 4575 | 0.0326* | 0.0326 | mean_difference | share | 0.017 |  |  |  |  | Applicant | p. 60 ✗ “0.0326*” |  |
| est_ret2_cond_tab3 | robustness | Table B.6, panel Panel B, col (3), row AI Interviewer | OLS with controls and FE, recruiter-level clustering |  | 0.5708 |  |  |  |  | 4575 | 0.0326 | 0.0326 | mean_difference | share | 0.0201 |  |  |  |  | Recruiter | p. 60 ✗ “0.0326” |  |

*Why est_ret2_cond_text is the main estimate:* Text states the means and p-value for the raw difference.

### est_ret3_cond — In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for applicants who accepted an offer, at 3 months.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ret3_cond_text | main | text | Raw means and p-value for 3-month retention |  | 53.71 |  |  | 56.96 |  |  |  |  |  |  |  |  | 0.057 | p = 0.057 |  |  | p. 20 ✓ “after three months, these numbers are 53.71% and 56.96% ( p = 0.057)” |  |
| est_ret3_cond_tab4 | robustness | Table B.6, panel Panel B, col (4), row AI Interviewer | OLS without controls, applicant-level clustering |  | 0.5371 |  |  |  |  | 4708 | 0.0325* | 0.0325 | mean_difference | share | 0.0171 |  |  |  |  | Applicant | p. 60 ✗ “0.0325*” |  |
| est_ret3_cond_tab5 | robustness | Table B.6, panel Panel B, col (5), row AI Interviewer | OLS with controls and FE, applicant-level clustering |  | 0.5443 |  |  |  |  | 4575 | 0.0287* | 0.0287 | mean_difference | share | 0.0171 |  |  |  |  | Applicant | p. 60 ✗ “0.0287*” |  |
| est_ret3_cond_tab6 | robustness | Table B.6, panel Panel B, col (6), row AI Interviewer | OLS with controls and FE, recruiter-level clustering |  | 0.5443 |  |  |  |  | 4575 | 0.0287 | 0.0287 | mean_difference | share | 0.0183 |  |  |  |  | Recruiter | p. 60 ✗ “0.0287” |  |

*Why est_ret3_cond_text is the main estimate:* Text states the means and p-value for the raw difference.

### est_ret4_cond — In Job application and hiring process, AI Interviewer versus Human Interviewer on Employed after X months, for applicants who accepted an offer, at 4 months.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ret4_cond_text | main | text | Raw means and p-value for 4-month retention |  | 53.26 |  |  | 56.6 |  |  |  |  |  |  |  |  | 0.05 | p = 0.050 |  |  | p. 20 ✓ “and after four months, they are 53.26% and 56.60% ( p = 0.050).” |  |
| est_ret4_cond_tab7 | robustness | Table B.6, panel Panel B, col (7), row AI Interviewer | OLS without controls, applicant-level clustering |  | 0.5326 |  |  |  |  | 4708 | 0.0334* | 0.0334 | mean_difference | share | 0.0171 |  |  |  |  | Applicant | p. 60 ✗ “0.0334*” |  |
| est_ret4_cond_tab8 | robustness | Table B.6, panel Panel B, col (8), row AI Interviewer | OLS with controls and FE, applicant-level clustering |  | 0.5396 |  |  |  |  | 4575 | 0.0297* | 0.0297 | mean_difference | share | 0.0172 |  |  |  |  | Applicant | p. 60 ✗ “0.0297*” |  |
| est_ret4_cond_tab9 | robustness | Table B.6, panel Panel B, col (9), row AI Interviewer | OLS with controls and FE, recruiter-level clustering |  | 0.5396 |  |  |  |  | 4575 | 0.0297* | 0.0297 | mean_difference | share | 0.0172 |  |  |  |  | Recruiter | p. 60 ✗ “0.0297*” |  |

*Why est_ret4_cond_text is the main estimate:* Text states the means and p-value for the raw difference.

### est_accept — In Job application and hiring process, AI Interviewer versus Human Interviewer on Accepted job offer, for applicants who receive job offers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_accept_text | main | text | Raw difference in acceptance rates |  | 93.64 |  |  | 92.14 |  |  |  |  |  |  |  |  | 0.086 | p = 0.086 |  |  | p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%.” |  |

*Why est_accept_text is the main estimate:* This is the only estimate provided for this estimand, reported in the text.

### est_accept_choice — In Job application and hiring process, Choice of AI versus Choice of Human on Accepted job offer, for applicants who receive job offers in Choice condition.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_accept_choice_text | main | text | Raw difference in acceptance rates within Choice condition |  | 92.73 |  |  | 92.57 |  |  |  |  |  |  |  |  | 0.92 | p = 0.92 |  |  | p. 34 ✓ “In the Choice of interviewer condition, 92.73% of applicants who chose the human interviewer accepted an offer, compared to 92.57% of those who chose the AI interviewer.” |  |

*Why est_accept_choice_text is the main estimate:* This is the only estimate provided for this estimand, reported in the text.

### est_perf_aht — In Working as customer service representative, AI Interviewer versus Human Interviewer on Average handle time, for applicants hired.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_perf_aht_tab2 | main | Table 1, col (2), row AI Interviewer | OLS with Client, Month & tenure FE, worker-level clustering |  | 23.992 |  |  |  |  | 7560 | 1.332 | 1.332 | mean_difference | minutes | 1.005 |  |  |  |  | worker | p. 22 ✗ “1.332” |  |
| est_perf_aht_tab1 | robustness | Table 1, col (1), row AI Interviewer | OLS with Client FE, worker-level clustering |  | 23.992 |  |  |  |  | 7560 | 1.519 | 1.519 | mean_difference | minutes | 1.027 |  |  |  |  | worker | p. 22 ✗ “1.519” |  |

*Why est_perf_aht_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_perf_qa — In Working as customer service representative, AI Interviewer versus Human Interviewer on Quality assurance, for applicants hired.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_perf_qa_tab4 | main | Table 1, col (4), row AI Interviewer | OLS with Client, Month & tenure FE, worker-level clustering |  | 86.265 |  |  |  |  | 4512 | -0.318 | -0.318 | mean_difference | score | 0.516 |  |  |  |  | worker | p. 22 ✗ “-0.318” |  |
| est_perf_qa_tab3 | robustness | Table 1, col (3), row AI Interviewer | OLS with Client FE, worker-level clustering |  | 86.265 |  |  |  |  | 4512 | -0.293 | -0.293 | mean_difference | score | 0.535 |  |  |  |  | worker | p. 22 ✗ “-0.293” |  |

*Why est_perf_qa_tab4 is the main estimate:* Column with full set of fixed effects is preferred.

### est_perf_csat — In Working as customer service representative, AI Interviewer versus Human Interviewer on Customer satisfaction, for applicants hired.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_perf_csat_tab6 | main | Table 1, col (6), row AI Interviewer | OLS with Client, Month & tenure FE, worker-level clustering |  | 66.946 |  |  |  |  | 3877 | 1.444 | 1.444 | mean_difference | score | 0.971 |  |  |  |  | worker | p. 22 ✗ “1.444” |  |
| est_perf_csat_tab5 | robustness | Table 1, col (5), row AI Interviewer | OLS with Client FE, worker-level clustering |  | 66.946 |  |  |  |  | 3877 | 1.618 | 1.618 | mean_difference | score | 0.99 |  |  |  |  | worker | p. 22 ✗ “1.618” |  |

*Why est_perf_csat_tab6 is the main estimate:* Column with full set of fixed effects is preferred.

### est_sep — In Working as customer service representative, AI Interviewer versus Human Interviewer on Voluntary separation, for employees who left their jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_sep_text | main | text | Raw difference in voluntary separation rates |  | 58.25 |  |  | 58.81 |  |  |  |  |  |  |  |  | 0.95 | p = 0.95 |  |  | p. 20 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” |  |

*Why est_sep_text is the main estimate:* Only estimate reported for this estimand, in the text.

### est_top_cov — In Job application and hiring process, AI Interviewer versus Human Interviewer on Percentage of topics covered, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_top_cov_text | main | text | Two-sample t-test |  | 38 |  |  | 45 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 23 ✓ “we find that an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference ( p < 0.001, two-sample t-test).” |  |

*Why est_top_cov_text is the main estimate:* Text states the means and p-value from Figure 2.

### est_top_ord — In Job application and hiring process, AI Interviewer versus Human Interviewer on Correlation actual with guideline topic order, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_top_ord_text | main | text | Two-sample t-test |  | 0.33 |  |  | 0.53 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 23 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer (p < 0.001, two-sample t-test).” |  |

*Why est_top_ord_text is the main estimate:* Text states the means and p-value from Figure 2.

### est_q_sim — In Job application and hiring process, AI Interviewer versus Human Interviewer on Similarity actual with guideline questions, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_sim_text | main | text | Two-sample t-test |  | 0.43 |  |  | 0.59 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 23 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer, again a significant difference (p < 0.001, two-sample t-test).” |  |

*Why est_q_sim_text is the main estimate:* Text states the means and p-value from Figure 2.

### est_q_dist — In Job application and hiring process, AI Interviewer versus Human Interviewer on Question distance score, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_dist_intro | main | Table B.8, col AI Interviewer distance score (2) / Human Interviewer distance score (3), row Introduction | Pairwise t-tests with Bonferroni correction for Introduction topic |  | 0.217 |  |  | 0.103 |  |  |  |  |  |  |  |  |  | p <0.001 |  |  | p. 61 ✗ “0.103” |  |
| est_q_dist_source | robustness | Table B.8, col AI Interviewer distance score (2) / Human Interviewer distance score (3), row Source verification | Pairwise t-tests with Bonferroni correction for Source verification topic |  | 0.364 |  |  | 0.486 |  |  |  |  |  |  |  |  |  | p <0.001 |  |  | p. 61 ✗ “0.486” |  |

*Why est_q_dist_intro is the main estimate:* Estimate for the 'Introduction' topic in Table B.8 as a representative specification.

### est_follow_no_spec — In Job application and hiring process, AI Interviewer versus Human Interviewer on Likelihood interviewer next move is follow-up question, for applicant response with no specificity deficit.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_follow_no_spec_fig3 | main | Figure 3, panel Panel A, row No specificity deficit | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p < 0.001 |  | interview | p. 27 ✓ “specificity deficit p < 0.001” |  |

*Why est_follow_no_spec_fig3 is the main estimate:* Significance level reported in Figure notes.

### est_follow_spec — In Job application and hiring process, AI Interviewer versus Human Interviewer on Likelihood interviewer next move is follow-up question, for applicant response with specificity deficit.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_follow_spec_fig3 | main | Figure 3, panel Panel A, row Specificity deficit | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p < 0.001 |  | interview | p. 27 ✓ “specificity deficit p < 0.001” |  |

*Why est_follow_spec_fig3 is the main estimate:* Significance level reported in Figure notes.

### est_follow_no_subs — In Job application and hiring process, AI Interviewer versus Human Interviewer on Likelihood interviewer next move is follow-up question, for applicant response with no substantive deficit.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_follow_no_subs_fig3 | main | Figure 3, panel Panel B, row No substantive deficit | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p < 0.001 |  | interview | p. 27 ✓ “substantive deficit p < 0.001” |  |

*Why est_follow_no_subs_fig3 is the main estimate:* Significance level reported in Figure notes.

### est_follow_subs — In Job application and hiring process, AI Interviewer versus Human Interviewer on Likelihood interviewer next move is follow-up question, for applicant response with substantive deficit.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_follow_subs_fig3 | main | Figure 3, panel Panel B, row Substantive deficit | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.692 | p = 0.692 |  | interview | p. 27 ✓ “substantive deficit p < 0” |  |

*Why est_follow_subs_fig3 is the main estimate:* Significance level reported in Figure notes.

### est_info — In Job application and hiring process, AI Interviewer versus Human Interviewer on Unique information elements elicited, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_info_text1 | main | text | Topic-opening questions only |  | 8.26 |  |  | 13.02 |  |  |  |  |  |  |  |  |  |  |  |  | p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview; including Adaptive follow-up questions increases this number to 10.06. In AI Interviewer, the corresponding numbers are 13.02 and 14.67.” |  |
| est_info_text2 | supporting | text | Topic-opening and adaptive follow-up questions |  | 10.06 |  |  | 14.67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview; including Adaptive follow-up questions increases this number to 10.06. In AI Interviewer, the corresponding numbers are 13.02 and 14.67.” |  |

*Why est_info_text1 is the main estimate:* Text states the means for topic-opening questions only, leading the discussion on this outcome.

### est_exchanges — In Job application and hiring process, AI Interviewer versus Human Interviewer on Number of exchanges interviewer-applicant, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_exchanges_fig4 | main | Figure 4, panel Panel B, row Number of exchanges interviewer-applicant | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 32 ✓ “Number of exchanges interviewer−applicant” |  |

*Why est_exchanges_fig4 is the main estimate:* Significance level reported in Figure 4.

### est_vocab — In Job application and hiring process, AI Interviewer versus Human Interviewer on Vocabulary richness score, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_vocab_fig4 | main | Figure 4, panel Panel B, row Vocabulary richness score | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ns. |  |  | p. 32 ✓ “Vocabulary richness score” |  |

*Why est_vocab_fig4 is the main estimate:* Significance level reported in Figure 4.

### est_syntax — In Job application and hiring process, AI Interviewer versus Human Interviewer on Syntactic complexity score, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_syntax_fig4 | main | Figure 4, panel Panel B, row Syntactic complexity score | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 30 ✓ “syntactic complexity, (3) frequency” |  |

*Why est_syntax_fig4 is the main estimate:* Significance level reported in Figure 4.

### est_disc — In Job application and hiring process, AI Interviewer versus Human Interviewer on Discourse marker frequency, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_disc_fig4 | main | Figure 4, panel Panel B, row Discourse marker frequency | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 30 ✓ “discourse markers (sequential, causal” |  |

*Why est_disc_fig4 is the main estimate:* Significance level reported in Figure 4.

### est_style — In Job application and hiring process, AI Interviewer versus Human Interviewer on Linguistic style match index, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_style_fig4 | main | Figure 4, panel Panel B, row Linguistic style match Index | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 30 ✓ “linguistic style matching between” |  |

*Why est_style_fig4 is the main estimate:* Significance level reported in Figure 4.

### est_filler — In Job application and hiring process, AI Interviewer versus Human Interviewer on Filler word frequency, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_filler_fig4 | main | Figure 4, panel Panel B, row Filler word frequency | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 32 ✓ “Filler word frequency” |  |

*Why est_filler_fig4 is the main estimate:* Significance level reported in Figure 4.

### est_q_app — In Job application and hiring process, AI Interviewer versus Human Interviewer on Number of questions by applicant, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_app_fig4 | main | Figure 4, panel Panel B, row Number of questions by applicant | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ns. |  |  | p. 32 ✓ “Number of questions by applicant” |  |

*Why est_q_app_fig4 is the main estimate:* Significance level reported in Figure 4.

### est_backchannel — In Job application and hiring process, AI Interviewer versus Human Interviewer on Backchannel cue frequency, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_backchannel_fig4 | main | Figure 4, panel Panel B, row Backchannel cue frequency | Significance of difference extracted from figure notes |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 32 ✓ “Backchannel cue frequency” |  |

*Why est_backchannel_fig4 is the main estimate:* Significance level reported in Figure 4.

### est_comp — In Job application and hiring process, AI Interviewer versus Human Interviewer on Interview is comprehensive, for unconditional sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_comp_tab2 | main | Table B.17, col (2), row Direct AI Interview | OLS with controls and FE, applicant-level clustering |  | 0.388 |  |  |  |  | 28785 | 0.0482*** | 0.0482 | mean_difference | share | 0.0099 |  |  |  |  | Applicant | p. 69 ✗ “0.0482***” |  |
| est_comp_tab1 | robustness | Table B.17, col (1), row Direct AI Interview | OLS without controls, applicant-level clustering |  | 0.3879 |  |  |  |  | 29221 | 0.0299*** | 0.0299 | mean_difference | share | 0.0116 |  |  |  |  | Applicant | p. 69 ✗ “0.0299***” |  |

*Why est_comp_tab2 is the main estimate:* Column with controls is preferred.

### est_score_walkin — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Interview score, for Walk-in mode.

*No estimate mapped.*

### est_score_remote — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Interview score, for Remote mode.

*No estimate mapped.*

### est_score_full — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Interview score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_score_full_text | main | text | Two-sample t-test |  | 1.9 |  |  | 2.01 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference ( p < 0.001, two-sample t-test).” |  |

*Why est_score_full_text is the main estimate:* Only estimate for the full sample, reported in the text.

### est_sent — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Sentiment of interview justification (positive/negative), for applicants with text justification.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_sent_text | main | text | Difference in percentage of positive sentiment justifications |  | 24 |  |  | 31 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” |  |

*Why est_sent_text is the main estimate:* Only estimate for this estimand, reported in the text.

### est_w_int_walkin — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of interview score on job offer, for Walk-in mode.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_int_walkin_tab2 | main | Table 2, col (2), row Interview score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 9864 | -0.029** | -0.029 | interaction | coefficient | 0.012 |  |  |  |  | applicant | p. 34 ✗ “-0.029**” |  |
| est_w_int_walkin_tab1 | robustness | Table 2, col (1), row Interview score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 9965 | -0.047*** | -0.047 | interaction | coefficient | 0.012 |  |  |  |  | applicant | p. 34 ✗ “-0.047***” |  |

*Why est_w_int_walkin_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_w_lang_walkin — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of language test score on job offer, for Walk-in mode.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_lang_walkin_tab2 | main | Table 2, col (2), row Language test score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 9864 | 0.022* | 0.022 | interaction | coefficient | 0.011 |  |  |  |  | applicant | p. 34 ✗ “0.022*” |  |
| est_w_lang_walkin_tab1 | robustness | Table 2, col (1), row Language test score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 9965 | 0.028** | 0.028 | interaction | coefficient | 0.012 |  |  |  |  | applicant | p. 34 ✗ “0.028**” |  |

*Why est_w_lang_walkin_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_w_anal_walkin — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of analytical test score on job offer, for Walk-in mode.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_anal_walkin_tab2 | main | Table 2, col (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 9864 | 0.001 | 0.001 | interaction | coefficient | 0.012 |  |  |  |  | applicant | p. 34 ✗ “0.001” |  |
| est_w_anal_walkin_tab1 | robustness | Table 2, col (1), row Analytical test score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 9965 | -0.003 | -0.003 | interaction | coefficient | 0.012 |  |  |  |  | applicant | p. 34 ✗ “-0.003” |  |

*Why est_w_anal_walkin_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_w_int_full — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of interview score on job offer, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_int_full_tab2 | main | Table B.10, col (2), row Interview score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 12732 | -0.026** | -0.026 | interaction | coefficient | 0.011 |  |  |  |  | applicant | p. 63 ✗ “-0.026**” |  |
| est_w_int_full_tab1 | robustness | Table B.10, col (1), row Interview score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 12934 | -0.038*** | -0.038 | interaction | coefficient | 0.011 |  |  |  |  | applicant | p. 63 ✗ “-0.038***” |  |

*Why est_w_int_full_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_w_lang_full — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of language test score on job offer, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_lang_full_tab2 | main | Table B.10, col (2), row Language test score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 12732 | 0.015 | 0.015 | interaction | coefficient | 0.01 |  |  |  |  | applicant | p. 63 ✗ “0.015” |  |
| est_w_lang_full_tab1 | robustness | Table B.10, col (1), row Language test score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 12934 | 0.015 | 0.015 | interaction | coefficient | 0.011 |  |  |  |  | applicant | p. 63 ✗ “0.015” |  |

*Why est_w_lang_full_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_w_anal_full — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of analytical test score on job offer, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_anal_full_tab2 | main | Table B.10, col (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 12732 | 0.001 | 0.001 | interaction | coefficient | 0.011 |  |  |  |  | applicant | p. 63 ✗ “0.001” |  |
| est_w_anal_full_tab1 | robustness | Table B.10, col (1), row Analytical test score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 12934 | -0.003 | -0.003 | interaction | coefficient | 0.011 |  |  |  |  | applicant | p. 63 ✗ “-0.003” |  |

*Why est_w_anal_full_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_w_int_less — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of interview score on job offer, for recruiters who consider interview <= test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_int_less_tab2 | main | Table B.11, col (2), row Interview score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 4538 | -0.024 | -0.024 | interaction | coefficient | 0.017 |  |  |  |  | applicant | p. 64 ✗ “-0.024” |  |
| est_w_int_less_tab1 | robustness | Table B.11, col (1), row Interview score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 4574 | -0.021 | -0.021 | interaction | coefficient | 0.018 |  |  |  |  | applicant | p. 64 ✗ “-0.021” |  |

*Why est_w_int_less_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_w_int_more — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of interview score on job offer, for recruiters who consider interview > test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_int_more_tab4 | main | Table B.11, col (4), row Interview score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 2091 | -0.059* | -0.059 | interaction | coefficient | 0.031 |  |  |  |  | applicant | p. 64 ✗ “-0.059*” |  |
| est_w_int_more_tab3 | robustness | Table B.11, col (3), row Interview score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 2147 | -0.086*** | -0.086 | interaction | coefficient | 0.029 |  |  |  |  | applicant | p. 64 ✗ “-0.086***” |  |

*Why est_w_int_more_tab4 is the main estimate:* Column with full set of fixed effects is preferred.

### est_w_lang_less — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of language test score on job offer, for recruiters who consider interview <= test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_lang_less_tab2 | main | Table B.11, col (2), row Language test score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 4538 | 0.036** | 0.036 | interaction | coefficient | 0.016 |  |  |  |  | applicant | p. 64 ✗ “0.036**” |  |
| est_w_lang_less_tab1 | robustness | Table B.11, col (1), row Language test score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 4574 | 0.042** | 0.042 | interaction | coefficient | 0.017 |  |  |  |  | applicant | p. 64 ✗ “0.042**” |  |

*Why est_w_lang_less_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_w_lang_more — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of language test score on job offer, for recruiters who consider interview > test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_lang_more_tab4 | main | Table B.11, col (4), row Language test score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 2091 | 0.038 | 0.038 | interaction | coefficient | 0.032 |  |  |  |  | applicant | p. 64 ✗ “0.038” |  |
| est_w_lang_more_tab3 | robustness | Table B.11, col (3), row Language test score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 2147 | 0.045 | 0.045 | interaction | coefficient | 0.031 |  |  |  |  | applicant | p. 64 ✗ “0.045” |  |

*Why est_w_lang_more_tab4 is the main estimate:* Column with full set of fixed effects is preferred.

### est_w_anal_less — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of analytical test score on job offer, for recruiters who consider interview <= test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_anal_less_tab2 | main | Table B.11, col (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 4538 | 0.006 | 0.006 | interaction | coefficient | 0.017 |  |  |  |  | applicant | p. 64 ✗ “0.006” |  |
| est_w_anal_less_tab1 | robustness | Table B.11, col (1), row Analytical test score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 4574 | -0.001 | -0.001 | interaction | coefficient | 0.018 |  |  |  |  | applicant | p. 64 ✗ “-0.001” |  |

*Why est_w_anal_less_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_w_anal_more — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of analytical test score on job offer, for recruiters who consider interview > test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_w_anal_more_tab4 | main | Table B.11, col (4), row Analytical test score (std.) × AI Interviewer | OLS with controls and FE, applicant-level clustering |  |  |  |  |  |  | 2091 | 0.031 | 0.031 | interaction | coefficient | 0.031 |  |  |  |  | applicant | p. 64 ✗ “0.031” |  |
| est_w_anal_more_tab3 | robustness | Table B.11, col (3), row Analytical test score (std.) × AI Interviewer | OLS without controls, applicant-level clustering |  |  |  |  |  |  | 2147 | 0.026 | 0.026 | interaction | coefficient | 0.032 |  |  |  |  | applicant | p. 64 ✗ “0.026” |  |

*Why est_w_anal_more_tab4 is the main estimate:* Column with full set of fixed effects is preferred.

### est_nps — In Completing applicant experience survey, AI Interviewer versus Human Interviewer on Net promoter score, for survey respondents.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nps_text | main | text | Two-sample t-test |  | 8.84 |  |  | 8.97 |  |  |  |  |  |  |  |  | 0.25 | p=0.25 |  |  | p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” |  |

*Why est_nps_text is the main estimate:* Only estimate for this estimand, reported in the text.

### est_surv_rec — In Completing applicant experience survey, AI Interviewer versus Human Interviewer on Perceived recruiter quality measures, for survey respondents.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_surv_rec_text | main | text | Two-sample t-test |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.92 | p = 0.92 |  |  | p. 35 ✓ “The index of perceived recruiter quality, which averages the individual items, also shows no difference between treatments (p = 0.92, t-test).” |  |

*Why est_surv_rec_text is the main estimate:* Only estimate for this estimand, reported in the text.

### est_surv_int — In Completing applicant experience survey, AI Interviewer versus Human Interviewer on Perceived interview quality measures, for survey respondents.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_surv_int_text | main | text | Two-sample t-test |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.076 | p = 0.076 |  |  | p. 35 ✓ “This results in a higher index of perceived interview quality for human-led interviews than for AI-led interviews ( p = 0.076, t-test).” |  |

*Why est_surv_int_text is the main estimate:* Only estimate for this estimand, reported in the text.

### est_surv_pos — In Completing applicant experience survey, AI Interviewer versus Human Interviewer on Positive sentiment in open-ended feedback, for survey respondents.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_surv_pos_text | main | text | Two-sample test of proportion |  | 52 |  |  | 71 |  |  |  |  |  |  |  |  | 0.005 | p=0.005 |  |  | p. 35 ✓ “in AI Interviewer 71% of the responses have a positive... In contrast, in the Human Interviewer condition, 52%, 30%, and 19% of responses exhibit positive, negative, and neutral sentiment, respectively... (p = 0.005, two-sample test of proportion).” |  |

*Why est_surv_pos_text is the main estimate:* Only estimate for this estimand, reported in the text.

### est_lang_choice — In Completing standardized tests, Choice of AI versus Choice of Human on Language test score, for applicants in Choice condition.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_choice_tab2 | main | Table B.15, col (2), row Has chosen AI | OLS with controls and FE, applicant-level clustering |  | 3.37 |  |  |  |  | 3318 | -0.170*** | -0.17 | mean_difference | score | 0.044 |  |  |  |  | applicant | p. 67 ✗ “-0.170***” |  |
| est_lang_choice_tab1 | robustness | Table B.15, col (1), row Has chosen AI | OLS without controls, applicant-level clustering |  | 3.37 |  |  |  |  | 3377 | -0.227*** | -0.227 | mean_difference | score | 0.04 |  |  |  |  | applicant | p. 67 ✗ “-0.227***” |  |
| est_lang_choice_text | supporting | text | Raw difference between chosen AI and chosen human |  | 3.37 |  |  | 3.14 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 37 ✓ “Applicants who selected the AI voice agent scored an average of 3.14 (out of 6) on the language test... In contrast, applicants who chose the human interviewer obtained higher test scores of 3.37... (p < 0.001)” |  |

*Why est_lang_choice_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_anal_choice — In Completing standardized tests, Choice of AI versus Choice of Human on Analytical test score, for applicants in Choice condition.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_anal_choice_tab4 | main | Table B.15, col (4), row Has chosen AI | OLS with controls and FE, applicant-level clustering |  | 49.82 |  |  |  |  | 3374 | -1.665** | -1.665 | mean_difference | score | 0.775 |  |  |  |  | applicant | p. 67 ✗ “-1.665**” |  |
| est_anal_choice_tab3 | robustness | Table B.15, col (3), row Has chosen AI | OLS without controls, applicant-level clustering |  | 49.77 |  |  |  |  | 3435 | -2.228*** | -2.228 | mean_difference | score | 0.689 |  |  |  |  | applicant | p. 67 ✗ “-2.228***” |  |
| est_anal_choice_text | supporting | text | Raw difference between chosen AI and chosen human |  | 49.77 |  |  | 47.54 |  |  |  |  |  |  |  |  | 0.001 | p = 0.001 |  |  | p. 39 ✓ “47.54 (out of 100) on the analytical test... 49.77 on the analytical tests... (p = 0.001)” |  |

*Why est_anal_choice_tab4 is the main estimate:* Column with full set of fixed effects is preferred.

### est_lang_ai_ass — In Completing standardized tests, Choice of AI versus Assigned AI on Language test score, for applicants assigned to or choosing AI.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_ai_ass_tab2 | main | Table B.16, panel Panel A, col (2), row Has chosen AI | OLS with controls and FE, applicant-level clustering |  | 3.18 |  |  |  |  | 13601 | -0.005 | -0.005 | mean_difference | score | 0.022 |  |  |  |  | applicant | p. 68 ✗ “-0.005” |  |
| est_lang_ai_ass_tab1 | robustness | Table B.16, panel Panel A, col (1), row Has chosen AI | OLS without controls, applicant-level clustering |  | 3.18 |  |  |  |  | 13857 | -0.040* | -0.04 | mean_difference | score | 0.022 |  |  |  |  | applicant | p. 68 ✗ “-0.040*” |  |

*Why est_lang_ai_ass_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_anal_ai_ass — In Completing standardized tests, Choice of AI versus Assigned AI on Analytical test score, for applicants assigned to or choosing AI.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_anal_ai_ass_tab4 | main | Table B.16, panel Panel A, col (4), row Has chosen AI | OLS with controls and FE, applicant-level clustering |  | 48.62 |  |  |  |  | 13861 | -0.686* | -0.686 | mean_difference | score | 0.376 |  |  |  |  | applicant | p. 68 ✗ “-0.686*” |  |
| est_anal_ai_ass_tab3 | robustness | Table B.16, panel Panel A, col (3), row Has chosen AI | OLS without controls, applicant-level clustering |  | 48.72 |  |  |  |  | 14120 | -1.179*** | -1.179 | mean_difference | score | 0.374 |  |  |  |  | applicant | p. 68 ✗ “-1.179***” |  |

*Why est_anal_ai_ass_tab4 is the main estimate:* Column with full set of fixed effects is preferred.

### est_lang_hum_ass — In Completing standardized tests, Choice of Human versus Human Interviewer on Language test score, for applicants assigned to or choosing human.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_hum_ass_tab2 | main | Table B.16, panel Panel B, col (2), row Has chosen human | OLS with controls and FE, applicant-level clustering |  | 3.26 |  |  |  |  | 3583 | 0.036 | 0.036 | mean_difference | score | 0.04 |  |  |  |  | applicant | p. 68 ✗ “0.036” |  |
| est_lang_hum_ass_tab1 | robustness | Table B.16, panel Panel B, col (1), row Has chosen human | OLS without controls, applicant-level clustering |  | 3.27 |  |  |  |  | 3672 | 0.099** | 0.099 | mean_difference | score | 0.039 |  |  |  |  | applicant | p. 68 ✗ “0.099**” |  |

*Why est_lang_hum_ass_tab2 is the main estimate:* Column with full set of fixed effects is preferred.

### est_anal_hum_ass — In Completing standardized tests, Choice of Human versus Human Interviewer on Analytical test score, for applicants assigned to or choosing human.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_anal_hum_ass_tab4 | main | Table B.16, panel Panel B, col (4), row Has chosen human | OLS with controls and FE, applicant-level clustering |  | 49.11 |  |  |  |  | 3649 | -0.091 | -0.091 | mean_difference | score | 0.713 |  |  |  |  | applicant | p. 68 ✗ “-0.091” |  |
| est_anal_hum_ass_tab3 | robustness | Table B.16, panel Panel B, col (3), row Has chosen human | OLS without controls, applicant-level clustering |  | 49.17 |  |  |  |  | 3740 | 0.598 | 0.598 | mean_difference | score | 0.683 |  |  |  |  | applicant | p. 68 ✗ “0.598” |  |

*Why est_anal_hum_ass_tab4 is the main estimate:* Column with full set of fixed effects is preferred.

### est_exp_interaction — In Evaluating applicant interviews, AI Interviewer versus Human Interviewer on Weight of review experience on job offer rate, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_exp_interaction_tab2 | main | Table E.1, col (2), row Number of applications assigned to recruiter × AI Interviewer | OLS interaction at recruiter level, recruiter-level clustering |  |  |  |  |  |  | 224 | 0.00007** | 7e-05 | interaction | coefficient | 3e-05 |  |  |  |  | recruiter | p. 90 ✗ “0.00007**” |  |

*Why est_exp_interaction_tab2 is the main estimate:* Column estimating the interaction with treatment is the relevant one.

### Estimands without a number

- est_score_walkin: Only figure provided (Figure A.8 Panel B), no numerical effect values or significance stated in text or table.
- est_score_remote: Only figure provided (Figure A.8 Panel C), no numerical effect values or significance stated in text or table.

### Effect estimates in the exhibits that belong to no estimand

- Table B.7, Columns (1) to (6): Predicting job offer decisions with interview variables within Human Interviewer condition (correlations, not treatment effects)
- Table B.9, Panels A and B: Predicting applicant outcomes with interview-process measures (correlations, not treatment effects)
- Table B.14, Columns (1) and (2): Predicting applicants' interviewer choices using survey responses (correlation, not treatment effect)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 3 ✓) |
| period_start_year | 2025 (p. 14 ✓) |
| period_start_month | 3 |
| period_end_year | 2025 (p. 14 ✓) |
| period_end_month | 6 |
| sample_size | 67056 (p. 14 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | ["substitute_complement", "productivity"] (p. 6 ✓) |
| focus_dimension | ["supply", "demand"] (p. 6 ✓) |
| study_notes | "A massive field RCT in which the firm's applicants are randomized into being interviewed by human recruiters, an AI voice agent, or having the choice." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Job application and hiring process" |
| task_label | "other" [proposed: job interview] (p. 10 ✓) |
| soc_major_group | "43" (p. 68 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 13 ✓) |
| task_notes | "The applicants are being interviewed for the job." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "applicants for entry-level customer service jobs" (p. 3 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Interviewed by a human recruiter" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "applicants for entry-level customer service jobs" (p. 3 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Interviewed by an AI voice agent" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "AI voice agent" (p. 13 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| is_agentic | true (p. 6 ✗) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Choice of Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 37 ✓) |
| sample_population | "applicants for entry-level customer service jobs" (p. 3 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | null (p. 37 ✓) |
| arm_description | "Applicant chose the human interviewer in the Choice condition" (p. 37 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Choice of AI" |
| is_baseline | false |
| control_type | null (p. 37 ✓) |
| sample_population | "applicants for entry-level customer service jobs" (p. 3 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | null (p. 37 ✓) |
| arm_description | "Applicant chose the AI voice agent in the Choice condition" (p. 37 ✓) |
| arm_notes | null |
| ai_model | "AI voice agent" (p. 13 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| is_agentic | true (p. 6 ✗) |
| ai_measure | "experimental_access" (p. 13 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Working as customer service representative" |
| task_label | "customer_interaction" (p. 68 ✓) |
| soc_major_group | "43" (p. 68 ✓) |
| task_structure | "open_ended" (p. 68 ✓) |
| task_embodiment | "remote" (p. 68 ✓) |
| task_notes | "The hired applicants perform customer service; the AI treatment reflects whether they were screened by AI or not." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "hired applicants" (p. 18 ✓) |
| sample_population_type | "general_population" (p. 18 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Interviewed by a human recruiter" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "hired applicants" (p. 18 ✓) |
| sample_population_type | "general_population" (p. 18 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Interviewed by an AI voice agent" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "AI voice agent" (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Evaluating applicant interviews" |
| task_label | "evaluation_selection" (p. 3 ✓) |
| soc_major_group | "13" (p. 3 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | "Recruiters evaluating the interview outputs." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "recruiters" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Interviewed by a human recruiter" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "recruiters" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Interviewed by an AI voice agent" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "AI voice agent" (p. 13 ✓) |
| ai_role | "human_review" (p. 13 ✓) |
| is_agentic | true (p. 6 ✗) |
| ai_measure | "experimental_access" (p. 13 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Completing applicant experience survey" |
| task_label | "other" [proposed: survey completion] (p. 15 ✓) |
| soc_major_group | "not_applicable" (p. 15 ✓) |
| task_structure | "open_ended" (p. 15 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | "Survey about the interview experience." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "survey respondents" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Interviewed by a human recruiter" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✗) |
| ai_role | "none" (p. 2 ✗) |
| is_agentic | null (p. 2 ✗) |
| ai_measure | null (p. 2 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "survey respondents" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Interviewed by an AI voice agent" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "AI voice agent" (p. 2 ✗) |
| ai_role | "none" (p. 2 ✗) |
| is_agentic | null (p. 2 ✗) |
| ai_measure | "experimental_access" (p. 2 ✗) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Completing standardized tests" |
| task_label | "problem_solving_reasoning" (p. 11 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✓) |
| task_structure | "closed" (p. 11 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | "Applicants take standardized tests after the interview." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "applicants" (p. 11 ✓) |
| sample_population_type | "general_population" (p. 11 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Interviewed by a human recruiter" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "applicants" (p. 11 ✓) |
| sample_population_type | "general_population" (p. 11 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Interviewed by an AI voice agent" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "AI voice agent" (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Choice of Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 37 ✓) |
| sample_population | "applicants in Choice condition" (p. 37 ✓) |
| sample_population_type | "general_population" (p. 37 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 37 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | null (p. 37 ✓) |
| arm_description | "Applicant chose the human interviewer in the Choice condition" (p. 37 ✓) |
| arm_notes | null |
| ai_model | null (p. 37 ✓) |
| ai_role | "none" (p. 37 ✓) |
| is_agentic | null (p. 37 ✓) |
| ai_measure | null (p. 37 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Choice of AI" |
| is_baseline | false |
| control_type | null (p. 37 ✓) |
| sample_population | "applicants in Choice condition" (p. 37 ✓) |
| sample_population_type | "general_population" (p. 37 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 37 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | null (p. 37 ✓) |
| arm_description | "Applicant chose the AI voice agent in the Choice condition" (p. 37 ✓) |
| arm_notes | null |
| ai_model | "AI voice agent" (p. 37 ✓) |
| ai_role | "none" (p. 37 ✓) |
| is_agentic | null (p. 37 ✓) |
| ai_measure | "experimental_access" (p. 37 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Assigned AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 38 ✓) |
| sample_population | "applicants" (p. 38 ✓) |
| sample_population_type | "general_population" (p. 38 ✓) |
| sample_expertise | "novice" (p. 68 ✓) |
| sample_representativeness | "non_representative_sample" (p. 38 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | null (p. 38 ✓) |
| arm_description | "Assigned to the AI voice agent condition" (p. 38 ✓) |
| arm_notes | null |
| ai_model | "AI voice agent" (p. 38 ✓) |
| ai_role | "none" (p. 38 ✓) |
| is_agentic | null (p. 38 ✓) |
| ai_measure | "experimental_access" (p. 38 ✓) |

## The assembled record and its checks

5 task(s), 15 arm(s), 179 result row(s) (60 reference-arm rows, 120 marked main). Quotes found: 520/531.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Received job offer | unconditional sample |  | reference | ✓ | 13557 | 8.7 |  |  |  |  | text |
| T1 | T1 | C | Received job offer | unconditional sample |  | main | ✓ | 40103 | 9.73 |  | 1.03 |  | < 0.001 | text |
| T1 | T1 | C | Received job offer | unconditional sample |  | robustness |  |  |  |  | 0.0104*** | 0.0028 |  | Table B.5, panel Panel A, col (1), row AI Interviewer |
| T1 | T1 | C | Received job offer | unconditional sample |  | robustness |  |  |  |  | 0.0101*** | 0.0026 |  | Table B.5, panel Panel A, col (2), row AI Interviewer |
| T1 | T1 | C | Received job offer | unconditional sample |  | robustness |  |  |  |  | 0.0101*** | 0.0037 |  | Table B.5, panel Panel A, col (3), row AI Interviewer |
| T1 | C |  | Started job | unconditional sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Started job | unconditional sample |  | main | ✓ |  |  |  | 18 |  | < 0.001 | text |
| T1 | T1 | C | Started job | unconditional sample |  | robustness |  |  |  |  | 0.0106*** | 0.0023 |  | Table B.5, panel Panel A, col (4), row AI Interviewer |
| T1 | T1 | C | Started job | unconditional sample |  | robustness |  |  |  |  | 0.0102*** | 0.0023 |  | Table B.5, panel Panel A, col (5), row AI Interviewer |
| T1 | T1 | C | Started job | unconditional sample |  | robustness |  |  |  |  | 0.0102*** | 0.0032 |  | Table B.5, panel Panel A, col (6), row AI Interviewer |
| T1 | C |  | Employed after X months | unconditional sample | 1 month | reference | ✓ |  | 4.98 |  |  |  |  | text |
| T1 | T1 | C | Employed after X months | unconditional sample | 1 month | main | ✓ |  | 5.89 |  | 0.91 |  | < 0.001 | text |
| T1 | T1 | C | Employed after X months | unconditional sample | 1 month | robustness |  |  |  |  | 0.0091*** | 0.0022 |  | Table B.5, panel Panel A, col (7), row AI Interviewer |
| T1 | T1 | C | Employed after X months | unconditional sample | 1 month | robustness |  |  |  |  | 0.0088*** | 0.0021 |  | Table B.5, panel Panel A, col (8), row AI Interviewer |
| T1 | T1 | C | Employed after X months | unconditional sample | 1 month | robustness |  |  |  |  | 0.0088*** | 0.0031 |  | Table B.5, panel Panel A, col (9), row AI Interviewer |
| T1 | C |  | Employed after X months | unconditional sample | 2 months | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Employed after X months | unconditional sample | 2 months | main | ✓ |  |  |  | 19 |  |  | text |
| T1 | T1 | C | Employed after X months | unconditional sample | 2 months | robustness |  |  |  |  | 0.0087*** | 0.0021 |  | Table B.5, panel Panel B, col (1), row AI Interviewer |
| T1 | T1 | C | Employed after X months | unconditional sample | 2 months | robustness |  |  |  |  | 0.0081*** | 0.0021 |  | Table B.5, panel Panel B, col (2), row AI Interviewer |
| T1 | T1 | C | Employed after X months | unconditional sample | 2 months | robustness |  |  |  |  | 0.0081*** | 0.003 |  | Table B.5, panel Panel B, col (3), row AI Interviewer |
| T1 | C |  | Employed after X months | unconditional sample | 3 months | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Employed after X months | unconditional sample | 3 months | main | ✓ |  |  |  | 18 |  |  | text |
| T1 | T1 | C | Employed after X months | unconditional sample | 3 months | robustness |  |  |  |  | 0.0081*** | 0.0021 |  | Table B.5, panel Panel B, col (4), row AI Interviewer |
| T1 | T1 | C | Employed after X months | unconditional sample | 3 months | robustness |  |  |  |  | 0.0076*** | 0.002 |  | Table B.5, panel Panel B, col (5), row AI Interviewer |
| T1 | T1 | C | Employed after X months | unconditional sample | 3 months | robustness |  |  |  |  | 0.0076*** | 0.0028 |  | Table B.5, panel Panel B, col (6), row AI Interviewer |
| T1 | C |  | Employed after X months | unconditional sample | 4 months | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Employed after X months | unconditional sample | 4 months | main | ✓ |  |  |  | 19 |  |  | text |
| T1 | T1 | C | Employed after X months | unconditional sample | 4 months | robustness |  |  |  |  | 0.0082*** | 0.0021 |  | Table B.5, panel Panel B, col (7), row AI Interviewer |
| T1 | T1 | C | Employed after X months | unconditional sample | 4 months | robustness |  |  |  |  | 0.0077*** | 0.002 |  | Table B.5, panel Panel B, col (8), row AI Interviewer |
| T1 | T1 | C | Employed after X months | unconditional sample | 4 months | robustness |  |  |  |  | 0.0077*** | 0.0026 |  | Table B.5, panel Panel B, col (9), row AI Interviewer |
| T1 | C |  | Started job | applicants who accepted an offer |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Started job | applicants who accepted an offer |  | main | ✓ |  |  |  | 7 |  | 0.003 | text |
| T1 | T1 | C | Started job | applicants who accepted an offer |  | robustness |  |  |  |  | 0.0452*** | 0.0158 |  | Table B.6, panel Panel A, col (4), row AI Interviewer |
| T1 | T1 | C | Started job | applicants who accepted an offer |  | robustness |  |  |  |  | 0.0364** | 0.0156 |  | Table B.6, panel Panel A, col (5), row AI Interviewer |
| T1 | T1 | C | Started job | applicants who accepted an offer |  | robustness |  |  |  |  | 0.0364* | 0.0219 |  | Table B.6, panel Panel A, col (6), row AI Interviewer |
| T1 | C |  | Employed after X months | applicants who accepted an offer | 1 month | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 1 month | main | ✓ |  |  |  | 6 |  | 0.025 | text |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 1 month | robustness |  |  |  |  | 0.0372** | 0.0167 |  | Table B.6, panel Panel A, col (7), row AI Interviewer |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 1 month | robustness |  |  |  |  | 0.0351** | 0.0166 |  | Table B.6, panel Panel A, col (8), row AI Interviewer |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 1 month | robustness |  |  |  |  | 0.0351* | 0.0194 |  | Table B.6, panel Panel A, col (9), row AI Interviewer |
| T1 | C |  | Employed after X months | applicants who accepted an offer | 2 months | reference | ✓ |  | 56.34 |  |  |  |  | text |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 2 months | main | ✓ |  | 59.93 |  |  |  | 0.034 | text |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 2 months | robustness |  |  |  |  | 0.0359** | 0.017 |  | Table B.6, panel Panel B, col (1), row AI Interviewer |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 2 months | robustness |  |  |  |  | 0.0326* | 0.017 |  | Table B.6, panel Panel B, col (2), row AI Interviewer |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 2 months | robustness |  |  |  |  | 0.0326 | 0.0201 |  | Table B.6, panel Panel B, col (3), row AI Interviewer |
| T1 | C |  | Employed after X months | applicants who accepted an offer | 3 months | reference | ✓ |  | 53.71 |  |  |  |  | text |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 3 months | main | ✓ |  | 56.96 |  |  |  | 0.057 | text |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 3 months | robustness |  |  |  |  | 0.0325* | 0.0171 |  | Table B.6, panel Panel B, col (4), row AI Interviewer |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 3 months | robustness |  |  |  |  | 0.0287* | 0.0171 |  | Table B.6, panel Panel B, col (5), row AI Interviewer |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 3 months | robustness |  |  |  |  | 0.0287 | 0.0183 |  | Table B.6, panel Panel B, col (6), row AI Interviewer |
| T1 | C |  | Employed after X months | applicants who accepted an offer | 4 months | reference | ✓ |  | 53.26 |  |  |  |  | text |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 4 months | main | ✓ |  | 56.6 |  |  |  | 0.05 | text |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 4 months | robustness |  |  |  |  | 0.0334* | 0.0171 |  | Table B.6, panel Panel B, col (7), row AI Interviewer |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 4 months | robustness |  |  |  |  | 0.0297* | 0.0172 |  | Table B.6, panel Panel B, col (8), row AI Interviewer |
| T1 | T1 | C | Employed after X months | applicants who accepted an offer | 4 months | robustness |  |  |  |  | 0.0297* | 0.0172 |  | Table B.6, panel Panel B, col (9), row AI Interviewer |
| T1 | C |  | Accepted job offer | applicants who receive job offers |  | reference | ✓ |  | 93.64 |  |  |  |  | text |
| T1 | T1 | C | Accepted job offer | applicants who receive job offers |  | main | ✓ |  | 92.14 |  |  |  | 0.086 | text |
| T1 | T2 |  | Accepted job offer | applicants who receive job offers in Choice condition |  | reference | ✓ |  | 92.73 |  |  |  |  | text |
| T1 | T3 | T2 | Accepted job offer | applicants who receive job offers in Choice condition |  | main | ✓ |  | 92.57 |  |  |  | 0.92 | text |
| T1 | C |  | Percentage of topics covered | unconditional sample |  | reference | ✓ |  | 38 |  |  |  |  | text |
| T1 | T1 | C | Percentage of topics covered | unconditional sample |  | main | ✓ |  | 45 |  |  |  | p < 0.001 | text |
| T1 | C |  | Correlation actual with guideline topic order | unconditional sample |  | reference | ✓ |  | 0.33 |  |  |  |  | text |
| T1 | T1 | C | Correlation actual with guideline topic order | unconditional sample |  | main | ✓ |  | 0.53 |  |  |  | p < 0.001 | text |
| T1 | C |  | Similarity actual with guideline questions | unconditional sample |  | reference | ✓ |  | 0.43 |  |  |  |  | text |
| T1 | T1 | C | Similarity actual with guideline questions | unconditional sample |  | main | ✓ |  | 0.59 |  |  |  | p < 0.001 | text |
| T1 | C |  | Question distance score | unconditional sample |  | reference | ✓ |  | 0.217 |  |  |  |  | Table B.8, col AI Interviewer distance score (2) / Human Interviewer distance score (3), row Introduction |
| T1 | T1 | C | Question distance score | unconditional sample |  | main | ✓ |  | 0.103 |  |  |  | p <0.001 | Table B.8, col AI Interviewer distance score (2) / Human Interviewer distance score (3), row Introduction |
| T1 | T1 | C | Question distance score | unconditional sample |  | robustness |  |  | 0.486 |  |  |  | p <0.001 | Table B.8, col AI Interviewer distance score (2) / Human Interviewer distance score (3), row Source verification |
| T1 | C |  | Likelihood interviewer next move is follow-up question | applicant response with no specificity deficit |  | reference | ✓ |  |  |  |  |  |  | Figure 3, panel Panel A, row No specificity deficit |
| T1 | T1 | C | Likelihood interviewer next move is follow-up question | applicant response with no specificity deficit |  | main | ✓ |  |  |  |  |  | p < 0.001 | Figure 3, panel Panel A, row No specificity deficit |
| T1 | C |  | Likelihood interviewer next move is follow-up question | applicant response with specificity deficit |  | reference | ✓ |  |  |  |  |  |  | Figure 3, panel Panel A, row Specificity deficit |
| T1 | T1 | C | Likelihood interviewer next move is follow-up question | applicant response with specificity deficit |  | main | ✓ |  |  |  |  |  | p < 0.001 | Figure 3, panel Panel A, row Specificity deficit |
| T1 | C |  | Likelihood interviewer next move is follow-up question | applicant response with no substantive deficit |  | reference | ✓ |  |  |  |  |  |  | Figure 3, panel Panel B, row No substantive deficit |
| T1 | T1 | C | Likelihood interviewer next move is follow-up question | applicant response with no substantive deficit |  | main | ✓ |  |  |  |  |  | p < 0.001 | Figure 3, panel Panel B, row No substantive deficit |
| T1 | C |  | Likelihood interviewer next move is follow-up question | applicant response with substantive deficit |  | reference | ✓ |  |  |  |  |  |  | Figure 3, panel Panel B, row Substantive deficit |
| T1 | T1 | C | Likelihood interviewer next move is follow-up question | applicant response with substantive deficit |  | main | ✓ |  |  |  |  |  | 0.692 | Figure 3, panel Panel B, row Substantive deficit |
| T1 | C |  | Unique information elements elicited | unconditional sample |  | reference | ✓ |  | 8.26 |  |  |  |  | text |
| T1 | T1 | C | Unique information elements elicited | unconditional sample |  | main | ✓ |  | 13.02 |  |  |  |  | text |
| T1 | T1 | C | Unique information elements elicited | unconditional sample |  | supporting |  |  | 14.67 |  |  |  |  | text |
| T1 | C |  | Number of exchanges interviewer-applicant | unconditional sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Number of exchanges interviewer-applicant |
| T1 | T1 | C | Number of exchanges interviewer-applicant | unconditional sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Number of exchanges interviewer-applicant |
| T1 | C |  | Vocabulary richness score | unconditional sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Vocabulary richness score |
| T1 | T1 | C | Vocabulary richness score | unconditional sample |  | main | ✓ |  |  |  |  |  | ns. | Figure 4, panel Panel B, row Vocabulary richness score |
| T1 | C |  | Syntactic complexity score | unconditional sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Syntactic complexity score |
| T1 | T1 | C | Syntactic complexity score | unconditional sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Syntactic complexity score |
| T1 | C |  | Discourse marker frequency | unconditional sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Discourse marker frequency |
| T1 | T1 | C | Discourse marker frequency | unconditional sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Discourse marker frequency |
| T1 | C |  | Linguistic style match index | unconditional sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Linguistic style match Index |
| T1 | T1 | C | Linguistic style match index | unconditional sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Linguistic style match Index |
| T1 | C |  | Filler word frequency | unconditional sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Filler word frequency |
| T1 | T1 | C | Filler word frequency | unconditional sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Filler word frequency |
| T1 | C |  | Number of questions by applicant | unconditional sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Number of questions by applicant |
| T1 | T1 | C | Number of questions by applicant | unconditional sample |  | main | ✓ |  |  |  |  |  | ns. | Figure 4, panel Panel B, row Number of questions by applicant |
| T1 | C |  | Backchannel cue frequency | unconditional sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Backchannel cue frequency |
| T1 | T1 | C | Backchannel cue frequency | unconditional sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Backchannel cue frequency |
| T1 | C |  | Interview is comprehensive | unconditional sample |  | reference | ✓ |  | 0.388 |  |  |  |  | Table B.17, col (2), row Direct AI Interview |
| T1 | T1 | C | Interview is comprehensive | unconditional sample |  | main | ✓ |  |  |  | 0.0482*** | 0.0099 |  | Table B.17, col (2), row Direct AI Interview |
| T1 | T1 | C | Interview is comprehensive | unconditional sample |  | robustness |  |  |  |  | 0.0299*** | 0.0116 |  | Table B.17, col (1), row Direct AI Interview |
| T2 | C |  | Average handle time | applicants hired |  | reference | ✓ |  | 23.992 |  |  |  |  | Table 1, col (2), row AI Interviewer |
| T2 | T1 | C | Average handle time | applicants hired |  | main | ✓ |  |  |  | 1.332 | 1.005 |  | Table 1, col (2), row AI Interviewer |
| T2 | T1 | C | Average handle time | applicants hired |  | robustness |  |  |  |  | 1.519 | 1.027 |  | Table 1, col (1), row AI Interviewer |
| T2 | C |  | Quality assurance | applicants hired |  | reference | ✓ |  | 86.265 |  |  |  |  | Table 1, col (4), row AI Interviewer |
| T2 | T1 | C | Quality assurance | applicants hired |  | main | ✓ |  |  |  | -0.318 | 0.516 |  | Table 1, col (4), row AI Interviewer |
| T2 | T1 | C | Quality assurance | applicants hired |  | robustness |  |  |  |  | -0.293 | 0.535 |  | Table 1, col (3), row AI Interviewer |
| T2 | C |  | Customer satisfaction | applicants hired |  | reference | ✓ |  | 66.946 |  |  |  |  | Table 1, col (6), row AI Interviewer |
| T2 | T1 | C | Customer satisfaction | applicants hired |  | main | ✓ |  |  |  | 1.444 | 0.971 |  | Table 1, col (6), row AI Interviewer |
| T2 | T1 | C | Customer satisfaction | applicants hired |  | robustness |  |  |  |  | 1.618 | 0.99 |  | Table 1, col (5), row AI Interviewer |
| T2 | C |  | Voluntary separation | employees who left their jobs |  | reference | ✓ |  | 58.25 |  |  |  |  | text |
| T2 | T1 | C | Voluntary separation | employees who left their jobs |  | main | ✓ |  | 58.81 |  |  |  | 0.95 | text |
| T3 | C |  | Interview score | Full sample |  | reference | ✓ |  | 1.9 |  |  |  |  | text |
| T3 | T1 | C | Interview score | Full sample |  | main | ✓ |  | 2.01 |  |  |  | p < 0.001 | text |
| T3 | C |  | Sentiment of interview justification (positive/negative) | applicants with text justification |  | reference | ✓ |  | 24 |  |  |  |  | text |
| T3 | T1 | C | Sentiment of interview justification (positive/negative) | applicants with text justification |  | main | ✓ |  | 31 |  |  |  | p < 0.001 | text |
| T3 | C |  | Weight of interview score on job offer | Walk-in mode |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of interview score on job offer | Walk-in mode |  | main | ✓ |  |  |  | -0.029** | 0.012 |  | Table 2, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of interview score on job offer | Walk-in mode |  | robustness |  |  |  |  | -0.047*** | 0.012 |  | Table 2, col (1), row Interview score (std.) × AI Interviewer |
| T3 | C |  | Weight of language test score on job offer | Walk-in mode |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of language test score on job offer | Walk-in mode |  | main | ✓ |  |  |  | 0.022* | 0.011 |  | Table 2, col (2), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of language test score on job offer | Walk-in mode |  | robustness |  |  |  |  | 0.028** | 0.012 |  | Table 2, col (1), row Language test score (std.) × AI Interviewer |
| T3 | C |  | Weight of analytical test score on job offer | Walk-in mode |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2), row Analytical test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of analytical test score on job offer | Walk-in mode |  | main | ✓ |  |  |  | 0.001 | 0.012 |  | Table 2, col (2), row Analytical test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of analytical test score on job offer | Walk-in mode |  | robustness |  |  |  |  | -0.003 | 0.012 |  | Table 2, col (1), row Analytical test score (std.) × AI Interviewer |
| T3 | C |  | Weight of interview score on job offer | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.10, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of interview score on job offer | Full sample |  | main | ✓ |  |  |  | -0.026** | 0.011 |  | Table B.10, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of interview score on job offer | Full sample |  | robustness |  |  |  |  | -0.038*** | 0.011 |  | Table B.10, col (1), row Interview score (std.) × AI Interviewer |
| T3 | C |  | Weight of language test score on job offer | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.10, col (2), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of language test score on job offer | Full sample |  | main | ✓ |  |  |  | 0.015 | 0.01 |  | Table B.10, col (2), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of language test score on job offer | Full sample |  | robustness |  |  |  |  | 0.015 | 0.011 |  | Table B.10, col (1), row Language test score (std.) × AI Interviewer |
| T3 | C |  | Weight of analytical test score on job offer | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B.10, col (2), row Analytical test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of analytical test score on job offer | Full sample |  | main | ✓ |  |  |  | 0.001 | 0.011 |  | Table B.10, col (2), row Analytical test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of analytical test score on job offer | Full sample |  | robustness |  |  |  |  | -0.003 | 0.011 |  | Table B.10, col (1), row Analytical test score (std.) × AI Interviewer |
| T3 | C |  | Weight of interview score on job offer | recruiters who consider interview <= test |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of interview score on job offer | recruiters who consider interview <= test |  | main | ✓ |  |  |  | -0.024 | 0.017 |  | Table B.11, col (2), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of interview score on job offer | recruiters who consider interview <= test |  | robustness |  |  |  |  | -0.021 | 0.018 |  | Table B.11, col (1), row Interview score (std.) × AI Interviewer |
| T3 | C |  | Weight of interview score on job offer | recruiters who consider interview > test |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (4), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of interview score on job offer | recruiters who consider interview > test |  | main | ✓ |  |  |  | -0.059* | 0.031 |  | Table B.11, col (4), row Interview score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of interview score on job offer | recruiters who consider interview > test |  | robustness |  |  |  |  | -0.086*** | 0.029 |  | Table B.11, col (3), row Interview score (std.) × AI Interviewer |
| T3 | C |  | Weight of language test score on job offer | recruiters who consider interview <= test |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (2), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of language test score on job offer | recruiters who consider interview <= test |  | main | ✓ |  |  |  | 0.036** | 0.016 |  | Table B.11, col (2), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of language test score on job offer | recruiters who consider interview <= test |  | robustness |  |  |  |  | 0.042** | 0.017 |  | Table B.11, col (1), row Language test score (std.) × AI Interviewer |
| T3 | C |  | Weight of language test score on job offer | recruiters who consider interview > test |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (4), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of language test score on job offer | recruiters who consider interview > test |  | main | ✓ |  |  |  | 0.038 | 0.032 |  | Table B.11, col (4), row Language test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of language test score on job offer | recruiters who consider interview > test |  | robustness |  |  |  |  | 0.045 | 0.031 |  | Table B.11, col (3), row Language test score (std.) × AI Interviewer |
| T3 | C |  | Weight of analytical test score on job offer | recruiters who consider interview <= test |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (2), row Analytical test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of analytical test score on job offer | recruiters who consider interview <= test |  | main | ✓ |  |  |  | 0.006 | 0.017 |  | Table B.11, col (2), row Analytical test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of analytical test score on job offer | recruiters who consider interview <= test |  | robustness |  |  |  |  | -0.001 | 0.018 |  | Table B.11, col (1), row Analytical test score (std.) × AI Interviewer |
| T3 | C |  | Weight of analytical test score on job offer | recruiters who consider interview > test |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (4), row Analytical test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of analytical test score on job offer | recruiters who consider interview > test |  | main | ✓ |  |  |  | 0.031 | 0.031 |  | Table B.11, col (4), row Analytical test score (std.) × AI Interviewer |
| T3 | T1 | C | Weight of analytical test score on job offer | recruiters who consider interview > test |  | robustness |  |  |  |  | 0.026 | 0.032 |  | Table B.11, col (3), row Analytical test score (std.) × AI Interviewer |
| T3 | C |  | Weight of review experience on job offer rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.1, col (2), row Number of applications assigned to recruiter × AI Interviewer |
| T3 | T1 | C | Weight of review experience on job offer rate | Full sample |  | main | ✓ |  |  |  | 0.00007** | 3e-05 |  | Table E.1, col (2), row Number of applications assigned to recruiter × AI Interviewer |
| T4 | C |  | Net promoter score | survey respondents |  | reference | ✓ |  | 8.84 |  |  |  |  | text |
| T4 | T1 | C | Net promoter score | survey respondents |  | main | ✓ |  | 8.97 |  |  |  | 0.25 | text |
| T4 | C |  | Perceived recruiter quality measures | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived recruiter quality measures | survey respondents |  | main | ✓ |  |  |  |  |  | 0.92 | text |
| T4 | C |  | Perceived interview quality measures | survey respondents |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Perceived interview quality measures | survey respondents |  | main | ✓ |  |  |  |  |  | 0.076 | text |
| T4 | C |  | Positive sentiment in open-ended feedback | survey respondents |  | reference | ✓ |  | 52 |  |  |  |  | text |
| T4 | T1 | C | Positive sentiment in open-ended feedback | survey respondents |  | main | ✓ |  | 71 |  |  |  | 0.005 | text |
| T5 | T2 |  | Language test score | applicants in Choice condition |  | reference | ✓ |  | 3.37 |  |  |  |  | Table B.15, col (2), row Has chosen AI |
| T5 | T3 | T2 | Language test score | applicants in Choice condition |  | main | ✓ |  |  |  | -0.170*** | 0.044 |  | Table B.15, col (2), row Has chosen AI |
| T5 | T3 | T2 | Language test score | applicants in Choice condition |  | robustness |  |  |  |  | -0.227*** | 0.04 |  | Table B.15, col (1), row Has chosen AI |
| T5 | T3 | T2 | Language test score | applicants in Choice condition |  | supporting |  |  | 3.14 |  |  |  | p < 0.001 | text |
| T5 | T2 |  | Analytical test score | applicants in Choice condition |  | reference | ✓ |  | 49.82 |  |  |  |  | Table B.15, col (4), row Has chosen AI |
| T5 | T3 | T2 | Analytical test score | applicants in Choice condition |  | main | ✓ |  |  |  | -1.665** | 0.775 |  | Table B.15, col (4), row Has chosen AI |
| T5 | T3 | T2 | Analytical test score | applicants in Choice condition |  | robustness |  |  |  |  | -2.228*** | 0.689 |  | Table B.15, col (3), row Has chosen AI |
| T5 | T3 | T2 | Analytical test score | applicants in Choice condition |  | supporting |  |  | 47.54 |  |  |  | 0.001 | text |
| T5 | T4 |  | Language test score | applicants assigned to or choosing AI |  | reference | ✓ |  | 3.18 |  |  |  |  | Table B.16, panel Panel A, col (2), row Has chosen AI |
| T5 | T3 | T4 | Language test score | applicants assigned to or choosing AI |  | main | ✓ |  |  |  | -0.005 | 0.022 |  | Table B.16, panel Panel A, col (2), row Has chosen AI |
| T5 | T3 | T4 | Language test score | applicants assigned to or choosing AI |  | robustness |  |  |  |  | -0.040* | 0.022 |  | Table B.16, panel Panel A, col (1), row Has chosen AI |
| T5 | T4 |  | Analytical test score | applicants assigned to or choosing AI |  | reference | ✓ |  | 48.62 |  |  |  |  | Table B.16, panel Panel A, col (4), row Has chosen AI |
| T5 | T3 | T4 | Analytical test score | applicants assigned to or choosing AI |  | main | ✓ |  |  |  | -0.686* | 0.376 |  | Table B.16, panel Panel A, col (4), row Has chosen AI |
| T5 | T3 | T4 | Analytical test score | applicants assigned to or choosing AI |  | robustness |  |  |  |  | -1.179*** | 0.374 |  | Table B.16, panel Panel A, col (3), row Has chosen AI |
| T5 | C |  | Language test score | applicants assigned to or choosing human |  | reference | ✓ |  | 3.26 |  |  |  |  | Table B.16, panel Panel B, col (2), row Has chosen human |
| T5 | T2 | C | Language test score | applicants assigned to or choosing human |  | main | ✓ |  |  |  | 0.036 | 0.04 |  | Table B.16, panel Panel B, col (2), row Has chosen human |
| T5 | T2 | C | Language test score | applicants assigned to or choosing human |  | robustness |  |  |  |  | 0.099** | 0.039 |  | Table B.16, panel Panel B, col (1), row Has chosen human |
| T5 | C |  | Analytical test score | applicants assigned to or choosing human |  | reference | ✓ |  | 49.11 |  |  |  |  | Table B.16, panel Panel B, col (4), row Has chosen human |
| T5 | T2 | C | Analytical test score | applicants assigned to or choosing human |  | main | ✓ |  |  |  | -0.091 | 0.713 |  | Table B.16, panel Panel B, col (4), row Has chosen human |
| T5 | T2 | C | Analytical test score | applicants assigned to or choosing human |  | robustness |  |  |  |  | 0.598 | 0.683 |  | Table B.16, panel Panel B, col (3), row Has chosen human |

### Checks: 31 failing, 359 warnings

- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 6): "AI agents autonomously execute a multi-step task"
- **fail** `tasks[0].arms[3].is_agentic` quote_not_found: quote not found in the PDF text (p. 6): "AI agents autonomously execute a multi-step task"
- **fail** `tasks[2].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 6): "AI agents autonomously execute a multi-step task"
- **fail** `tasks[3].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 2): "applicants respond to survey questions about their interview experience"
- **fail** `tasks[3].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "applicants respond to survey questions about their interview experience"
- **fail** `tasks[3].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "applicants respond to survey questions about their interview experience"
- **fail** `tasks[3].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 2): "applicants respond to survey questions about their interview experience"
- **fail** `tasks[3].arms[1].ai_model` quote_not_found: quote not found in the PDF text (p. 2): "applicants respond to survey questions about their interview experience"
- **fail** `tasks[3].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "applicants respond to survey questions about their interview experience"
- **fail** `tasks[3].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "applicants respond to survey questions about their interview experience"
- **fail** `tasks[3].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 2): "applicants respond to survey questions about their interview experience"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 8.7 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 9.73 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 4.98 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 5.89 does not appear in its quote
- **fail** `tasks[0].results[65].stats:mean` number_not_in_quote: mean = 0.217 does not appear in its quote
- **fail** `tasks[0].results[95].stats:mean` number_not_in_quote: mean = 0.388 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 23.992 does not appear in its quote
- **fail** `tasks[1].results[3].stats:mean` number_not_in_quote: mean = 86.265 does not appear in its quote
- **fail** `tasks[1].results[6].stats:mean` number_not_in_quote: mean = 66.946 does not appear in its quote
- **fail** `tasks[2].results[41].effect:effect_value` number_not_in_quote: effect_value = 7e-05 does not appear in its quote
- **fail** `tasks[4].results[0].stats:mean` number_not_in_quote: mean = 3.37 does not appear in its quote
- **fail** `tasks[4].results[4].stats:mean` number_not_in_quote: mean = 49.82 does not appear in its quote
- **fail** `tasks[4].results[8].stats:mean` number_not_in_quote: mean = 3.18 does not appear in its quote
- **fail** `tasks[4].results[11].stats:mean` number_not_in_quote: mean = 48.62 does not appear in its quote
- **fail** `tasks[4].results[14].stats:mean` number_not_in_quote: mean = 3.26 does not appear in its quote
- **fail** `tasks[4].results[17].stats:mean` number_not_in_quote: mean = 49.11 does not appear in its quote
- **fail** `tasks[0].arms` several_baselines: more than one baseline arm
- **fail** `tasks[4].arms` several_baselines: more than one baseline arm
- **fail** `estimates[est_exp_interaction_tab2]` source_cell_mismatch: effect 7e-05 is not printed in the cited cell “0.00007**” (Table E.1, row “Number of applications assigned to recruiter × AI Interviewer”, column “(2)”)
- **fail** `estimates[est_exp_interaction_tab2]` effect_reported_mismatch: effect_value 7e-05 is not in effect_reported “0.00007**”
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 13557 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 40103 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 53660 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0028 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.0026 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.0037 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0023 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.0023 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.0032 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.0022 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.0031 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.0028 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.0026 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.0158 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.0156 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.0219 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.0167 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.0166 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.0194 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.0201 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.0171 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 5 aligned (4 in r2); arms 5 of 5; outcomes 28 of 35
- estimands: 14 in both runs, 48 only here, 55 only in r2
- estimates: 26 stable, 8 with a differing field, 85 without a counterpart in r2, 6 extra in r2 (25 matched by their cell under another estimand)
- design cells equal: study 10/13, tasks 14/16, arms 60/80

Disagreements:

- `study.incentivized`: the runs give 'yes' and 'not_stated'
- `study.focus_topic`: the runs give ('productivity', 'substitute_complement') and ('productivity',)
- `study.focus_dimension`: the runs give ('demand', 'supply') and ('supply',)
- `tasks[0].task_label`: the runs give 'other' and 'persuasion_negotiation'
- `tasks[0].arms[0].sample_expertise`: the runs give 'novice' and 'intermediate'
- `tasks[0].arms[1].sample_expertise`: the runs give 'novice' and 'intermediate'
- `tasks[0].arms[1].ai_model`: the runs give 'AI voice agent' and None
- `tasks[0].arms[1].ai_role`: the runs give 'ai_only' and 'other'
- `tasks[0].arms[2].control_type`: the runs give 'no_ai_concurrent' and None
- `tasks[0].arms[2].sample_expertise`: the runs give 'novice' and 'intermediate'
- `tasks[0].arms[3].sample_expertise`: the runs give 'novice' and 'intermediate'
- `tasks[0].arms[3].ai_model`: the runs give 'AI voice agent' and None
- `tasks[0].arms[3].ai_role`: the runs give 'ai_only' and 'other'
- `tasks[0].results[1]`: estimate est_offer_unc_text: run r2 gives n_obs=None
- `tasks[0].results[2]`: estimate est_offer_unc_tab1: run r2 gives n_obs=52367, effect_value=0.0101, se=0.0026
- `tasks[0].results[7]`: estimate est_start_unc_tab4: run r2 gives mean_ref=0.0571, n_obs=52367, effect_value=0.0102
- `tasks[0].results[11]`: estimate est_ret1_unc_text: run r2 gives n_ref=675, n_treat=2363
- `tasks[0].results[31]`: estimate est_start_cond_text: run r2 gives mean_ref=68.84, mean_treat=73.36
- `tasks[0].results[36]`: estimate est_ret1_cond_text: run r2 gives mean_ref=60.6, mean_treat=64.32
- `tasks[1].task_label`: the runs give 'customer_interaction' and 'persuasion_negotiation'
- `tasks[1].arms[0].sample_expertise`: the runs give 'novice' and 'intermediate'
- `tasks[1].arms[1].sample_expertise`: the runs give 'novice' and 'intermediate'
- `tasks[1].arms[1].ai_model`: the runs give 'AI voice agent' and None
- `tasks[1].arms[1].ai_role`: the runs give 'none' and 'other'
- `tasks[1].arms[1].is_agentic`: the runs give None and True
- `tasks[2].arms[1].ai_model`: the runs give 'AI voice agent' and None
- `tasks[2].results[3]`: estimate est_sent_text: run r2 gives mean_ref=38, mean_treat=28
- `tasks[3].arms[0].sample_expertise`: the runs give 'novice' and 'intermediate'
- `tasks[3].arms[1].sample_expertise`: the runs give 'novice' and 'intermediate'
- `tasks[3].arms[1].ai_model`: the runs give 'AI voice agent' and None
- `tasks[3].arms[1].ai_role`: the runs give 'none' and 'other'
- `tasks[3].arms[1].is_agentic`: the runs give None and True
- `tasks[3].results[5]`: estimate est_surv_int_text: run r2 gives p_value=0.65
- `tasks`: 5 tasks in the primary run, 4 in run r2
