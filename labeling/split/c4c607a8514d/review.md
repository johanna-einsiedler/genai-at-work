# Split extraction, a trial — Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews (c4c607a8514d)

Four passes run 2026-11-18 00:47 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 323,578 input and 156,943 output tokens, about $2.53. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Automated Job Interviews | Applicants for customer service jobs have their job interview conducted by a human recruiter or an AI voice agent, or choose between them. Recruiters then evaluate the interview and post-test scores (language and analytical, measured unaided) to make hiring decisions. Job performance (average handle time, quality assurance, customer satisfaction) of hired applicants is also measured later as unaided work. | 67,056 eligible applicants for entry-level customer service jobs in the Philippines | p. 2 ✓ “Applicants who pass an initial screening are randomly assigned to be interviewed by a human recruiter ( Human interviewer condition) or by an AI voice agent ( AI interviewer).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human Interviewer | Assigned to be interviewed by a human recruiter following structured guidelines. | Applicants assigned to human interview | 13557 | p. 14 ✓ “13,557 applications (20.22%) were randomized into the Human Interviewer condition” | p. 13 ✓ “In the Human Interviewer condition, applicants are interviewed by a human recruiter.” |
| T1 | T1 |  |  | AI Interviewer | Assigned to be interviewed by an AI voice agent following the same structured guidelines. | Applicants assigned to AI interview | 40103 | p. 14 ✓ “40,103 applications (59.81%) were randomized into the AI Interviewer condition” | p. 13 ✓ “In the AI Interviewer condition, applicants are instead interviewed by an AI voice agent.” |
| T2 | T1 |  |  | Choice of Interviewer | Offered the choice between a human recruiter and the AI voice agent upon receiving the interview invitation. | Applicants allowed to choose their interviewer | 13396 | p. 14 ✓ “13,396 (19.98%) into the Choice of Interviewer condition” | p. 13 ✓ “Lastly, in theChoice of Interviewercondition, applicants can choose whether a human or an AI voice agent will interview them.” |
| C2 | T1 | yes | none | Descriptive baseline for Choice | None (dummy reference for descriptive outcome) | Applicants allowed to choose their interviewer |  |  | p. 36 ✓ “in both modes, most applicants prefer to interview with an AI voice agent instead of a human recruiter.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_offer | Received job offer | Percentage | up | labour_market |  | employment_hiring | worker | Recruiter's decision in the system | p. 22 ✓ “whether an application led to a job offer” |
| o_start | Started job | Percentage | up | labour_market |  | employment_hiring | worker | Company records | p. 16 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job” |
| o_ret_1m | Employed after one month | Percentage | up | labour_market |  | employment_hiring | worker | Company records | p. 16 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” |
| o_ret_2m | Employed after two months | Percentage | up | labour_market |  | employment_hiring | worker | Company records | p. 17 ✓ “the likelihood that applicants are still employed is 19% higher after two months” |
| o_ret_3m | Employed after three months | Percentage | up | labour_market |  | employment_hiring | worker | Company records | p. 17 ✓ “the likelihood that applicants are still employed is... 18% higher after three months” |
| o_ret_4m | Employed after four months | Percentage | up | labour_market |  | employment_hiring | worker | Company records | p. 17 ✓ “the likelihood that applicants are still employed is... 19% higher after four months” |
| o_accept | Accepted job offer | Percentage | up | labour_market |  | employment_hiring | worker | Applicant response to offer | p. 34 ✓ “In total, of the 6,319 job offers made, applicants accepted 5,854, implying a 92.64% acceptance rate.” |
| o_vol_sep | Voluntary separation fraction | Percentage | neutral | labour_market |  | employment_hiring | worker | Reason for separation in company records | p. 18 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” |
| o_topics_cov | Percentage of topics covered | Percentage | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | NLP analysis of transcript | p. 23 ✓ “the percentage of topics covered, i.e., how many out of all topics the recruiter covered” |
| o_topic_order | Correlation actual with guideline topic order | Kendall's tau | up | performance | other | productivity_quality | output | NLP analysis of transcript sequence | p. 23 ✓ “the correlation of the actual with guideline topic order (using Kendall’s τ), measuring how closely recruiters followed the guideline topic order” |
| o_sim_quest | Similarity actual with guideline questions | Cosine similarity | up | performance | other | productivity_quality | output | NLP text embedding distance | p. 23 ✓ “the similarity of the actual with guideline questions, measuring how closely recruiters phrased questions following the guidelines.” |
| o_dist_quest | Distance between average and actual recruiter question | Distance score | down | performance | other | productivity_quality | output | NLP text embedding distance | p. 24 ✓ “we compute the distance between each recruiter’s question embedding and the centroid embedding of all recruiters for that topic” |
| o_followup | Likelihood that interviewer next move is follow-up question | Percentage | neutral | behaviour |  | other | output | NLP analysis of conversational moves | p. 27 ✓ “the likelihood that an interviewer poses an Adaptive follow-up question depending on whether the applicant’s response showed a specificity deficit or a substantive deficit.” |
| o_info_elements | Mean number of unique information elements elicited per interview | Count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | NLP analysis of transcript | p. 26 ✓ “number of unique information elements elicited, which measures the number of distinct information elements for which the interview collected sufficient information.” |
| o_vocab_rich | Vocabulary richness score | Score | up | performance | rating | productivity_quality | worker | NLP analysis of transcript | p. 28 ✓ “(1) vocabulary richness” |
| o_syn_comp | Syntactic complexity score | Score | up | performance | rating | productivity_quality | worker | NLP analysis of transcript | p. 28 ✓ “(2) syntactic complexity” |
| o_disc_mark | Discourse marker frequency | Frequency | neutral | performance | throughput | productivity_time | worker | NLP analysis of transcript | p. 28 ✓ “(3) frequency of discourse markers (sequential, causal, and clarifying words)” |
| o_ls_match | Linguistic style match Index | Index | neutral | performance | other | productivity_quality | worker | NLP analysis of transcript | p. 28 ✓ “(8) an index of linguistic style matching between the interviewer and the applicant.” |
| o_filler | Filler word frequency | Frequency | down | performance | throughput | productivity_time | worker | NLP analysis of transcript | p. 28 ✓ “(4) frequency of filler words” |
| o_num_quest | Number of questions by applicant | Count | neutral | behaviour |  | other | worker | NLP analysis of transcript | p. 28 ✓ “(7) the number of questions posed by the applicant.” |
| o_backchannel | Backchannel cue frequency | Frequency | down | performance | throughput | productivity_time | worker | NLP analysis of transcript | p. 28 ✓ “(5) frequency of backchannel cues (short cues indicating attention or agreement).” |
| o_exchanges | Number of exchanges interviewer-applicant | Count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | NLP analysis of transcript | p. 28 ✓ “(6) the number of exchanges between the interviewer and the applicant” |
| o_int_score | Interview score | 1 to 3 scale | up | performance | rating | productivity_quality | output | Recruiter's rating | p. 30 ✓ “we observe the interview score (1,2,3) with which a recruiter rated an applicant’s interview performance.” |
| o_int_sent | Sentiment of interview justification (positive) | Percentage | up | performance | rating | productivity_quality | output | NLP sentiment analysis | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” |
| o_comprehensive | Interview is comprehensive | Percentage | up | performance | pass_rate | productivity_quality | output | NLP analysis of transcript | p. 83 ✓ “We find that the largest share of interviews is classified as comprehensive interviews” |
| o_screen_out | Interview resulted in Screen-out | Percentage | down | performance | error_count | productivity_quality | output | NLP analysis of transcript | p. 83 ✓ “In total, 7% of AI and 25% of human interviews are Screen-outs, in which the interview is ended by the recruiter because the applicant does not meet certain requirements.” |
| o_disengaged | Interview resulted in Disengaged interaction | Percentage | down | behaviour |  | other | output | NLP analysis of transcript | p. 83 ✓ “Instances of Disengaged interactions, where applicants are unresponsive, distracted, or disinterested” |
| o_nps | Net promoter score | 1-10 scale | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 34 ✓ “the NPS – how applicants rate their propensity to recommend the recruiting firm to a friend” |
| o_rec_know_comp | Perceived recruiter knowledgeable about the company | Score | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 35 ✓ “how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm” |
| o_rec_know_role | Perceived recruiter knowledgeable about the role | Score | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 37 ✓ “how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm” |
| o_time_valued | Perceived time was valued | Score | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 35 ✓ “the extent to which applicants felt their time was valued by the recruiter” |
| o_quest_rel | Perceived relevance of interview questions | Score | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 35 ✓ “the perceived relevance of the interview questions, with applicants rating the AI voice agent as asking slightly more relevant questions” |
| o_rec_qual_idx | Perceived recruiter quality index | Index | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 35 ✓ “The index of perceived recruiter quality, which averages the individual items” |
| o_stress | Interview perceived as stressful | Score | down | subjective |  | secondary_outcome | worker | Applicant survey | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful” |
| o_comfort | Interview perceived as comfortable | Score | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful and more comfortable” |
| o_natural | Interview perceived as natural | Score | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 35 ✓ “applicants rate the interview experience with the AI voice agent as significantly less natural” |
| o_int_qual_idx | Perceived interview quality index | Index | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 35 ✓ “index of perceived interview quality for human-led interviews than for AI-led interviews” |
| o_flow | Perceived follow-up flow | Score | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 35 ✓ “asked about the follow-up flow and the frequency of feedback, the applicants in both treatments rate their experience similarly” |
| o_freq_feed | Perceived frequency of feedback | Score | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 35 ✓ “asked about the follow-up flow and the frequency of feedback, the applicants in both treatments rate their experience similarly” |
| o_fairness | Perceived fairness of interview | Score | up | subjective |  | secondary_outcome | worker | Applicant survey | p. 35 ✓ “asked to rate the fairness of their interview, applicants rate it similarly across both treatments” |
| o_open_pos | Positive sentiment in open-ended feedback | Percentage | up | subjective |  | secondary_outcome | worker | NLP sentiment analysis of survey | p. 37 ✓ “the likelihood that applicants express a positive sentiment is higher in the 23The analysis was conducted on” |
| o_choice_ai | Choice of Interviewer (AI = 1) | Binary | neutral | behaviour |  | adoption_usage | worker | Applicant choice in system | p. 36 ✓ “in both modes, most applicants prefer to interview with an AI voice agent instead of a human recruiter.” |
| o_offer_rate_recruiter | Average job offer rate (%) | Percentage | neutral | labour_market |  | employment_hiring | worker | Recruiter's decision in the system | p. 33 ✓ “we calculate the average offer rate of each recruiter, separately for the Human Interviewer and AI Interviewer conditions.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o_offer | Full sample |  | ai_vs_no_ai |  | Figure 1, Table B.5, Table B.10 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Full sample | p. 16 ✓ “applicants interviewed by the AI voice agent have a 1.03 percentage point, or 12%, higher likelihood of receiving a job offer” |
| e2 | T1 | T1 vs C | o_start | Full sample |  | ai_vs_no_ai |  | Figure 1, Table B.5 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Started job, for Full sample | p. 16 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job” |
| e3 | T1 | T1 vs C | o_ret_1m | Full sample |  | ai_vs_no_ai |  | Figure 1, Table B.5 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after one month, for Full sample | p. 16 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” |
| e4 | T1 | T1 vs C | o_ret_2m | Full sample |  | ai_vs_no_ai |  | Figure 1, Table B.5 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after two months, for Full sample | p. 17 ✓ “the likelihood that applicants are still employed is 19% higher after two months” |
| e5 | T1 | T1 vs C | o_ret_3m | Full sample |  | ai_vs_no_ai |  | Figure 1, Table B.5 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after three months, for Full sample | p. 17 ✓ “the likelihood that applicants are still employed is... 18% higher after three months” |
| e6 | T1 | T1 vs C | o_ret_4m | Full sample |  | ai_vs_no_ai |  | Figure 1, Table B.5 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after four months, for Full sample | p. 17 ✓ “the likelihood that applicants are still employed is... 19% higher after four months” |
| e7 | T1 | T1 vs C | o_start | Applicants who accepted an offer |  | ai_vs_no_ai |  | Table B.6, Figure A.3 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Started job, for Applicants who accepted an offer | p. 17 ✓ “Among applicants who accepted an offer, 68.84% inHuman Interviewer and 73.36% in AI Interviewer successfully start their job.” |
| e8 | T1 | T1 vs C | o_ret_1m | Applicants who accepted an offer |  | ai_vs_no_ai |  | Table B.6, Figure A.3 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after one month, for Applicants who accepted an offer | p. 17 ✓ “After one month, 60.60% and 64.32%, respectively, are still employed.” |
| e9 | T1 | T1 vs C | o_ret_2m | Applicants who accepted an offer |  | ai_vs_no_ai |  | Table B.6, Figure A.3 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after two months, for Applicants who accepted an offer | p. 18 ✓ “after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed” |
| e10 | T1 | T1 vs C | o_ret_3m | Applicants who accepted an offer |  | ai_vs_no_ai |  | Table B.6, Figure A.3 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after three months, for Applicants who accepted an offer | p. 18 ✓ “after three months, these numbers are 53.71% and 56.96%” |
| e11 | T1 | T1 vs C | o_ret_4m | Applicants who accepted an offer |  | ai_vs_no_ai |  | Table B.6, Figure A.3 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after four months, for Applicants who accepted an offer | p. 18 ✓ “after four months, they are 53.26% and 56.60%” |
| e12 | T1 | T1 vs C | o_accept | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Accepted job offer, for Full sample | p. 5 ✓ “Applicants accept job offers with similar likelihoods in the AI Interviewer condition relative to the Human Interviewer condition.” |
| e13 | T1 | T1 vs C | o_vol_sep | Hired applicants |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Voluntary separation fraction, for Hired applicants | p. 18 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” |
| e14 | T1 | T1 vs C | o_topics_cov | Full sample |  | ai_vs_no_ai |  | Figure 2, Figure A.4 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Percentage of topics covered, for Full sample | p. 23 ✓ “we find that an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference” |
| e15 | T1 | T1 vs C | o_topic_order | Full sample |  | ai_vs_no_ai |  | Figure 2, Figure A.4 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Correlation actual with guideline topic order, for Full sample | p. 23 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer” |
| e16 | T1 | T1 vs C | o_sim_quest | Full sample |  | ai_vs_no_ai |  | Figure 2, Figure A.4 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Similarity actual with guideline questions, for Full sample | p. 23 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer, again a significant difference” |
| e17 | T1 | T1 vs C | o_dist_quest | Full sample |  | ai_vs_no_ai |  | Table B.8 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Full sample | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| e18 | T1 | T1 vs C | o_followup | Responses with no specificity deficit |  | ai_vs_no_ai |  | Figure 3, Figure A.6 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for Responses with no specificity deficit | p. 27 ✓ “human interviewers have a significantly higher Adaptive follow-up rate for answers classified as sufficient” |
| e19 | T1 | T1 vs C | o_followup | Responses with a specificity deficit |  | ai_vs_no_ai |  | Figure 3, Figure A.6 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for Responses with a specificity deficit | p. 27 ✓ “For insufficient answers, we find no difference between AI and human interviewers for substantive deficit (p = 0.69), and only a small, albeit statistically significant, difference for specificity deficit” |
| e20 | T1 | T1 vs C | o_followup | Responses with no substantive deficit |  | ai_vs_no_ai |  | Figure 3, Figure A.6 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for Responses with no substantive deficit | p. 27 ✓ “human interviewers have a significantly higher Adaptive follow-up rate for answers classified as sufficient” |
| e21 | T1 | T1 vs C | o_followup | Responses with a substantive deficit |  | ai_vs_no_ai |  | Figure 3, Figure A.6 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for Responses with a substantive deficit | p. 27 ✓ “For insufficient answers, we find no difference between AI and human interviewers for substantive deficit” |
| e22 | T1 | T1 vs C | o_info_elements | Full sample |  | ai_vs_no_ai |  | Figure 3, Figure A.5 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Mean number of unique information elements elicited per interview, for Full sample | p. 27 ✓ “the AI voice agent elicits significantly more unique information elements, both at the initial stage and when including the adaptive stage” |
| e23 | T1 | T1 vs C | o_vocab_rich | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Vocabulary richness score, for Full sample | p. 29 ✓ “the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| e24 | T1 | T1 vs C | o_syn_comp | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Syntactic complexity score, for Full sample | p. 29 ✓ “the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| e25 | T1 | T1 vs C | o_disc_mark | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Discourse marker frequency, for Full sample | p. 29 ✓ “the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| e26 | T1 | T1 vs C | o_ls_match | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Linguistic style match Index, for Full sample | p. 29 ✓ “the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| e27 | T1 | T1 vs C | o_filler | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Filler word frequency, for Full sample | p. 29 ✓ “the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| e28 | T1 | T1 vs C | o_num_quest | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Number of questions by applicant, for Full sample | p. 29 ✓ “the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| e29 | T1 | T1 vs C | o_backchannel | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Backchannel cue frequency, for Full sample | p. 29 ✓ “the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| e30 | T1 | T1 vs C | o_exchanges | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Number of exchanges interviewer-applicant, for Full sample | p. 29 ✓ “the average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance” |
| e31 | T1 | T1 vs C | o_int_score | Full sample |  | ai_vs_no_ai |  | Figure A.8 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview score, for Full sample | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference” |
| e32 | T1 | T1 vs C | o_int_score | Walk-in mode |  | ai_vs_no_ai |  | Figure A.8 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview score, for Walk-in mode | p. 30 ✓ “We find that higher scores inAI Interviewer are driven exclusively by a higher frequency of score 2 rather than score 1” |
| e33 | T1 | T1 vs C | o_int_score | Remote mode |  | ai_vs_no_ai |  | Figure A.8 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview score, for Remote mode | p. 30 ✓ “We find that higher scores inAI Interviewer are driven exclusively by a higher frequency of score 2 rather than score 1” |
| e34 | T1 | T1 vs C | o_int_sent | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Sentiment of interview justification (positive), for Full sample | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” |
| e35 | T1 | T1 vs C | o_comprehensive | Full sample |  | ai_vs_no_ai |  | Figure A.7, Table B.17 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview is comprehensive, for Full sample | p. 83 ✓ “In total, 42% of interviews conducted by the AI voice agent and 39% of interviews conducted by a human recruiter are classified in this way.” |
| e36 | T1 | T1 vs C | o_screen_out | Full sample |  | ai_vs_no_ai |  | Figure A.7 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview resulted in Screen-out, for Full sample | p. 83 ✓ “In total, 7% of AI and 25% of human interviews are Screen-outs, in which the interview is ended by the recruiter because the applicant does not meet certain requirements.” |
| e37 | T1 | T1 vs C | o_disengaged | Full sample |  | ai_vs_no_ai |  | Figure A.7 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview resulted in Disengaged interaction, for Full sample | p. 83 ✓ “Instances of Disengaged interactions, where applicants are unresponsive, distracted, or disinterested, account for 12% and 9% of interviews, respectively” |
| e38 | T1 | T1 vs C | o_nps | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Net promoter score, for Full sample | p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” |
| e39 | T1 | T1 vs C | o_rec_know_comp | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived recruiter knowledgeable about the company, for Full sample | p. 35 ✓ “there were no significant differences in how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm” |
| e40 | T1 | T1 vs C | o_rec_know_role | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived recruiter knowledgeable about the role, for Full sample | p. 37 ✓ “there were no significant differences in how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm” |
| e41 | T1 | T1 vs C | o_time_valued | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived time was valued, for Full sample | p. 35 ✓ “there were no significant differences in... the extent to which applicants felt their time was valued by the recruiter” |
| e42 | T1 | T1 vs C | o_quest_rel | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived relevance of interview questions, for Full sample | p. 35 ✓ “The only notable difference is in the perceived relevance of the interview questions, with applicants rating the AI voice agent as asking slightly more relevant questions” |
| e43 | T1 | T1 vs C | o_rec_qual_idx | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived recruiter quality index, for Full sample | p. 35 ✓ “The index of perceived recruiter quality, which averages the individual items, also shows no difference between treatments” |
| e44 | T1 | T1 vs C | o_stress | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview perceived as stressful, for Full sample | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful” |
| e45 | T1 | T1 vs C | o_comfort | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview perceived as comfortable, for Full sample | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful and more comfortable” |
| e46 | T1 | T1 vs C | o_natural | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview perceived as natural, for Full sample | p. 35 ✓ “applicants rate the interview experience with the AI voice agent as significantly less natural” |
| e47 | T1 | T1 vs C | o_int_qual_idx | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived interview quality index, for Full sample | p. 35 ✓ “This results in a higher index of perceived interview quality for human-led interviews than for AI-led interviews” |
| e48 | T1 | T1 vs C | o_flow | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived follow-up flow, for Full sample | p. 35 ✓ “asked about the follow-up flow and the frequency of feedback, the applicants in both treatments rate their experience similarly” |
| e49 | T1 | T1 vs C | o_freq_feed | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived frequency of feedback, for Full sample | p. 35 ✓ “asked about the follow-up flow and the frequency of feedback, the applicants in both treatments rate their experience similarly” |
| e50 | T1 | T1 vs C | o_fairness | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived fairness of interview, for Full sample | p. 35 ✓ “asked to rate the fairness of their interview, applicants rate it similarly across both treatments” |
| e51 | T1 | T1 vs C | o_open_pos | Full sample |  | ai_vs_no_ai |  |  | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Positive sentiment in open-ended feedback, for Full sample | p. 37 ✓ “the likelihood that applicants express a positive sentiment is higher in the 23The analysis was conducted on” |
| e52 | T1 | T1 vs C | o_offer | By interview score (std.) |  | interaction |  | Table 2, Table B.10 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for By interview score (std.) | p. 31 ✓ “The language score is significantly more predictive of offers in AI Interviewer, while the interview score is significantly less predictive.” |
| e53 | T1 | T1 vs C | o_offer | By language test score (std.) |  | interaction |  | Table 2, Table B.10 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for By language test score (std.) | p. 31 ✓ “The language score is significantly more predictive of offers in AI Interviewer, while the interview score is significantly less predictive.” |
| e54 | T1 | T1 vs C | o_offer | By analytical test score (std.) |  | interaction |  | Table 2, Table B.10 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for By analytical test score (std.) | p. 31 ✓ “The language score is significantly more predictive of offers in AI Interviewer, while the interview score is significantly less predictive.” |
| e55 | T1 | T1 vs C | o_offer | Recruiters who consider interview <= test (survey), by interview score (std.) |  | interaction |  | Table B.11 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview <= test (survey), by interview score (std.) | p. 33 ✓ “We indeed find that the interaction of treatment with interview score is more negative (and only statistically significant) for recruiters who consider the interview as more important than the standardized scores.” |
| e56 | T1 | T1 vs C | o_offer | Recruiters who consider interview <= test (survey), by language test score (std.) |  | interaction |  | Table B.11 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview <= test (survey), by language test score (std.) | p. 33 ✓ “We indeed find that the interaction of treatment with interview score is more negative (and only statistically significant) for recruiters who consider the interview as more important than the standardized scores.” |
| e57 | T1 | T1 vs C | o_offer | Recruiters who consider interview <= test (survey), by analytical test score (std.) |  | interaction |  | Table B.11 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview <= test (survey), by analytical test score (std.) | p. 33 ✓ “We indeed find that the interaction of treatment with interview score is more negative (and only statistically significant) for recruiters who consider the interview as more important than the standardized scores.” |
| e58 | T1 | T1 vs C | o_offer | Recruiters who consider interview > test (survey), by interview score (std.) |  | interaction |  | Table B.11 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview > test (survey), by interview score (std.) | p. 33 ✓ “We indeed find that the interaction of treatment with interview score is more negative (and only statistically significant) for recruiters who consider the interview as more important than the standardized scores.” |
| e59 | T1 | T1 vs C | o_offer | Recruiters who consider interview > test (survey), by language test score (std.) |  | interaction |  | Table B.11 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview > test (survey), by language test score (std.) | p. 33 ✓ “We indeed find that the interaction of treatment with interview score is more negative (and only statistically significant) for recruiters who consider the interview as more important than the standardized scores.” |
| e60 | T1 | T1 vs C | o_offer | Recruiters who consider interview > test (survey), by analytical test score (std.) |  | interaction |  | Table B.11 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview > test (survey), by analytical test score (std.) | p. 33 ✓ “We indeed find that the interaction of treatment with interview score is more negative (and only statistically significant) for recruiters who consider the interview as more important than the standardized scores.” |
| e61 | T1 | T2 vs C2 | o_choice_ai | By perceived impact of AI on applicant |  | association |  | Table B.14 | In Automated Job Interviews, Choice of Interviewer versus Descriptive baseline for Choice on Choice of Interviewer (AI = 1), for By perceived impact of AI on applicant | p. 37 ✓ “Regressing the interview choice on the survey item, we find that the item predicts the choices” |
| e62 | T1 | T1 vs C | o_offer_rate_recruiter | By number of applications assigned to recruiter |  | interaction |  | Table E.1 | In Automated Job Interviews, AI Interviewer versus Human Interviewer on Average job offer rate (%), for By number of applications assigned to recruiter | p. 88 ✓ “Hence, the negative association of the number of applications with offer rates is less pronounced in the AI Interviewer condition relative to the Human Interviewer condition.” |

## b. The exhibits as printed

### Table 1 (p. 22) — Job performance of applicants hired

Cells found on the page: 31/31 (table_cells).

| Dependent variable: | Average handle time (minutes) (1) | Average handle time (minutes) (2) | Quality assurance (0-100) (3) | Quality assurance (0-100) (4) | Customer satisfaction (0-100) (5) | Customer satisfaction (0-100) (6) |
|---|---|---|---|---|---|---|
| AI Interviewer | 1.519 | 1.332 | -0.293 | -0.318 | 1.618 | 1.444 |
| AI Interviewer (SE) | (1.027) | (1.005) | (0.535) | (0.516) | (0.990) | (0.971) |
| Dependent variable mean | 23.992 | 23.992 | 86.265 | 86.265 | 66.946 | 66.946 |
| Observations | 7,560 | 7,560 | 4,512 | 4,512 | 3,877 | 3,877 |
| R2 | 0.295 | 0.303 | 0.361 | 0.380 | 0.450 | 0.470 |
| Client FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Month & tenure FE | – | Yes | – | Yes | – | Yes |

*Notes:* The table shows OLS estimates of differences in worker job performance by treatment condition. AI interviewer is an indicator equal to one if the interview leading to the hiring of the worker was AI-led, and zero if it was human-led. The dependent variable in columns (1)-(2) denotes the time (in minutes) a worker spent handling a customer service request, averaged across a month among all requests handled by the worker. The dependent variable in (3)-(4) is a monthly quality assurance score (from 0 to 100) by the employer about the worker, where higher scores indicate better performance by the worker. The dependent variable in (5)-(6) is satisfaction reported by customers for requests handled by a worker (from 0 to 100), averaged across a month. Observations for this regression are at the worker-month level, and all standard errors are clustered at the worker level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 2 (p. 34) — Predicting job offer decisions of recruiters

Cells found on the page: 31/31 (table_cells).

| Dependent variable: | Job Offer Made (1) | Job Offer Made (2) |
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

*Notes:* The table shows OLS estimates predicting job offer decisions of recruiters using standardized test scores and interview scores. The dependent variable is a dummy equal to one if an application led to a job offer. Test scores are standardized. “AI Interviewer” is a dummy equal to one if the application was in the AI Interviewer condition, and zero if the application was in the Human Interviewer condition. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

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

*Notes:* Distribution of client firm industries for which the company is hiring customer service representatives.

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

*Notes:* Columns (1) - (3) display mean values of variables for the three treatments. “Source is referral” and “Source is digital ad” are binary variables equal to one if the applicant applied through a referral or a digital job advertisement, respectively. Columns (4) - (6) display p-values obtained using pairwise t-tests (variable “Initial engagement score”) or proportion tests (all other variables).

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

*Notes:* The table shows OLS estimates analyzing the treatment effect of receiving an AI voice agent instead of a human recruiter in an interview on several recruitment outcome variables. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are either clustered at the applicant level (“App.“ in row “Clustering”) or recruiter level (“Rec”). Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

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

*Notes:* The table shows OLS estimates analyzing the treatment effect of receiving an AI voice agent instead of a human recruiter in an interview on several recruitment outcome variables. The sample is restricted to those applicants who accepted a job offer. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are either clustered at the applicant level (“App.“ in row “Clustering”) or recruiter level (“Rec”). Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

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

*Notes:* The table shows OLS estimates analyzing the predictive power of interview variables on job offer decisions in the Human Interviewer condition. The dependent variable is an indicator equal to one if an application leads to a job offer, and zero otherwise. “Interview score by recruiter” is the 1,2,3 score that recruiters assign to applicants’ interview performance, with higher values indicating higher performance. “Sentiment of interview text assessment by recruiter” is a 1, 0, -1 coded variable indicating whether the sentiment of the text with which recruiters describe applicants’ interview performance is positive, neutral or negative, respectively. In columns (2) and (4), we additionally include control variables, fixed effects, and applicants’ test scores in the standardized language and analytical test. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.8 (p. 61) — Treatment differences in the distance between average and actual recruiter question

Cells found on the page: 60/60 (table_cells).

| Topic | % of interviews covered (1) | AI Interviewer distance score (2) | Human Interviewer distance score (3) | H0: (2) = (3) p-value (4) |
|---|---|---|---|---|
| Introduction | 99.5% | 0.103 | 0.217 | p < 0.001 |
| Source verification | 2.1% | 0.486 | 0.364 | p < 0.001 |
| Location and commute | 65.7% | 0.166 | 0.288 | p < 0.001 |
| Motivation & attrition risks – Motivation and goals | 58.4% | 0.091 | 0.332 | p < 0.001 |
| Motivation & attrition risks – Shifting schedule | 56.9% | 0.046 | 0.189 | p < 0.001 |
| Motivation & attrition risks – Age verification | 55.8% | 0.041 | 0.330 | p < 0.001 |
| Motivation & attrition risks – Training | 51.0% | 0.027 | 0.248 | p < 0.001 |
| Motivation & attrition risks – Planned vacation | 52.2% | 0.031 | 0.101 | p < 0.001 |
| Motivation & attrition risks – Other | 55.4% | 0.118 | 0.341 | p < 0.001 |
| Education verification | 53.8% | 0.089 | 0.187 | p < 0.001 |
| Compensation expectations | 53.2% | 0.035 | 0.208 | p < 0.001 |
| Employment history | 54.3% | 0.141 | 0.272 | p < 0.001 |
| Re-hire eligibility check | 64.2% | 0.041 | 0.270 | p < 0.001 |
| Availability | 52.2% | 0.099 | 0.276 | p < 0.001 |
| Data verification | 51.7% | 0.095 | 0.254 | p < 0.001 |
| Needs assessment | 0.50% | 0.462 | 0.360 | p < 0.05 |
| Profiling | 8.3% | 0.283 | 0.445 | p < 0.001 |
| Further procedure | 49.4% | 0.064 | 0.326 | p < 0.001 |
| Wrap-up & referrals – Referral | 0.3% | 0.412 | 0.341 | p > 0.10 |
| Wrap-up & referrals – Closing | 65.6% | 0.191 | 0.301 | p < 0.001 |

*Notes:* P-values are obtained from pairwise t-tests and adjusted for multiple hypothesis testing using the Bonferroni correction.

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

*Notes:* The table shows OLS estimates predicting applicant outcomes with interview-process measures. Panel A includes the interview-average specificity deficit and substantive response deficit across applicant responses. Panel B includes the number of unique information elements elicited during the interviews. “Received job offer” is an indicator equal to one if an applicant received a job offer. “30-day retention” is an indicator equal to one if the applicant met the 30-day retention threshold. All columns include an applicant’s gender, source of application, pre-treatment engagement score, and whether the applicant previously applied to any firm job posting, as well as week, recruiter, application site, and job posting fixed effects. Treatment is not included as a regressor. An observation is an application. Standard errors in parentheses are clustered at the applicant level in Columns (1) and (3), and at the recruiter level in Columns (2) and (4), in each panel. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.10 (p. 63) — Predicting job offer decisions of recruiters in the full sample

Cells found on the page: 31/31 (table_cells).

| Dependent variable: | Job Offer Made (1) | Job Offer Made (2) |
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

*Notes:* The table shows OLS estimates predicting job offer decisions of recruiters using standardized test scores and interview scores. The dependent variable is a dummy equal to one if an application led to a job offer. Test scores are standardized. “AI Interviewer” is a dummy equal to one if the application was in the AI Interviewer condition, and zero if the application was in the Human Interviewer condition. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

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

*Notes:* The table shows OLS estimates predicting job offer decisions of recruiters using standardized test scores and interview scores. The dependent variable is an indicator variable equal to one if an application led to a job offer. Test scores are standardized. “AI Interviewer” is an indicator variable equal to one if the application was in the AI Interviewer condition, and zero if the application was in the Human Interviewer condition. We split the sample by recruiters who state in the recruiter survey that interview scores are equally or less important than the test scores for offer decisions (columns (1)-(2)) and recruiters who state that interview scores are more important (columns (3)-(4)). Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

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

*Notes:* Columns (1) and (2) display mean values of the survey variables depending on the time in the recruitment process when the survey was sent to applicants. Column (3) displays p-values obtained using a t-test.

### Table B.14 (p. 66) — Predicting applicants’ interviewer choices

Cells found on the page: 9/9 (table_cells).

| Dependent variable: | Choice of Interviewer (AI = 1) (1) | Choice of Interviewer (AI = 1) (2) |
|---|---|---|
| Perceived impact of AI on applicant (direction) | 0.058 | 0.108 ** |
| Perceived impact of AI on applicant (direction) (SE) | (0.040) | (0.043) |
| Controls and fixed effects | – | Yes |
| Observations | 186 | 177 |
| R2 | 0.011 | 0.241 |

*Notes:* The table shows OLS estimates predicting applicants’ interviewer choices in the Choice of interviewer treatment using their survey responses. The outcome variable is an indicator variable equal to one if an applicant chose the AI interviewer and zero otherwise. Higher values of “Perceived impact of AI on applicant” indicate a more positive impact of AI on applicants themselves. Controls include an applicant’s gender, source of application, and pre-treatment engagement score. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an applicant. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.15 (p. 67) — Differences in test scores depending on applicants’ choice of interviewer

Cells found on the page: 21/21 (table_cells).

| Dependent variable: | Language test score (1-6) (1) | Language test score (1-6) (2) | Analytical test score (0-100) (3) | Analytical test score (0-100) (4) |
|---|---|---|---|---|
| Has chosen AI | -0.227*** | -0.170*** | -2.228*** | -1.665** |
| Has chosen AI (SE) | (0.040) | (0.044) | (0.689) | (0.775) |
| Mean DV when human is chosen | 3.37 | 3.37 | 49.77 | 49.82 |
| Controls and fixed effects | – | Yes | – | Yes |
| Observations | 3,377 | 3,318 | 3,435 | 3,374 |
| R2 | 0.009 | 0.046 | 0.003 | 0.036 |

*Notes:* The table shows OLS estimates predicting applicants’ test scores using their interviewer choice. “Has chosen AI” is an indicator variable equal to one if an applicant in the Choice of Interviewer condition chose the AI voice agent and zero if they chose the human interviewer. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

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

*Notes:* The table shows OLS estimates predicting applicants’ test scores using their interviewer choice. In Panel A, “Has chosen AI” is an indicator variable equal to one if an application was in the Choice of Interviewer condition and the applicant chose the AI voice agent and zero if the application was in the AI interviewer condition instead, where applicants were interviewed by the AI voice agent without a choice. In Panel B, “Has chosen human” is an indicator variable equal to one if an application was in the Choice of Interviewer condition and the applicant chose the human interviewer and zero if the application was in the Human interviewer condition instead, where applicants were interviewed by a human recruiter without a choice. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table B.17 (p. 69) — Treatment differences on transcript data

Cells found on the page: 11/11 (table_cells).

| Dependent variable: | Interview is comprehensive (1) | Interview is comprehensive (2) |
|---|---|---|
| Direct AI Interview | 0.0299*** | 0.0482*** |
| Direct AI Interview (SE) | (0.0116) | (0.0099) |
| Mean DV in Human Interviewer | 0.3879 | 0.3880 |
| Controls and fixed effects | – | Yes |
| Observations | 29,221 | 28,785 |
| R2 | 0.0002 | 0.2086 |

*Notes:* The table shows OLS estimates analyzing treatment differences between receiving an AI voice agent instead of a human recruiter in an interview on the type of interview. The dependent variable is an indicator variable equal to one if the interview is classified as Comprehensive interview and zero otherwise. Comprehensive interview means it opens and closes organically and covers at least eight canonical topics. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table D.1 (p. 84) — Transcript type classification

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

### Table E.1 (p. 88) — Association of review experience with job offer rate among recruiters

Cells found on the page: 15/15 (table_cells).

| Dependent variable: | Average job offer rate (%) (1) | Average job offer rate (%) (2) |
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

*Notes:* The table shows OLS estimates. The dependent variable is a recruiter’s job offer rate (0-1), i.e., the sum of offers a recruiter gave to applicants during the experiment divided by the total sum of applications evaluated by the recruiter. “Number of applications assigned to recruiter” is the total number of applications a recruiter received per treatment as part of the experiment. In column (1), we pool both AI interviewer and Human interviewer conditions. In column (2), we add an indicator variable indicating treatment status. An observation is a recruiter-treatment unit. Standard errors in parentheses are clustered at the recruiter level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Figure 1 (p. 19) — Treatment effect on key recruiting outcomes in the unconditional sample

Treatment effect on key recruiting outcomes in the unconditional sample

| label | value |
|---|---|
| Panel A p-value | p < 0.001 |
| Panel B p-value | p < 0.001 |
| Panel C p-value | p < 0.001 |
| Panel D p-value | p < 0.001 |
| Panel E p-value | p < 0.001 |
| Panel F p-value | p < 0.001 |

Numbers found on the page: 6/6.

### Figure 2 (p. 24) — Recruiter behavior with respect to standardization

Recruiter behavior with respect to standardization

### Figure 3 (p. 27) — Recruiter behavior with respect to adaptiveness

Recruiter behavior with respect to adaptiveness

| label | value |
|---|---|
| Panel A p-value (No specificity deficit) | p < 0.001 |
| Panel A p-value (Specificity deficit) | p < 0.001 |
| Panel B p-value (No substantive deficit) | p < 0.001 |
| Panel B p-value (Substantive deficit) | p = 0.692 |
| Panel C p-value (Topic-opening question only) | p < 0.001 |
| Panel C p-value (Topic-opening and follow-up questions) | p < 0.001 |

Numbers found on the page: 6/6.

### Figure 4 (p. 32) — Transcript communication signals analysis

Transcript communication signals analysis

### Figure A.1 (p. 45) — Recruitment process

Recruitment process

### Figure A.2 (p. 45) — Distribution of applications by recruitment center location

Distribution of applications by recruitment center location

### Figure A.3 (p. 46) — Treatment effect on key recruiting outcomes in the conditional sample

Treatment effect on key recruiting outcomes in the conditional sample

| label | value |
|---|---|
| Panel B p-value | p = 0.0033 |
| Panel C p-value | p = 0.025 |
| Panel D p-value | p = 0.034 |
| Panel E p-value | p = 0.057 |
| Panel F p-value | p = 0.05 |

Numbers found on the page: 5/5.

### Figure A.4 (p. 47) — Distribution of interviewers’ language averaged per interviewer across interviews

Distribution of interviewers’ language averaged per interviewer across interviews

### Figure A.5 (p. 48) — The distribution of hiring-relevant information pieces per treatment and question type

The distribution of hiring-relevant information pieces per treatment and question type

### Figure A.6 (p. 49) — Distribution of follow-up question rates averaged per interviewer across interviews

Distribution of follow-up question rates averaged per interviewer across interviews

### Figure A.7 (p. 50) — Transcript variables per treatment

Transcript variables per treatment

| label | value |
|---|---|
| Others (Human Interviewer) | 11% |
| Others (AI Interviewer) | 1% |
| Midway Screen-Out (Human Interviewer) | 10% |
| Midway Screen-Out (AI Interviewer) | 1% |
| Late Screen-Out (Human Interviewer) | 3% |
| Late Screen-Out (AI Interviewer) | 2% |
| Early Screen-Out (Human Interviewer) | 12% |
| Early Screen-Out (AI Interviewer) | 4% |
| AI Aversion (Human Interviewer) | 0% |
| AI Aversion (AI Interviewer) | 5% |
| AI System Failure (Human Interviewer) | 0% |
| AI System Failure (AI Interviewer) | 7% |
| Telephony Failure (Human Interviewer) | 10% |
| Telephony Failure (AI Interviewer) | 11% |
| Disengaged Interaction (Human Interviewer) | 7% |
| Disengaged Interaction (AI Interviewer) | 12% |
| Candidate Unavailability (Human Interviewer) | 9% |
| Candidate Unavailability (AI Interviewer) | 14% |
| Comprehensive Interview (Human Interviewer) | 39% |
| Comprehensive Interview (AI Interviewer) | 42% |

Numbers found on the page: 20/20.

### Figure A.8 (p. 50) — Distribution of interview scores across treatments

Distribution of interview scores across treatments

| label | value |
|---|---|
| Panel A: Full sample (Human Interviewer) Score 1 | 14% |
| Panel A: Full sample (Human Interviewer) Score 2 | 43% |
| Panel A: Full sample (Human Interviewer) Score 3 | 43% |
| Panel A: Full sample (AI Interviewer) Score 1 | 14% |
| Panel A: Full sample (AI Interviewer) Score 2 | 64% |
| Panel A: Full sample (AI Interviewer) Score 3 | 22% |
| Panel B: Walk-in Mode (Human Interviewer) Score 1 | 18% |
| Panel B: Walk-in Mode (Human Interviewer) Score 2 | 54% |
| Panel B: Walk-in Mode (Human Interviewer) Score 3 | 28% |
| Panel B: Walk-in Mode (AI Interviewer) Score 1 | 17% |
| Panel B: Walk-in Mode (AI Interviewer) Score 2 | 68% |
| Panel B: Walk-in Mode (AI Interviewer) Score 3 | 15% |
| Panel C: Remote Mode (Human Interviewer) Score 1 | 6% |
| Panel C: Remote Mode (Human Interviewer) Score 2 | 23% |
| Panel C: Remote Mode (Human Interviewer) Score 3 | 71% |
| Panel C: Remote Mode (AI Interviewer) Score 1 | 10% |
| Panel C: Remote Mode (AI Interviewer) Score 2 | 60% |
| Panel C: Remote Mode (AI Interviewer) Score 3 | 30% |

Numbers found on the page: 18/18.

### Figure A.9 (p. 51) — Average offer rate of recruiters across treatments

Average offer rate of recruiters across treatments

### Figure A.10 (p. 52) — Choices of interviewer in the Choice of interviewer condition over time

Choices of interviewer in the Choice of interviewer condition over time

| label | value |
|---|---|
| Panel A: Walk-in Mode Week 1 (Chosen Human) | 48% |
| Panel A: Walk-in Mode Week 1 (Chosen AI) | 52% |
| Panel A: Walk-in Mode Week 2 (Chosen Human) | 35% |
| Panel A: Walk-in Mode Week 2 (Chosen AI) | 65% |
| Panel A: Walk-in Mode Week 3 (Chosen Human) | 42% |
| Panel A: Walk-in Mode Week 3 (Chosen AI) | 58% |
| Panel A: Walk-in Mode Week 4 (Chosen Human) | 42% |
| Panel A: Walk-in Mode Week 4 (Chosen AI) | 58% |
| Panel A: Walk-in Mode Week 5 (Chosen Human) | 29% |
| Panel A: Walk-in Mode Week 5 (Chosen AI) | 71% |
| Panel A: Walk-in Mode Week 6 (Chosen Human) | 39% |
| Panel A: Walk-in Mode Week 6 (Chosen AI) | 61% |
| Panel A: Walk-in Mode Week 7 (Chosen Human) | 22% |
| Panel A: Walk-in Mode Week 7 (Chosen AI) | 78% |
| Panel A: Walk-in Mode Week 8 (Chosen Human) | 27% |
| Panel A: Walk-in Mode Week 8 (Chosen AI) | 73% |
| Panel A: Walk-in Mode Week 9 (Chosen Human) | 26% |
| Panel A: Walk-in Mode Week 9 (Chosen AI) | 74% |
| Panel A: Walk-in Mode Week 10 (Chosen Human) | 24% |
| Panel A: Walk-in Mode Week 10 (Chosen AI) | 76% |
| Panel A: Walk-in Mode Week 11 (Chosen Human) | 25% |
| Panel A: Walk-in Mode Week 11 (Chosen AI) | 75% |
| Panel A: Walk-in Mode Week 12 (Chosen Human) | 28% |
| Panel A: Walk-in Mode Week 12 (Chosen AI) | 72% |
| Panel A: Walk-in Mode Week 13 (Chosen Human) | 28% |
| Panel A: Walk-in Mode Week 13 (Chosen AI) | 72% |
| Panel A: Walk-in Mode Week 14 (Chosen Human) | 40% |
| Panel A: Walk-in Mode Week 14 (Chosen AI) | 60% |
| Panel B: Remote Mode Week 1 (Chosen Human) | 18% |
| Panel B: Remote Mode Week 1 (Chosen AI) | 82% |
| Panel B: Remote Mode Week 2 (Chosen Human) | 15% |
| Panel B: Remote Mode Week 2 (Chosen AI) | 85% |
| Panel B: Remote Mode Week 3 (Chosen Human) | 17% |
| Panel B: Remote Mode Week 3 (Chosen AI) | 83% |
| Panel B: Remote Mode Week 4 (Chosen Human) | 17% |
| Panel B: Remote Mode Week 4 (Chosen AI) | 83% |
| Panel B: Remote Mode Week 5 (Chosen Human) | 17% |
| Panel B: Remote Mode Week 5 (Chosen AI) | 83% |
| Panel B: Remote Mode Week 6 (Chosen Human) | 20% |
| Panel B: Remote Mode Week 6 (Chosen AI) | 80% |
| Panel B: Remote Mode Week 7 (Chosen Human) | 16% |
| Panel B: Remote Mode Week 7 (Chosen AI) | 84% |
| Panel B: Remote Mode Week 8 (Chosen Human) | 20% |
| Panel B: Remote Mode Week 8 (Chosen AI) | 80% |
| Panel B: Remote Mode Week 9 (Chosen Human) | 19% |
| Panel B: Remote Mode Week 9 (Chosen AI) | 81% |
| Panel B: Remote Mode Week 10 (Chosen Human) | 16% |
| Panel B: Remote Mode Week 10 (Chosen AI) | 84% |
| Panel B: Remote Mode Week 11 (Chosen Human) | 17% |
| Panel B: Remote Mode Week 11 (Chosen AI) | 83% |
| Panel B: Remote Mode Week 12 (Chosen Human) | 18% |
| Panel B: Remote Mode Week 12 (Chosen AI) | 82% |
| Panel B: Remote Mode Week 13 (Chosen Human) | 18% |
| Panel B: Remote Mode Week 13 (Chosen AI) | 82% |
| Panel B: Remote Mode Week 14 (Chosen Human) | 25% |
| Panel B: Remote Mode Week 14 (Chosen AI) | 75% |

Numbers found on the page: 40/40.

### Figure A.11 (p. 53) — Distribution of standardized test scores depending on applicants’ choice of interviewer

Distribution of standardized test scores depending on applicants’ choice of interviewer

### Numbers stated in the text

- p. 5 ✓ “We conducted our natural field experiment in partnership with a recruitment firm2 involving 70,884 applications for entry-level customer service jobs” — Total applications in the experiment
- p. 5 ✓ “We find that applicants in the Human Interviewer condition receive a job offer in 8.70% of cases, compared with 9.73% in the AI Interviewer condition – a 12% higher likelihood of receiving a job offer.” — Job offer rates across conditions
- p. 5 ✓ “Among all applicants randomized into either treatment, applicants in the AI Interviewer condition also have an 18% higher likelihood of starting their job (p < 0.001) and an 18% higher likelihood of having an employment spell lasting at least 2PSG Global Solutions” — Job start and retention rates
- p. 6 ✓ “These positive effects persist at longer horizons: applicants are 19% more likely to be employed after two months, 18% after three months, and 19% after four months.” — Longer horizon employment likelihoods
- p. 6 ✓ “Conditional on accepting an offer, applicants in the AI Interviewer condition have a 7% higher likelihood of starting their job (p = 0.003) and a 6% higher likelihood of still being employed after one month (p = 0.025), showing that the increases in retention are not solely driven by offer-stage selection.” — Job start and retention conditional on accepting offer
- p. 6 ✓ “In addition, 96% of recruiters state in our recruiter survey that they consider interview performance at least as important as test scores in their offer decisions.” — Recruiter survey on importance of interview performance
- p. 7 ✓ “A total of 131 recruiters evaluated applicants, with a core group of 43 handling most of them.” — Number of recruiters evaluating applicants
- p. 7 ✓ “When given the choice, most applicants prefer an AI interviewer over a human recruiter: in the Choice of interviewer condition, 78% choose the AI voice agent.” — Preference for AI interviewer when given the choice
- p. 11 ✓ “The jobs for which our firm recruits pay between Php 16,000 and Php 25,000 per month ( ≈ $280 to $435).” — Job pay range
- p. 12 ✓ “A full-length interview takes between 10 and 20 minutes.” — Length of a full interview
- p. 12 ✓ “There is a maximum of 14 topics that can be covered in each interview (see Appendix Table B.1 for details), and questions are a mix of verification and open-ended questions.” — Maximum topics covered in each interview
- p. 13 ✓ “The test takes about 30 minutes and contains a language and a quantitative skill component, each featuring adaptive questions.” — Duration of the standardized test
- p. 16 ✓ “Our full sample consists of 70,884 applications that the firm received from March 7 to June 7, 2025.” — Full sample size and date range
- p. 16 ✓ “In total, 17,621 applications are in the Walk-in mode and 53,263 in the Remote mode.” — Sample split by interview mode
- p. 16 ✓ “Applications were received for 48 different job postings and 41 different client accounts, which operate in technology, insurance, telecommunications, retail, finance, healthcare, and transportation (see Appendix Table B.3 for the full breakdown).” — Number of job postings and client accounts
- p. 16 ✓ “Applications were processed by 26 different application sites in 19 cities.” — Number of application sites and cities
- p. 16 ✓ “Of the 70,884 applications, 67,056 were found to be eligible and were therefore randomized to one of the three treatment conditions described above.” — Number of eligible applications randomized
- p. 16 ✓ “In total, 40,103 applications (59.81%) were randomized into the AI Interviewer condition (10,421 in Walk-in, 29,682 in Remote), 13,557 applications (20.22%) were randomized into the Human Interviewer condition (3,478 in Walk-in, 10,079 in Remote), and 13,396 (19.98%) into the Choice of Interviewer condition (3,469 in Walk-in, 9,927 in Remote).” — Sample sizes across treatment conditions
- p. 16 ✓ “In total, 6,319 applications received job offers, and 4,294 successfully started their job and passed the training so that we can match their applications with employee data.” — Number of job offers and successful job starts
- p. 17 ✓ “Of all applications, 64,556 were submitted by unique individuals, which means that 5,341 applicants submitted more than one application during the experiment.” — Unique individuals and duplicate applications
- p. 17 ✓ “In total, 58% of applicants learn about the job through digital job postings, 19% of applications are submitted through referrals, and the rest through other sources such as word of mouth.” — Sources of job application
- p. 17 ✓ “In total, 60% of applicants were female.” — Gender composition of applicants
- p. 17 ✓ “The survey was sent to 19,200 applicants, of whom 2,764 completed it.” — Survey response rate among applicants
- p. 17 ✓ “Our sample of applications was assessed by a total of 131 recruiters.” — Number of recruiters assessing applications
- p. 17 ✓ “On average, each recruiter had 512 applicants assigned to them throughout the experiment (Median = 121, SD = 1,153).” — Average applicants assigned per recruiter
- p. 17 ✓ “A core team of 43 recruiters was assigned 90% of all applications.” — Applications assigned to the core team of recruiters
- p. 17 ✓ “The survey was completed by 173 recruiters.” — Number of recruiters who completed the survey
- p. 17 ✓ “Of these, 133 evaluated AI-led interviews and 98 evaluated applicants who participated in the experiment.” — Recruiters evaluating AI-led and experimental interviews
- p. 17 ✓ “These 98 recruiters evaluated 82% of the applicants in our experiment.” — Share of applicants evaluated by the surveyed recruiters
- p. 18 ✓ “For offer rates, 36% of recruiters expected applicants to receive lower rates under AI, 49% expected equal rates, and 15% expected higher rates.” — Recruiter expectations for offer rates under AI
- p. 18 ✓ “For retention, 48% expected workers hired through AI to have lower retention, 39% expected equal retention, and 13% expected higher retention.” — Recruiter expectations for retention under AI
- p. 18 ✓ “Moreover, 61% expected AI-led interviews to be of lower quality.” — Recruiter expectations on AI interview quality
- p. 18 ✓ “The likelihood of receiving a job offer is 8.70% in the Human Interviewer condition (1,179 out of 13,557 applicants) and 9.73% in the AI Interviewer condition (3,904 out of 40,103 applicants).” — Offer rates by condition
- p. 18 ✓ “Thus, applicants interviewed by the AI voice agent have a 1.03 percentage point, or 12%, higher likelihood of receiving a job offer ( p < 0.001, two-sample proportion test).” — Increase in offer likelihood under AI
- p. 18 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job (p < 0.001, two-sample proportion test).” — Job start rates by condition
- p. 18 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” — One-month retention rates by condition
- p. 19 ✓ “In total, 8.14% of applicants in Human Interviewer accept a job offer (1,104), while this fraction is 8.99% in the AI Interviewer treatment (3,604).” — Offer acceptance rates by condition
- p. 19 ✓ “Among applicants who accepted an offer, 68.84% in Human Interviewer and 73.36% in AI Interviewer successfully start their job.” — Job start rates conditional on offer acceptance
- p. 19 ✓ “After one month, 60.60% and 64.32%, respectively, are still employed.” — One-month retention conditional on offer acceptance
- p. 20 ✓ “The same pattern holds at longer horizons: after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed (p = 0.034); after three months, these numbers are 53.71% and 56.96% ( p = 0.057); and after four months, they are 53.26% and 56.60% ( p = 0.050).” — Longer horizon retention rates conditional on offer acceptance
- p. 20 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” — Voluntary separation rates among exits
- p. 20 ✓ “The corresponding involuntary separation rates are 41.75% and 41.19%, respectively.” — Involuntary separation rates among exits
- p. 22 ✓ “Our dataset consists of raw verbatim transcripts from 34,109 interviews conducted in the Human Interviewer and AI Interviewer conditions.” — Number of interview transcripts analyzed
- p. 22 ✓ “When asked about the importance of interview performance relative to test scores in determining offers, 33% of recruiters say interview performance is more important, 63% say they are equally important, and only 4% consider test scores more important.” — Recruiter survey on importance of interviews versus test scores
- p. 23 ✓ “Each increase in interview score is associated with a 25 percentage-point increase in offer likelihood.” — Effect of interview score on offer likelihood
- p. 23 ✓ “Conditional on test score performance and our other controls and fixed effects, the increase remains highly significant at 15 percentage points.” — Effect of interview score on offer likelihood with controls
- p. 25 ✓ “Starting with Panels A and D, which display the percentage of topics covered, we find that an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference ( p < 0.001, two-sample t-test).” — Average topic coverage by condition
- p. 25 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer (p < 0.001, two-sample t-test).” — Correlation of actual and guideline topic order by condition
- p. 25 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer, again a significant difference (p < 0.001, two-sample t-test).” — Similarity to guideline questions by condition
- p. 26 ✓ “This produces a dataset containing 747,696 conversational moves.” — Total conversational moves in the dataset
- p. 27 ✓ “Among all interviewer question types from the AI voice agent, 76.53% are Topic-opening questions, and 22.95% are Adaptive follow-up questions.” — AI question types distribution
- p. 27 ✓ “Among human interviewers, these shares are 62.35% and 34.03%, respectively.” — Human interviewer question types distribution
- p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview; including Adaptive follow-up questions increases this number to 10.06.” — Information elements elicited in human interviews
- p. 27 ✓ “In AI Interviewer, the corresponding numbers are 13.02 and 14.67.” — Information elements elicited in AI interviews
- p. 31 ✓ “For a total of 15,303 applications (88% of all applications in Walk-in), we observe the interview score (1,2,3) with which a recruiter rated an applicant’s interview performance.” — Applications with observed interview scores in Walk-in mode
- p. 31 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference ( p < 0.001, two-sample t-test).” — Average interview score by condition
- p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” — Positive sentiment in score justifications by condition
- p. 31 ✓ “In contrast, the fraction of justifications that have negative sentiment is 28% in the former and 38% in the latter.” — Negative sentiment in score justifications by condition
- p. 32 ✓ “Specifically, a one standard deviation increase in interview score is associated with an 8.9 percentage point higher likelihood of offer, keeping performance in language and analytical tests constant, controlling for baseline characteristics and including fixed effects.” — Predictive power of interview score for offers
- p. 32 ✓ “In contrast, a one standard deviation increase in the language and analytical score is associated with an increase of 10.8 and 3.5 percentage points, respectively.” — Predictive power of test scores for offers
- p. 33 ✓ “We focus on recruiters who were assigned to review at least 25 applications in Human Interviewer and at least 25 applications in AI Interviewer. This leaves us with 61 recruiters out of 131 in the full sample.” — Recruiters with sufficient evaluations in both conditions
- p. 33 ✓ “In terms of aggregate offer behavior, we find that 69% of recruiters have a higher average offer rate when reviewing interviews conducted by the AI voice agent relative to reviewing human interviews, while 31% of recruiters have the reverse.” — Share of recruiters with higher offer rates for AI interviews
- p. 34 ✓ “In total, of the 6,319 job offers made, applicants accepted 5,854, implying a 92.64% acceptance rate.” — Overall offer acceptance rate
- p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%.” — Offer acceptance rate in human condition
- p. 34 ✓ “The rate is slightly lower in AI Interviewer, at 92.14%.” — Offer acceptance rate in AI condition
- p. 34 ✓ “In the Choice of interviewer condition, 92.73% of applicants who chose the human interviewer accepted an offer, compared to 92.57% of those who chose the AI interviewer.” — Offer acceptance rates by choice
- p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” — Net Promoter Score by condition
- p. 35 ✓ “In total, 9.60% of applicants in the Human Interviewer and AI Interviewer conditions provided a response.” — Response rate for open-ended feedback
- p. 35 ✓ “We find that of those applicants who provide a response, in AI Interviewer 71% of the responses have a positive, 14% a negative, and the remaining 14% a neutral sentiment.” — Sentiment of open-ended feedback in AI condition
- p. 35 ✓ “In contrast, in the Human Interviewer condition, 52%, 30%, and 19% of responses exhibit positive, negative, and neutral sentiment, respectively.” — Sentiment of open-ended feedback in human condition
- p. 36 ✓ “In the Walk-in mode, out of the 3,469 applicants that were randomized into the Choice of Interviewer treatment, 3,420 (98.59%) made a choice between the human recruiter and the AI voice agent.” — Choice rate in Walk-in mode
- p. 36 ✓ “Of those, 2,370 (69.30%) chose the AI voice agent as interviewer.” — Preference for AI in Walk-in mode
- p. 36 ✓ “In the Remote mode, out of the 9,927 applicants that were randomized into the Choice of Interviewer treatment, 9,659 (97.30%) made a choice between the human interviewer and the AI voice agent.” — Choice rate in Remote mode
- p. 36 ✓ “Of those making a choice, 7,885 (81.63%) chose the AI voice agent as the interviewer.” — Preference for AI in Remote mode
- p. 36 ✓ “Aggregating across modes, we have that 78.41% of applicants choose the AI voice agent.” — Overall preference for AI
- p. 37 ✓ “Among all survey respondents, 48% believe that AI will have a major impact on themselves personally, 34% believe that the impact is minor, and 18% believe that AI will have no impact.” — Survey on perceived impact of AI
- p. 37 ✓ “A total of 47% of the survey respondents think that the impact of AI on them in the workplace will be positive, 34% think that the positive and negative impact will be roughly balanced, and only 19% think AI will have a negative impact on them.” — Survey on whether AI impact is positive or negative
- p. 37 ✓ “Importantly, for those survey takers in the Choice of Interviewer condition, among those believing in a positive impact, 77% choose the AI voice agent, among those believing in a balanced impact, 72% choose the AI voice agent, and among those believing in a negative impact, 65% choose the AI voice agent.” — Choice of AI interviewer by attitude toward AI
- p. 37 ✓ “Applicants who selected the AI voice agent scored an average of 3.14 (out of 6) on the language test and 47.54 (out of 100) on the analytical test.” — Test scores of applicants choosing AI
- p. 37 ✓ “In contrast, applicants who chose the human interviewer obtained higher test scores of 3.37 and 49.77 on the language and analytical tests, respectively.” — Test scores of applicants choosing human

## c. The estimates mapped to the estimands

### e1 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e1_main | main | text | Raw difference in proportions | 13557 | 0.087 |  | 40103 | 0.0973 |  | 53660 | 1.03 percentage point | 0.0103 | mean_difference | percentage points |  |  |  | <0.001 |  |  | p. 18 ✓ “Thus, applicants interviewed by the AI voice agent have a 1.03 percentage point, or 12%, higher likelihood of receiving a job offer ( p < 0.001, two-sample proportion test).” | p. 18 ✓ “Thus, applicants interviewed by the AI voice agent have a 1.03 percentage point, or 12%, higher likelihood of receiving a job offer ( p < 0.001, two-sample proportion test).” |
| e1_rob1 | robustness | Table B.5, panel Panel A, col (1), row AI Interviewer | OLS without controls |  | 0.087 |  |  |  |  | 53660 | 0.0104*** | 0.0104 | mean_difference |  | 0.0028 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0104∗∗∗ 0.0101” |  |
| e1_rob2 | robustness | Table B.5, panel Panel A, col (2), row AI Interviewer | OLS with controls and applicant-level clustering |  | 0.087 |  |  |  |  | 52367 | 0.0101*** | 0.0101 | mean_difference |  | 0.0026 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0104∗∗∗ 0.0101∗∗∗ 0.0101” |  |
| e1_rob3 | robustness | Table B.5, panel Panel A, col (3), row AI Interviewer | OLS with controls and recruiter-level clustering |  | 0.087 |  |  |  |  | 52367 | 0.0101*** | 0.0101 | mean_difference |  | 0.0037 |  |  |  |  | recruiter | p. 59 ✓ “AI Interviewer 0.0104∗∗∗ 0.0101∗∗∗ 0.0101” |  |

*Why e1_main is the main estimate:* The authors lead with the raw percentage point difference in the main text.

### e2 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Started job, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e2_main | main | text | Raw difference in proportions | 13557 | 0.0565 |  | 40103 | 0.0671 |  | 53660 |  | 0.0106 | mean_difference | percentage points |  |  |  | <0.001 |  |  | p. 18 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job (p < 0.001, two-sample proportion test).” | p. 18 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job (p < 0.001, two-sample proportion test).” |
| e2_rob1 | robustness | Table B.5, panel Panel A, col (4), row AI Interviewer | OLS without controls |  | 0.0565 |  |  |  |  | 53660 | 0.0106*** | 0.0106 | mean_difference |  | 0.0023 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0104∗∗∗ 0.0101” |  |
| e2_rob2 | robustness | Table B.5, panel Panel A, col (5), row AI Interviewer | OLS with controls and applicant clustering |  | 0.0571 |  |  |  |  | 52367 | 0.0102*** | 0.0102 | mean_difference |  | 0.0023 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0104∗∗∗ 0.0101” |  |
| e2_rob3 | robustness | Table B.5, panel Panel A, col (6), row AI Interviewer | OLS with controls and recruiter clustering |  | 0.0571 |  |  |  |  | 52367 | 0.0102*** | 0.0102 | mean_difference |  | 0.0032 |  |  |  |  | recruiter | p. 59 ✓ “AI Interviewer 0.0104∗∗∗ 0.0101” |  |

*Why e2_main is the main estimate:* The authors lead with the raw proportion difference in the main text.

### e3 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after one month, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e3_main | main | text | Raw difference in proportions |  | 0.0498 |  |  | 0.0589 |  |  |  | 0.0091 | mean_difference | percentage points |  |  |  |  |  |  | p. 18 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” | p. 18 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” |
| e3_rob1 | robustness | Table B.5, panel Panel A, col (7), row AI Interviewer | OLS without controls |  | 0.0498 |  |  |  |  | 53660 | 0.0091*** | 0.0091 | mean_difference |  | 0.0022 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081∗∗∗ 0.0081” |  |
| e3_rob2 | robustness | Table B.5, panel Panel A, col (8), row AI Interviewer | OLS with controls and applicant clustering |  | 0.0504 |  |  |  |  | 52367 | 0.0088*** | 0.0088 | mean_difference |  | 0.0021 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081” |  |
| e3_rob3 | robustness | Table B.5, panel Panel A, col (9), row AI Interviewer | OLS with controls and recruiter clustering |  | 0.0504 |  |  |  |  | 52367 | 0.0088*** | 0.0088 | mean_difference |  | 0.0031 |  |  |  |  | recruiter | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081” |  |

*Why e3_main is the main estimate:* The authors present the raw difference in means in the main text.

### e4 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after two months, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e4_main | main | Table B.5, panel Panel B, col (1), row AI Interviewer | OLS without controls |  | 0.0463 |  |  |  |  | 53660 | 0.0087*** | 0.0087 | mean_difference |  | 0.0021 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081” |  |
| e4_rob1 | robustness | Table B.5, panel Panel B, col (2), row AI Interviewer | OLS with controls and applicant clustering |  | 0.0469 |  |  |  |  | 52367 | 0.0081*** | 0.0081 | mean_difference |  | 0.0021 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081∗∗∗ 0.0081” |  |
| e4_rob2 | robustness | Table B.5, panel Panel B, col (3), row AI Interviewer | OLS with controls and recruiter clustering |  | 0.0469 |  |  |  |  | 52367 | 0.0081*** | 0.0081 | mean_difference |  | 0.003 |  |  |  |  | recruiter | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081∗∗∗ 0.0081” |  |

*Why e4_main is the main estimate:* First column of appendix table representing the raw difference.

### e5 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after three months, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e5_main | main | Table B.5, panel Panel B, col (4), row AI Interviewer | OLS without controls |  | 0.0442 |  |  |  |  | 53660 | 0.0081*** | 0.0081 | mean_difference |  | 0.0021 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081∗∗∗ 0.0081” |  |
| e5_rob1 | robustness | Table B.5, panel Panel B, col (5), row AI Interviewer | OLS with controls and applicant clustering |  | 0.0448 |  |  |  |  | 52367 | 0.0076*** | 0.0076 | mean_difference |  | 0.002 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081∗∗∗ 0” |  |
| e5_rob2 | robustness | Table B.5, panel Panel B, col (6), row AI Interviewer | OLS with controls and recruiter clustering |  | 0.0448 |  |  |  |  | 52367 | 0.0076*** | 0.0076 | mean_difference |  | 0.0028 |  |  |  |  | recruiter | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081” |  |

*Why e5_main is the main estimate:* First column of appendix table representing the raw difference.

### e6 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after four months, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e6_main | main | Table B.5, panel Panel B, col (7), row AI Interviewer | OLS without controls |  | 0.0438 |  |  |  |  | 53660 | 0.0082*** | 0.0082 | mean_difference |  | 0.0021 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081” |  |
| e6_rob1 | robustness | Table B.5, panel Panel B, col (8), row AI Interviewer | OLS with controls and applicant clustering |  | 0.0444 |  |  |  |  | 52367 | 0.0077*** | 0.0077 | mean_difference |  | 0.002 |  |  |  |  | applicant | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081∗∗∗ 0” |  |
| e6_rob2 | robustness | Table B.5, panel Panel B, col (9), row AI Interviewer | OLS with controls and recruiter clustering |  | 0.0444 |  |  |  |  | 52367 | 0.0077*** | 0.0077 | mean_difference |  | 0.0026 |  |  |  |  | recruiter | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081” |  |

*Why e6_main is the main estimate:* First column of appendix table representing the raw difference.

### e7 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Started job, for Applicants who accepted an offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e7_main | main | text | Raw difference in proportions for applicants who accepted offer |  | 0.6884 |  |  | 0.7336 |  |  |  | 0.0452 | mean_difference | percentage points |  |  | 0.003 |  |  |  | p. 19 ✓ “Among applicants who accepted an offer, 68.84% in Human Interviewer and 73.36% in AI Interviewer successfully start their job.” | p. 6 ✓ “Conditional on accepting an offer, applicants in the AI Interviewer condition have a 7% higher likelihood of starting their job (p = 0.003)” |
| e7_rob1 | robustness | Table B.6, panel Panel A, col (4), row AI Interviewer | OLS without controls |  | 0.6884 |  |  |  |  | 4708 | 0.0452*** | 0.0452 | mean_difference |  | 0.0158 |  |  |  |  | applicant | p. 60 ✓ “AI Interviewer 0.0452∗∗∗ 0.0364” |  |
| e7_rob2 | robustness | Table B.6, panel Panel A, col (5), row AI Interviewer | OLS with controls and applicant clustering |  | 0.6962 |  |  |  |  | 4575 | 0.0364** | 0.0364 | mean_difference |  | 0.0156 |  |  |  |  | applicant | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326” |  |
| e7_rob3 | robustness | Table B.6, panel Panel A, col (6), row AI Interviewer | OLS with controls and recruiter clustering |  | 0.6962 |  |  |  |  | 4575 | 0.0364* | 0.0364 | mean_difference |  | 0.0219 |  |  |  |  | recruiter | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326” |  |

*Why e7_main is the main estimate:* The authors lead with the raw percentage point difference in the main text.

### e8 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after one month, for Applicants who accepted an offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e8_main | main | text | Raw difference in proportions for applicants who accepted offer |  | 0.606 |  |  | 0.6432 |  |  |  | 0.0372 | mean_difference | percentage points |  |  | 0.025 |  |  |  | p. 19 ✓ “After one month, 60.60% and 64.32%, respectively, are still employed.” | p. 6 ✓ “and a 6% higher likelihood of still being employed after one month (p = 0.025)” |
| e8_rob1 | robustness | Table B.6, panel Panel A, col (7), row AI Interviewer | OLS without controls |  | 0.606 |  |  |  |  | 4708 | 0.0372** | 0.0372 | mean_difference |  | 0.0167 |  |  |  |  | applicant | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326” |  |
| e8_rob2 | robustness | Table B.6, panel Panel A, col (8), row AI Interviewer | OLS with controls and applicant clustering |  | 0.6132 |  |  |  |  | 4575 | 0.0351** | 0.0351 | mean_difference |  | 0.0166 |  |  |  |  | applicant | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326∗ 0.0326” |  |
| e8_rob3 | robustness | Table B.6, panel Panel A, col (9), row AI Interviewer | OLS with controls and recruiter clustering |  | 0.6132 |  |  |  |  | 4575 | 0.0351* | 0.0351 | mean_difference |  | 0.0194 |  |  |  |  | recruiter | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326” |  |

*Why e8_main is the main estimate:* The authors lead with the raw percentage point difference in the main text.

### e9 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after two months, for Applicants who accepted an offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e9_main | main | Table B.6, panel Panel B, col (1), row AI Interviewer | OLS without controls |  | 0.5634 |  |  |  |  | 4708 | 0.0359** | 0.0359 | mean_difference |  | 0.017 |  |  |  |  | applicant | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326∗ 0” | p. 20 ✓ “after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed (p = 0.034)” |
| e9_rob1 | robustness | Table B.6, panel Panel B, col (2), row AI Interviewer | OLS with controls and applicant clustering |  | 0.5708 |  |  |  |  | 4575 | 0.0326* | 0.0326 | mean_difference |  | 0.017 |  |  |  |  | applicant | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326∗ 0.0326” |  |
| e9_rob2 | robustness | Table B.6, panel Panel B, col (3), row AI Interviewer | OLS with controls and recruiter clustering |  | 0.5708 |  |  |  |  | 4575 | 0.0326 | 0.0326 | mean_difference |  | 0.0201 |  |  |  |  | recruiter | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326∗ 0.0326” |  |

*Why e9_main is the main estimate:* First column of appendix table representing the raw difference.

### e10 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after three months, for Applicants who accepted an offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e10_main | main | Table B.6, panel Panel B, col (4), row AI Interviewer | OLS without controls |  | 0.5371 |  |  |  |  | 4708 | 0.0325* | 0.0325 | mean_difference |  | 0.0171 |  |  |  |  | applicant | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326” | p. 20 ✓ “after three months, these numbers are 53.71% and 56.96% ( p = 0.057)” |
| e10_rob1 | robustness | Table B.6, panel Panel B, col (5), row AI Interviewer | OLS with controls and applicant clustering |  | 0.5443 |  |  |  |  | 4575 | 0.0287* | 0.0287 | mean_difference |  | 0.0171 |  |  |  |  | applicant | p. 60 ✓ “AI Interviewer 0.0452∗∗∗ 0.0364” |  |
| e10_rob2 | robustness | Table B.6, panel Panel B, col (6), row AI Interviewer | OLS with controls and recruiter clustering |  | 0.5443 |  |  |  |  | 4575 | 0.0287 | 0.0287 | mean_difference |  | 0.0183 |  |  |  |  | recruiter | p. 60 ✓ “AI Interviewer 0.0452∗∗∗ 0.0364” |  |

*Why e10_main is the main estimate:* First column of appendix table representing the raw difference.

### e11 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Employed after four months, for Applicants who accepted an offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e11_main | main | Table B.6, panel Panel B, col (7), row AI Interviewer | OLS without controls |  | 0.5326 |  |  |  |  | 4708 | 0.0334* | 0.0334 | mean_difference |  | 0.0171 |  |  |  |  | applicant | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326” | p. 20 ✓ “and after four months, they are 53.26% and 56.60% ( p = 0.050)” |
| e11_rob1 | robustness | Table B.6, panel Panel B, col (8), row AI Interviewer | OLS with controls and applicant clustering |  | 0.5396 |  |  |  |  | 4575 | 0.0297* | 0.0297 | mean_difference |  | 0.0172 |  |  |  |  | applicant | p. 60 ✓ “AI Interviewer 0.0452∗∗∗ 0.0364” |  |
| e11_rob2 | robustness | Table B.6, panel Panel B, col (9), row AI Interviewer | OLS with controls and recruiter clustering |  | 0.5396 |  |  |  |  | 4575 | 0.0297* | 0.0297 | mean_difference |  | 0.0172 |  |  |  |  | recruiter | p. 60 ✓ “AI Interviewer 0.0452∗∗∗ 0.0364” |  |

*Why e11_main is the main estimate:* First column of appendix table representing the raw difference.

### e12 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Accepted job offer, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e12_main | main | text | Raw difference in proportions |  | 0.9364 |  |  | 0.9214 |  |  |  | -0.015 | mean_difference | percentage points |  |  | 0.086 |  |  |  | p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%. ... (p = 0.086, two-sample proportion test).” | p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%. ... (p = 0.086, two-sample proportion test).” |

*Why e12_main is the main estimate:* The only estimate for this outcome, stated in the main text.

### e13 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Voluntary separation fraction, for Hired applicants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e13_main | main | text | Raw difference in proportions |  | 0.5825 |  |  | 0.5881 |  |  |  | 0.0056 | mean_difference | percentage points |  |  | 0.95 |  |  |  | p. 20 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition. ... (p = 0.95, two-sample proportion test).” | p. 20 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition. ... (p = 0.95, two-sample proportion test).” |

*Why e13_main is the main estimate:* The only estimate for this outcome, stated in the main text.

### e14 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Percentage of topics covered, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e14_main | main | text | Raw difference in means |  | 0.38 |  |  | 0.45 |  |  |  | 0.07 | mean_difference | percentage points |  |  |  | <0.001 |  |  | p. 25 ✓ “an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference ( p < 0.001, two-sample t-test).” | p. 25 ✓ “an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference ( p < 0.001, two-sample t-test).” |

*Why e14_main is the main estimate:* The authors state the quantitative comparison in the main text.

### e15 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Correlation actual with guideline topic order, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e15_main | main | text | Raw difference in means |  | 0.33 |  |  | 0.53 |  |  |  | 0.2 | mean_difference |  |  |  |  | <0.001 |  |  | p. 25 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer (p < 0.001, two-sample t-test).” | p. 25 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer (p < 0.001, two-sample t-test).” |

*Why e15_main is the main estimate:* The authors state the quantitative comparison in the main text.

### e16 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Similarity actual with guideline questions, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e16_main | main | text | Raw difference in means |  | 0.43 |  |  | 0.59 |  |  |  | 0.16 | mean_difference |  |  |  |  | <0.001 |  |  | p. 25 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer, again a significant difference (p < 0.001, two-sample t-test).” | p. 25 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer, again a significant difference (p < 0.001, two-sample t-test).” |

*Why e16_main is the main estimate:* The authors state the quantitative comparison in the main text.

### e17 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Full sample

*No estimate mapped.*

### e18 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for Responses with no specificity deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e18_main | main | Figure 3, panel Panel A | Difference in proportions |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  |  | <0.001 |  |  | p. 51 ✓ “Panel A: No specificity deficit 0.0 0” |  |

*Why e18_main is the main estimate:* The p-value is printed in the figure notes.

### e19 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for Responses with a specificity deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e19_main | main | Figure 3, panel Panel A | Difference in proportions |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  |  | <0.001 |  |  | p. 51 ✓ “Panel A: No specificity deficit 0.0 0” |  |

*Why e19_main is the main estimate:* The p-value is printed in the figure notes.

### e20 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for Responses with no substantive deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e20_main | main | Figure 3, panel Panel B | Difference in proportions |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  |  | <0.001 |  |  | p. 51 ✓ “Panel C: No substantive deficit 0.0 0” |  |

*Why e20_main is the main estimate:* The p-value is printed in the figure notes.

### e21 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for Responses with a substantive deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e21_main | main | Figure 3, panel Panel B | Difference in proportions |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.692 |  |  |  | p. 27 ✗ “Panel B p-value (Substantive deficit): p = 0.692” |  |

*Why e21_main is the main estimate:* The p-value is printed in the figure notes.

### e22 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Mean number of unique information elements elicited per interview, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e22_main | main | text | Raw difference in means |  | 10.06 |  |  | 14.67 |  |  |  | 4.61 | mean_difference |  |  |  |  | <0.001 |  |  | p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview; including Adaptive follow-up questions increases this number to 10.06. In AI Interviewer, the corresponding numbers are 13.02 and 14.67.” | p. 27 ✓ “the AI voice agent elicits significantly more unique information elements, both at the initial stage and when including the adaptive stage (p < 0.001).” |

*Why e22_main is the main estimate:* The authors state the quantitative comparison in the main text.

### e23 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Vocabulary richness score, for Full sample

*No estimate mapped.*

### e24 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Syntactic complexity score, for Full sample

*No estimate mapped.*

### e25 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Discourse marker frequency, for Full sample

*No estimate mapped.*

### e26 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Linguistic style match Index, for Full sample

*No estimate mapped.*

### e27 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Filler word frequency, for Full sample

*No estimate mapped.*

### e28 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Number of questions by applicant, for Full sample

*No estimate mapped.*

### e29 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Backchannel cue frequency, for Full sample

*No estimate mapped.*

### e30 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Number of exchanges interviewer-applicant, for Full sample

*No estimate mapped.*

### e31 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e31_main | main | text | Raw difference in means |  | 1.9 |  |  | 2.01 |  |  |  | 0.11 | mean_difference |  |  |  |  | <0.001 |  |  | p. 31 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference ( p < 0.001, two-sample t-test).” | p. 31 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference ( p < 0.001, two-sample t-test).” |

*Why e31_main is the main estimate:* The authors state the quantitative comparison in the main text.

### e32 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview score, for Walk-in mode

*No estimate mapped.*

### e33 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview score, for Remote mode

*No estimate mapped.*

### e34 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Sentiment of interview justification (positive), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e34_main | main | text | Raw difference in proportions |  | 0.24 |  |  | 0.31 |  |  |  | 0.07 | mean_difference | percentage points |  |  |  | <0.001 |  |  | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition. This difference is statistically significant ( p < 0.001, two-sample test of proportions).” | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition. This difference is statistically significant ( p < 0.001, two-sample test of proportions).” |

*Why e34_main is the main estimate:* The only estimate for this outcome, stated in the main text.

### e35 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview is comprehensive, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e35_main | main | Table B.17, col (1), row Direct AI Interview | OLS without controls |  | 0.3879 |  |  |  |  | 29221 | 0.0299*** | 0.0299 | mean_difference |  | 0.0116 |  |  |  |  | applicant | p. 69 ✓ “Direct AI Interview 0.0299∗∗∗ 0.0482∗∗∗ (0.0116” |  |
| e35_rob1 | robustness | Table B.17, col (2), row Direct AI Interview | OLS with controls and fixed effects |  | 0.388 |  |  |  |  | 28785 | 0.0482*** | 0.0482 | mean_difference |  | 0.0099 |  |  |  |  | applicant | p. 69 ✓ “Direct AI Interview 0.0299∗∗∗ 0.0482∗∗∗ (0.0116” |  |

*Why e35_main is the main estimate:* First column of appendix table representing the raw difference.

### e36 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview resulted in Screen-out, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e36_main | main | text | Raw difference in proportions |  | 0.25 |  |  | 0.07 |  |  |  | -0.18 | mean_difference | percentage points |  |  |  |  |  |  | p. 83 ✓ “In total, 7% of AI and 25% of human interviews are Screen-outs” | p. 83 ✓ “In total, 7% of AI and 25% of human interviews are Screen-outs” |

*Why e36_main is the main estimate:* The only estimate for this outcome, stated in the main text.

### e37 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview resulted in Disengaged interaction, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e37_main | main | Figure A.7 | Raw difference in proportions |  | 0.07 |  |  | 0.12 |  |  |  | 0.05 | mean_difference | percentage points |  |  |  |  |  |  | p. 52 ✓ “Disengaged Interaction (Human Interviewer): 7% Disengaged Interaction (AI Interviewer): 12%” |  |

*Why e37_main is the main estimate:* The only estimate for this outcome, from Figure A.7 labels.

### e38 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Net promoter score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e38_main | main | text | Raw difference in means |  | 8.84 |  |  | 8.97 |  |  |  | 0.13 | mean_difference |  |  |  | 0.25 |  |  |  | p. 36 ✓ “average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” | p. 36 ✓ “average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” |

*Why e38_main is the main estimate:* The only estimate for this outcome, stated in the main text.

### e39 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived recruiter knowledgeable about the company, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e39_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.58 |  |  |  | p. 35 ✓ “no significant differences in how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm (p = 0.58, t-test)” | p. 35 ✓ “no significant differences in how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm (p = 0.58, t-test)” |

*Why e39_main is the main estimate:* Only the p-value is reported in the text.

### e40 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived recruiter knowledgeable about the role, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e40_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.11 |  |  |  | p. 35 ✓ “or the role (p = 0.11, t-test)” | p. 35 ✓ “or the role (p = 0.11, t-test)” |

*Why e40_main is the main estimate:* Only the p-value is reported in the text.

### e41 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived time was valued, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e41_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.24 |  |  |  | p. 35 ✓ “applicants felt their time was valued by the recruiter (p = 0.24, t-test).” | p. 35 ✓ “applicants felt their time was valued by the recruiter (p = 0.24, t-test).” |

*Why e41_main is the main estimate:* Only the p-value is reported in the text.

### e42 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived relevance of interview questions, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e42_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.044 |  |  |  | p. 35 ✓ “applicants rating the AI voice agent as asking slightly more relevant questions (p = 0.044, t-test).” | p. 35 ✓ “applicants rating the AI voice agent as asking slightly more relevant questions (p = 0.044, t-test).” |

*Why e42_main is the main estimate:* Only the p-value is reported in the text.

### e43 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived recruiter quality index, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e43_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.92 |  |  |  | p. 35 ✓ “index of perceived recruiter quality... shows no difference between treatments (p = 0.92, t-test).” | p. 35 ✓ “index of perceived recruiter quality... shows no difference between treatments (p = 0.92, t-test).” |

*Why e43_main is the main estimate:* Only the p-value is reported in the text.

### e44 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview perceived as stressful, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e44_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.65 |  |  |  | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful ... (stressful: p = 0.65 ... t-test)” | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful ... (stressful: p = 0.65 ... t-test)” |

*Why e44_main is the main estimate:* Only the p-value is reported in the text.

### e45 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview perceived as comfortable, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e45_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.69 |  |  |  | p. 35 ✓ “(comfortable: p = 0.69, t-test)” | p. 35 ✓ “(comfortable: p = 0.69, t-test)” |

*Why e45_main is the main estimate:* Only the p-value is reported in the text.

### e46 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Interview perceived as natural, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e46_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.014 |  |  |  | p. 35 ✓ “applicants rate the interview experience with the AI voice agent as significantly less natural ( p = 0.014, t-test).” | p. 35 ✓ “applicants rate the interview experience with the AI voice agent as significantly less natural ( p = 0.014, t-test).” |

*Why e46_main is the main estimate:* Only the p-value is reported in the text.

### e47 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived interview quality index, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e47_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.076 |  |  |  | p. 35 ✓ “higher index of perceived interview quality for human-led interviews than for AI-led interviews ( p = 0.076, t-test).” | p. 35 ✓ “higher index of perceived interview quality for human-led interviews than for AI-led interviews ( p = 0.076, t-test).” |

*Why e47_main is the main estimate:* Only the p-value is reported in the text.

### e48 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived follow-up flow, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e48_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.78 |  |  |  | p. 37 ✓ “follow-up flow: p = 0.78, frequency” | p. 37 ✓ “follow-up flow: p = 0.78, frequency” |

*Why e48_main is the main estimate:* Only the p-value is reported in the text.

### e49 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived frequency of feedback, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e49_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.25 |  |  |  | p. 35 ✓ “(frequency of feedback: p = 0.25, t-test)” | p. 35 ✓ “(frequency of feedback: p = 0.25, t-test)” |

*Why e49_main is the main estimate:* Only the p-value is reported in the text.

### e50 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Perceived fairness of interview, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e50_main | main | text | Difference in means |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.68 |  |  |  | p. 35 ✓ “applicants rate it similarly across both treatments (p = 0.68, t-test).” | p. 35 ✓ “applicants rate it similarly across both treatments (p = 0.68, t-test).” |

*Why e50_main is the main estimate:* Only the p-value is reported in the text.

### e51 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Positive sentiment in open-ended feedback, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e51_main | main | text | Raw difference in proportions |  | 0.52 |  |  | 0.71 |  |  |  | 0.19 | mean_difference | percentage points |  |  | 0.005 |  |  |  | p. 35 ✓ “in AI Interviewer 71% of the responses have a positive... In contrast, in the Human Interviewer condition, 52%... positive... (p = 0.005, two-sample test of proportion).” | p. 35 ✓ “in AI Interviewer 71% of the responses have a positive... In contrast, in the Human Interviewer condition, 52%... positive... (p = 0.005, two-sample test of proportion).” |

*Why e51_main is the main estimate:* The only estimate for this outcome, stated in the main text.

### e52 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for By interview score (std.)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e52_main | main | Table 2, col (1), row Interview score (std.) × AI Interviewer | OLS without controls |  |  |  |  |  |  | 9965 | -0.047*** | -0.047 | interaction |  | 0.012 |  |  |  |  | applicant | p. 34 ✓ “Interview score (std.) × AI Interviewer −0.047∗∗∗ −0.029∗∗ (0.012” |  |
| e52_rob1 | robustness | Table 2, col (2), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 9864 | -0.029** | -0.029 | interaction |  | 0.012 |  |  |  |  | applicant | p. 34 ✓ “Interview score (std.) × AI Interviewer −0.047∗∗∗ −0.029∗∗ (0.012” |  |
| e52_rob2 | robustness | Table B.10, col (1), row Interview score (std.) × AI Interviewer | OLS without controls (full sample) |  |  |  |  |  |  | 12934 | -0.038*** | -0.038 | interaction |  | 0.011 |  |  |  |  | applicant | p. 63 ✓ “Interview score (std.) × AI Interviewer −0.038∗∗∗ −0.026∗∗ (0.011” |  |
| e52_rob3 | robustness | Table B.10, col (2), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects (full sample) |  |  |  |  |  |  | 12732 | -0.026** | -0.026 | interaction |  | 0.011 |  |  |  |  | applicant | p. 63 ✓ “Interview score (std.) × AI Interviewer −0.038∗∗∗ −0.026∗∗ (0.011” |  |

*Why e52_main is the main estimate:* First column of the main text table showing the interaction.

### e53 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for By language test score (std.)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e53_main | main | Table 2, col (1), row Language test score (std.) × AI Interviewer | OLS without controls |  |  |  |  |  |  | 9965 | 0.028** | 0.028 | interaction |  | 0.012 |  |  |  |  | applicant | p. 34 ✓ “Language test score (std.) × AI Interviewer 0.028∗∗ 0.022∗ (0.012” |  |
| e53_rob1 | robustness | Table 2, col (2), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 9864 | 0.022* | 0.022 | interaction |  | 0.011 |  |  |  |  | applicant | p. 34 ✓ “Language test score (std.) × AI Interviewer 0.028∗∗ 0.022∗ (0.012” |  |
| e53_rob2 | robustness | Table B.10, col (1), row Language test score (std.) × AI Interviewer | OLS without controls (full sample) |  |  |  |  |  |  | 12934 | 0.015 | 0.015 | interaction |  | 0.011 |  |  |  |  | applicant | p. 63 ✓ “Language test score (std.) × AI Interviewer 0.015 0.015 (0.011” |  |
| e53_rob3 | robustness | Table B.10, col (2), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects (full sample) |  |  |  |  |  |  | 12732 | 0.015 | 0.015 | interaction |  | 0.01 |  |  |  |  | applicant | p. 63 ✓ “Language test score (std.) × AI Interviewer 0.015 0.015 (0” |  |

*Why e53_main is the main estimate:* First column of the main text table showing the interaction.

### e54 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for By analytical test score (std.)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e54_main | main | Table 2, col (1), row Analytical test score (std.) × AI Interviewer | OLS without controls |  |  |  |  |  |  | 9965 | -0.003 | -0.003 | interaction |  | 0.012 |  |  |  |  | applicant | p. 34 ✓ “Analytical test score (std.) × AI Interviewer −0.003 0.001 (0.012” |  |
| e54_rob1 | robustness | Table 2, col (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 9864 | 0.001 | 0.001 | interaction |  | 0.012 |  |  |  |  | applicant | p. 34 ✓ “Analytical test score (std.) × AI Interviewer −0.003 0.001 (0.012” |  |
| e54_rob2 | robustness | Table B.10, col (1), row Analytical test score (std.) × AI Interviewer | OLS without controls (full sample) |  |  |  |  |  |  | 12934 | -0.003 | -0.003 | interaction |  | 0.011 |  |  |  |  | applicant | p. 63 ✓ “Analytical test score (std.) × AI Interviewer −0.003 0.001 (0.011” |  |
| e54_rob3 | robustness | Table B.10, col (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects (full sample) |  |  |  |  |  |  | 12732 | 0.001 | 0.001 | interaction |  | 0.011 |  |  |  |  | applicant | p. 63 ✓ “Analytical test score (std.) × AI Interviewer −0.003 0.001 (0.011” |  |

*Why e54_main is the main estimate:* First column of the main text table showing the interaction.

### e55 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview <= test (survey), by interview score (std.)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e55_main | main | Table B.11, col (1), row Interview score (std.) × AI Interviewer | OLS without controls |  |  |  |  |  |  | 4574 | -0.021 | -0.021 | interaction |  | 0.018 |  |  |  |  | applicant | p. 64 ✓ “Interview score (std.) × AI Interviewer −0.021 −0.024 −0.086” |  |
| e55_rob1 | robustness | Table B.11, col (2), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 4538 | -0.024 | -0.024 | interaction |  | 0.017 |  |  |  |  | applicant | p. 64 ✓ “Interview score (std.) × AI Interviewer −0.021 −0.024 −0.086” |  |

*Why e55_main is the main estimate:* First column of appendix table representing the raw difference.

### e56 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview <= test (survey), by language test score (std.)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e56_main | main | Table B.11, col (1), row Language test score (std.) × AI Interviewer | OLS without controls |  |  |  |  |  |  | 4574 | 0.042** | 0.042 | interaction |  | 0.017 |  |  |  |  | applicant | p. 64 ✓ “Language test score (std.) × AI Interviewer 0.042∗∗ 0.036” |  |
| e56_rob1 | robustness | Table B.11, col (2), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 4538 | 0.036** | 0.036 | interaction |  | 0.016 |  |  |  |  | applicant | p. 64 ✓ “Language test score (std.) × AI Interviewer 0.042∗∗ 0.036∗∗ 0.045” |  |

*Why e56_main is the main estimate:* First column of appendix table representing the raw difference.

### e57 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview <= test (survey), by analytical test score (std.)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e57_main | main | Table B.11, col (1), row Analytical test score (std.) × AI Interviewer | OLS without controls |  |  |  |  |  |  | 4574 | -0.001 | -0.001 | interaction |  | 0.018 |  |  |  |  | applicant | p. 64 ✓ “Analytical test score (std.) × AI Interviewer −0.001 0.006” |  |
| e57_rob1 | robustness | Table B.11, col (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 4538 | 0.006 | 0.006 | interaction |  | 0.017 |  |  |  |  | applicant | p. 64 ✓ “Analytical test score (std.) × AI Interviewer −0.001 0.006 0.026” |  |

*Why e57_main is the main estimate:* First column of appendix table representing the raw difference.

### e58 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview > test (survey), by interview score (std.)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e58_main | main | Table B.11, col (3), row Interview score (std.) × AI Interviewer | OLS without controls |  |  |  |  |  |  | 2147 | -0.086*** | -0.086 | interaction |  | 0.029 |  |  |  |  | applicant | p. 64 ✓ “Interview score (std.) × AI Interviewer −0.021 −0.024 −0.086∗∗∗ −0” |  |
| e58_rob1 | robustness | Table B.11, col (4), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 2091 | -0.059* | -0.059 | interaction |  | 0.031 |  |  |  |  | applicant | p. 64 ✓ “Interview score (std.) × AI Interviewer −0.021 −0.024” |  |

*Why e58_main is the main estimate:* First column of appendix table representing the raw difference.

### e59 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview > test (survey), by language test score (std.)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e59_main | main | Table B.11, col (3), row Language test score (std.) × AI Interviewer | OLS without controls |  |  |  |  |  |  | 2147 | 0.045 | 0.045 | interaction |  | 0.031 |  |  |  |  | applicant | p. 64 ✓ “Language test score (std.) × AI Interviewer 0.042∗∗ 0.036” |  |
| e59_rob1 | robustness | Table B.11, col (4), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 2091 | 0.038 | 0.038 | interaction |  | 0.032 |  |  |  |  | applicant | p. 64 ✓ “Language test score (std.) × AI Interviewer 0.042∗∗ 0.036” |  |

*Why e59_main is the main estimate:* First column of appendix table representing the raw difference.

### e60 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Received job offer, for Recruiters who consider interview > test (survey), by analytical test score (std.)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e60_main | main | Table B.11, col (3), row Analytical test score (std.) × AI Interviewer | OLS without controls |  |  |  |  |  |  | 2147 | 0.026 | 0.026 | interaction |  | 0.032 |  |  |  |  | applicant | p. 64 ✓ “Analytical test score (std.) × AI Interviewer −0.001 0.006 0.026 0” |  |
| e60_rob1 | robustness | Table B.11, col (4), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 2091 | 0.031 | 0.031 | interaction |  | 0.031 |  |  |  |  | applicant | p. 64 ✓ “Analytical test score (std.) × AI Interviewer −0.001 0.006” |  |

*Why e60_main is the main estimate:* First column of appendix table representing the raw difference.

### e61 — In Automated Job Interviews, Choice of Interviewer versus Descriptive baseline for Choice on Choice of Interviewer (AI = 1), for By perceived impact of AI on applicant

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e61_main | main | Table B.14, col (1), row Perceived impact of AI on applicant (direction) | OLS without controls |  |  |  |  |  |  | 186 | 0.058 | 0.058 | regression_coefficient |  | 0.04 |  |  |  |  | applicant | p. 66 ✓ “Perceived impact of AI on applicant (direction) 0.058 0.108 ∗∗ (0.040” |  |
| e61_rob1 | robustness | Table B.14, col (2), row Perceived impact of AI on applicant (direction) | OLS with controls and fixed effects |  |  |  |  |  |  | 177 | 0.108** | 0.108 | regression_coefficient |  | 0.043 |  |  |  |  | applicant | p. 66 ✓ “Perceived impact of AI on applicant (direction) 0.058 0.108 ∗∗ (0.040” |  |

*Why e61_main is the main estimate:* First column of the appendix table for this outcome.

### e62 — In Automated Job Interviews, AI Interviewer versus Human Interviewer on Average job offer rate (%), for By number of applications assigned to recruiter

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e62_main | main | Table E.1, col (2), row Number of applications assigned to recruiter × AI Interviewer | OLS with interaction term |  |  |  |  |  |  | 224 | 0.00007** | 7e-05 | interaction |  | 3e-05 |  |  |  |  | recruiter | p. 88 ✓ “Number of applications assigned to recruiter × AI Interviewer \| 0.00007** \| (0.00003)” |  |

*Why e62_main is the main estimate:* The only column in the table showing the relevant interaction effect.

### Estimands without a number

- e17: Table B.8 splits the distance score by topic but does not report an overall estimate for the full sample.
- e23: Figure 4 shows distributions in box plots but prints no numerical effect estimates or means.
- e24: Figure 4 shows distributions in box plots but prints no numerical effect estimates or means.
- e25: Figure 4 shows distributions in box plots but prints no numerical effect estimates or means.
- e26: Figure 4 shows distributions in box plots but prints no numerical effect estimates or means.
- e27: Figure 4 shows distributions in box plots but prints no numerical effect estimates or means.
- e28: Figure 4 shows distributions in box plots but prints no numerical effect estimates or means.
- e29: Figure 4 shows distributions in box plots but prints no numerical effect estimates or means.
- e30: Figure 4 shows distributions in box plots but prints no numerical effect estimates or means.
- e32: Figure A.8 prints the score distribution percentages by arm for this mode but no numerical treatment effect or mean score.
- e33: Figure A.8 prints the score distribution percentages by arm for this mode but no numerical treatment effect or mean score.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Rows AI Interviewer, Columns 1 to 6: Effect of AI Interviewer on job performance (average handle time, quality assurance, customer satisfaction) among hired applicants
- Table B.7, Rows Interview score, Sentiment, Columns 1 to 6: Association between interview variables and receiving a job offer in the Human Interviewer condition
- Table B.8, Columns 2 to 4, all rows: Treatment differences in semantic distance of recruiter questions from the average, reported separately by topic rather than overall
- Table B.9, All columns and rows: Association of applicant response deficits and information collection with job offer and retention outcomes
- Table B.15, All columns: Differences in test scores between applicants who chose the AI interviewer versus those who chose the human interviewer
- Table B.16, Panel A and B, all columns: Differences in test scores between choosing an interviewer and being assigned to that interviewer

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 3 ✓) |
| period_start_year | 2025 (p. 14 ✓) |
| period_start_month | 3 |
| period_end_year | 2025 (p. 14 ✓) |
| period_end_month | 6 |
| sample_size | 67056 (p. 14 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "not_stated" (p. 9 ✓) |
| focus_topic | "substitute_complement" (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 4 ✓) |
| focus_dimension | ["demand", "supply"] (p. 2 ✓) |
| study_notes | "The AI tool acts in place of human recruiters, performing an autonomous information-collection task while human recruiters retain final evaluation responsibility." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Automated Job Interviews" |
| task_label | "evaluation_selection" (p. 11 ✓) |
| soc_major_group | "13" (p. 8 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "A reversed design where the AI voice agent replaces the human recruiter in conducting the job interview. Outcomes are primarily measured on the applicants (the recipients of the work)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "applications for entry-level customer service jobs" (p. 3 ✓) |
| sample_population_type | "recipients" (p. 2 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Assigned to be interviewed by a human recruiter following structured guidelines." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "applications for entry-level customer service jobs" (p. 3 ✓) |
| sample_population_type | "recipients" (p. 2 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Assigned to be interviewed by an AI voice agent following the same structured guidelines." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_only" (p. 13 ✓) |
| is_agentic | true (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Choice of Interviewer" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "applications for entry-level customer service jobs" (p. 3 ✓) |
| sample_population_type | "recipients" (p. 2 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | 13396 (p. 14 ✓) |
| arm_description | "Offered the choice between a human recruiter and the AI voice agent upon receiving the interview invitation." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: Self-selected between ai_only and none] (p. 13 ✓) |
| is_agentic | true (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Descriptive baseline for Choice" |
| is_baseline | true |
| control_type | "none" (p. 36 ✓) |
| sample_population | "applications for entry-level customer service jobs" (p. 3 ✓) |
| sample_population_type | "recipients" (p. 2 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Philippines"] (p. 9 ✓) |
| n_arm | null (p. 36 ✓) |
| arm_description | "None (dummy reference for descriptive outcome)" (p. 36 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 4 arm(s), 146 result row(s) (51 reference-arm rows, 102 marked main). Quotes found: 295/303.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Received job offer | Full sample |  | reference | ✓ | 13557 | 0.087 |  |  |  |  | text |
| T1 | T1 | C | Received job offer | Full sample |  | main | ✓ | 40103 | 0.0973 |  | 1.03 percentage point |  | <0.001 | text |
| T1 | T1 | C | Received job offer | Full sample |  | robustness |  |  |  |  | 0.0104*** | 0.0028 |  | Table B.5, panel Panel A, col (1), row AI Interviewer |
| T1 | T1 | C | Received job offer | Full sample |  | robustness |  |  |  |  | 0.0101*** | 0.0026 |  | Table B.5, panel Panel A, col (2), row AI Interviewer |
| T1 | T1 | C | Received job offer | Full sample |  | robustness |  |  |  |  | 0.0101*** | 0.0037 |  | Table B.5, panel Panel A, col (3), row AI Interviewer |
| T1 | C |  | Started job | Full sample |  | reference | ✓ | 13557 | 0.0565 |  |  |  |  | text |
| T1 | T1 | C | Started job | Full sample |  | main | ✓ | 40103 | 0.0671 |  |  |  | <0.001 | text |
| T1 | T1 | C | Started job | Full sample |  | robustness |  |  |  |  | 0.0106*** | 0.0023 |  | Table B.5, panel Panel A, col (4), row AI Interviewer |
| T1 | T1 | C | Started job | Full sample |  | robustness |  |  |  |  | 0.0102*** | 0.0023 |  | Table B.5, panel Panel A, col (5), row AI Interviewer |
| T1 | T1 | C | Started job | Full sample |  | robustness |  |  |  |  | 0.0102*** | 0.0032 |  | Table B.5, panel Panel A, col (6), row AI Interviewer |
| T1 | C |  | Employed after one month | Full sample |  | reference | ✓ |  | 0.0498 |  |  |  |  | text |
| T1 | T1 | C | Employed after one month | Full sample |  | main | ✓ |  | 0.0589 |  |  |  |  | text |
| T1 | T1 | C | Employed after one month | Full sample |  | robustness |  |  |  |  | 0.0091*** | 0.0022 |  | Table B.5, panel Panel A, col (7), row AI Interviewer |
| T1 | T1 | C | Employed after one month | Full sample |  | robustness |  |  |  |  | 0.0088*** | 0.0021 |  | Table B.5, panel Panel A, col (8), row AI Interviewer |
| T1 | T1 | C | Employed after one month | Full sample |  | robustness |  |  |  |  | 0.0088*** | 0.0031 |  | Table B.5, panel Panel A, col (9), row AI Interviewer |
| T1 | C |  | Employed after two months | Full sample |  | reference | ✓ |  | 0.0463 |  |  |  |  | Table B.5, panel Panel B, col (1), row AI Interviewer |
| T1 | T1 | C | Employed after two months | Full sample |  | main | ✓ |  |  |  | 0.0087*** | 0.0021 |  | Table B.5, panel Panel B, col (1), row AI Interviewer |
| T1 | T1 | C | Employed after two months | Full sample |  | robustness |  |  |  |  | 0.0081*** | 0.0021 |  | Table B.5, panel Panel B, col (2), row AI Interviewer |
| T1 | T1 | C | Employed after two months | Full sample |  | robustness |  |  |  |  | 0.0081*** | 0.003 |  | Table B.5, panel Panel B, col (3), row AI Interviewer |
| T1 | C |  | Employed after three months | Full sample |  | reference | ✓ |  | 0.0442 |  |  |  |  | Table B.5, panel Panel B, col (4), row AI Interviewer |
| T1 | T1 | C | Employed after three months | Full sample |  | main | ✓ |  |  |  | 0.0081*** | 0.0021 |  | Table B.5, panel Panel B, col (4), row AI Interviewer |
| T1 | T1 | C | Employed after three months | Full sample |  | robustness |  |  |  |  | 0.0076*** | 0.002 |  | Table B.5, panel Panel B, col (5), row AI Interviewer |
| T1 | T1 | C | Employed after three months | Full sample |  | robustness |  |  |  |  | 0.0076*** | 0.0028 |  | Table B.5, panel Panel B, col (6), row AI Interviewer |
| T1 | C |  | Employed after four months | Full sample |  | reference | ✓ |  | 0.0438 |  |  |  |  | Table B.5, panel Panel B, col (7), row AI Interviewer |
| T1 | T1 | C | Employed after four months | Full sample |  | main | ✓ |  |  |  | 0.0082*** | 0.0021 |  | Table B.5, panel Panel B, col (7), row AI Interviewer |
| T1 | T1 | C | Employed after four months | Full sample |  | robustness |  |  |  |  | 0.0077*** | 0.002 |  | Table B.5, panel Panel B, col (8), row AI Interviewer |
| T1 | T1 | C | Employed after four months | Full sample |  | robustness |  |  |  |  | 0.0077*** | 0.0026 |  | Table B.5, panel Panel B, col (9), row AI Interviewer |
| T1 | C |  | Started job | Applicants who accepted an offer |  | reference | ✓ |  | 0.6884 |  |  |  |  | text |
| T1 | T1 | C | Started job | Applicants who accepted an offer |  | main | ✓ |  | 0.7336 |  |  |  | 0.003 | text |
| T1 | T1 | C | Started job | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0452*** | 0.0158 |  | Table B.6, panel Panel A, col (4), row AI Interviewer |
| T1 | T1 | C | Started job | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0364** | 0.0156 |  | Table B.6, panel Panel A, col (5), row AI Interviewer |
| T1 | T1 | C | Started job | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0364* | 0.0219 |  | Table B.6, panel Panel A, col (6), row AI Interviewer |
| T1 | C |  | Employed after one month | Applicants who accepted an offer |  | reference | ✓ |  | 0.606 |  |  |  |  | text |
| T1 | T1 | C | Employed after one month | Applicants who accepted an offer |  | main | ✓ |  | 0.6432 |  |  |  | 0.025 | text |
| T1 | T1 | C | Employed after one month | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0372** | 0.0167 |  | Table B.6, panel Panel A, col (7), row AI Interviewer |
| T1 | T1 | C | Employed after one month | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0351** | 0.0166 |  | Table B.6, panel Panel A, col (8), row AI Interviewer |
| T1 | T1 | C | Employed after one month | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0351* | 0.0194 |  | Table B.6, panel Panel A, col (9), row AI Interviewer |
| T1 | C |  | Employed after two months | Applicants who accepted an offer |  | reference | ✓ |  | 0.5634 |  |  |  |  | Table B.6, panel Panel B, col (1), row AI Interviewer |
| T1 | T1 | C | Employed after two months | Applicants who accepted an offer |  | main | ✓ |  |  |  | 0.0359** | 0.017 |  | Table B.6, panel Panel B, col (1), row AI Interviewer |
| T1 | T1 | C | Employed after two months | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0326* | 0.017 |  | Table B.6, panel Panel B, col (2), row AI Interviewer |
| T1 | T1 | C | Employed after two months | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0326 | 0.0201 |  | Table B.6, panel Panel B, col (3), row AI Interviewer |
| T1 | C |  | Employed after three months | Applicants who accepted an offer |  | reference | ✓ |  | 0.5371 |  |  |  |  | Table B.6, panel Panel B, col (4), row AI Interviewer |
| T1 | T1 | C | Employed after three months | Applicants who accepted an offer |  | main | ✓ |  |  |  | 0.0325* | 0.0171 |  | Table B.6, panel Panel B, col (4), row AI Interviewer |
| T1 | T1 | C | Employed after three months | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0287* | 0.0171 |  | Table B.6, panel Panel B, col (5), row AI Interviewer |
| T1 | T1 | C | Employed after three months | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0287 | 0.0183 |  | Table B.6, panel Panel B, col (6), row AI Interviewer |
| T1 | C |  | Employed after four months | Applicants who accepted an offer |  | reference | ✓ |  | 0.5326 |  |  |  |  | Table B.6, panel Panel B, col (7), row AI Interviewer |
| T1 | T1 | C | Employed after four months | Applicants who accepted an offer |  | main | ✓ |  |  |  | 0.0334* | 0.0171 |  | Table B.6, panel Panel B, col (7), row AI Interviewer |
| T1 | T1 | C | Employed after four months | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0297* | 0.0172 |  | Table B.6, panel Panel B, col (8), row AI Interviewer |
| T1 | T1 | C | Employed after four months | Applicants who accepted an offer |  | robustness |  |  |  |  | 0.0297* | 0.0172 |  | Table B.6, panel Panel B, col (9), row AI Interviewer |
| T1 | C |  | Accepted job offer | Full sample |  | reference | ✓ |  | 0.9364 |  |  |  |  | text |
| T1 | T1 | C | Accepted job offer | Full sample |  | main | ✓ |  | 0.9214 |  |  |  | 0.086 | text |
| T1 | C |  | Voluntary separation fraction | Hired applicants |  | reference | ✓ |  | 0.5825 |  |  |  |  | text |
| T1 | T1 | C | Voluntary separation fraction | Hired applicants |  | main | ✓ |  | 0.5881 |  |  |  | 0.95 | text |
| T1 | C |  | Percentage of topics covered | Full sample |  | reference | ✓ |  | 0.38 |  |  |  |  | text |
| T1 | T1 | C | Percentage of topics covered | Full sample |  | main | ✓ |  | 0.45 |  |  |  | <0.001 | text |
| T1 | C |  | Correlation actual with guideline topic order | Full sample |  | reference | ✓ |  | 0.33 |  |  |  |  | text |
| T1 | T1 | C | Correlation actual with guideline topic order | Full sample |  | main | ✓ |  | 0.53 |  |  |  | <0.001 | text |
| T1 | C |  | Similarity actual with guideline questions | Full sample |  | reference | ✓ |  | 0.43 |  |  |  |  | text |
| T1 | T1 | C | Similarity actual with guideline questions | Full sample |  | main | ✓ |  | 0.59 |  |  |  | <0.001 | text |
| T1 | C |  | Likelihood that interviewer next move is follow-up question | Responses with no specificity deficit |  | reference | ✓ |  |  |  |  |  |  | Figure 3, panel Panel A |
| T1 | T1 | C | Likelihood that interviewer next move is follow-up question | Responses with no specificity deficit |  | main | ✓ |  |  |  |  |  | <0.001 | Figure 3, panel Panel A |
| T1 | C |  | Likelihood that interviewer next move is follow-up question | Responses with a specificity deficit |  | reference | ✓ |  |  |  |  |  |  | Figure 3, panel Panel A |
| T1 | T1 | C | Likelihood that interviewer next move is follow-up question | Responses with a specificity deficit |  | main | ✓ |  |  |  |  |  | <0.001 | Figure 3, panel Panel A |
| T1 | C |  | Likelihood that interviewer next move is follow-up question | Responses with no substantive deficit |  | reference | ✓ |  |  |  |  |  |  | Figure 3, panel Panel B |
| T1 | T1 | C | Likelihood that interviewer next move is follow-up question | Responses with no substantive deficit |  | main | ✓ |  |  |  |  |  | <0.001 | Figure 3, panel Panel B |
| T1 | C |  | Likelihood that interviewer next move is follow-up question | Responses with a substantive deficit |  | reference | ✓ |  |  |  |  |  |  | Figure 3, panel Panel B |
| T1 | T1 | C | Likelihood that interviewer next move is follow-up question | Responses with a substantive deficit |  | main | ✓ |  |  |  |  |  | 0.692 | Figure 3, panel Panel B |
| T1 | C |  | Mean number of unique information elements elicited per interview | Full sample |  | reference | ✓ |  | 10.06 |  |  |  |  | text |
| T1 | T1 | C | Mean number of unique information elements elicited per interview | Full sample |  | main | ✓ |  | 14.67 |  |  |  | <0.001 | text |
| T1 | C |  | Interview score | Full sample |  | reference | ✓ |  | 1.9 |  |  |  |  | text |
| T1 | T1 | C | Interview score | Full sample |  | main | ✓ |  | 2.01 |  |  |  | <0.001 | text |
| T1 | C |  | Sentiment of interview justification (positive) | Full sample |  | reference | ✓ |  | 0.24 |  |  |  |  | text |
| T1 | T1 | C | Sentiment of interview justification (positive) | Full sample |  | main | ✓ |  | 0.31 |  |  |  | <0.001 | text |
| T1 | C |  | Interview is comprehensive | Full sample |  | reference | ✓ |  | 0.3879 |  |  |  |  | Table B.17, col (1), row Direct AI Interview |
| T1 | T1 | C | Interview is comprehensive | Full sample |  | main | ✓ |  |  |  | 0.0299*** | 0.0116 |  | Table B.17, col (1), row Direct AI Interview |
| T1 | T1 | C | Interview is comprehensive | Full sample |  | robustness |  |  |  |  | 0.0482*** | 0.0099 |  | Table B.17, col (2), row Direct AI Interview |
| T1 | C |  | Interview resulted in Screen-out | Full sample |  | reference | ✓ |  | 0.25 |  |  |  |  | text |
| T1 | T1 | C | Interview resulted in Screen-out | Full sample |  | main | ✓ |  | 0.07 |  |  |  |  | text |
| T1 | C |  | Interview resulted in Disengaged interaction | Full sample |  | reference | ✓ |  | 0.07 |  |  |  |  | Figure A.7 |
| T1 | T1 | C | Interview resulted in Disengaged interaction | Full sample |  | main | ✓ |  | 0.12 |  |  |  |  | Figure A.7 |
| T1 | C |  | Net promoter score | Full sample |  | reference | ✓ |  | 8.84 |  |  |  |  | text |
| T1 | T1 | C | Net promoter score | Full sample |  | main | ✓ |  | 8.97 |  |  |  | 0.25 | text |
| T1 | C |  | Perceived recruiter knowledgeable about the company | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived recruiter knowledgeable about the company | Full sample |  | main | ✓ |  |  |  |  |  | 0.58 | text |
| T1 | C |  | Perceived recruiter knowledgeable about the role | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived recruiter knowledgeable about the role | Full sample |  | main | ✓ |  |  |  |  |  | 0.11 | text |
| T1 | C |  | Perceived time was valued | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived time was valued | Full sample |  | main | ✓ |  |  |  |  |  | 0.24 | text |
| T1 | C |  | Perceived relevance of interview questions | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived relevance of interview questions | Full sample |  | main | ✓ |  |  |  |  |  | 0.044 | text |
| T1 | C |  | Perceived recruiter quality index | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived recruiter quality index | Full sample |  | main | ✓ |  |  |  |  |  | 0.92 | text |
| T1 | C |  | Interview perceived as stressful | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Interview perceived as stressful | Full sample |  | main | ✓ |  |  |  |  |  | 0.65 | text |
| T1 | C |  | Interview perceived as comfortable | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Interview perceived as comfortable | Full sample |  | main | ✓ |  |  |  |  |  | 0.69 | text |
| T1 | C |  | Interview perceived as natural | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Interview perceived as natural | Full sample |  | main | ✓ |  |  |  |  |  | 0.014 | text |
| T1 | C |  | Perceived interview quality index | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived interview quality index | Full sample |  | main | ✓ |  |  |  |  |  | 0.076 | text |
| T1 | C |  | Perceived follow-up flow | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived follow-up flow | Full sample |  | main | ✓ |  |  |  |  |  | 0.78 | text |
| T1 | C |  | Perceived frequency of feedback | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived frequency of feedback | Full sample |  | main | ✓ |  |  |  |  |  | 0.25 | text |
| T1 | C |  | Perceived fairness of interview | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived fairness of interview | Full sample |  | main | ✓ |  |  |  |  |  | 0.68 | text |
| T1 | C |  | Positive sentiment in open-ended feedback | Full sample |  | reference | ✓ |  | 0.52 |  |  |  |  | text |
| T1 | T1 | C | Positive sentiment in open-ended feedback | Full sample |  | main | ✓ |  | 0.71 |  |  |  | 0.005 | text |
| T1 | C |  | Received job offer | By interview score (std.) |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By interview score (std.) |  | main | ✓ |  |  |  | -0.047*** | 0.012 |  | Table 2, col (1), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By interview score (std.) |  | robustness |  |  |  |  | -0.029** | 0.012 |  | Table 2, col (2), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By interview score (std.) |  | robustness |  |  |  |  | -0.038*** | 0.011 |  | Table B.10, col (1), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By interview score (std.) |  | robustness |  |  |  |  | -0.026** | 0.011 |  | Table B.10, col (2), row Interview score (std.) × AI Interviewer |
| T1 | C |  | Received job offer | By language test score (std.) |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By language test score (std.) |  | main | ✓ |  |  |  | 0.028** | 0.012 |  | Table 2, col (1), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By language test score (std.) |  | robustness |  |  |  |  | 0.022* | 0.011 |  | Table 2, col (2), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By language test score (std.) |  | robustness |  |  |  |  | 0.015 | 0.011 |  | Table B.10, col (1), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By language test score (std.) |  | robustness |  |  |  |  | 0.015 | 0.01 |  | Table B.10, col (2), row Language test score (std.) × AI Interviewer |
| T1 | C |  | Received job offer | By analytical test score (std.) |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By analytical test score (std.) |  | main | ✓ |  |  |  | -0.003 | 0.012 |  | Table 2, col (1), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By analytical test score (std.) |  | robustness |  |  |  |  | 0.001 | 0.012 |  | Table 2, col (2), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By analytical test score (std.) |  | robustness |  |  |  |  | -0.003 | 0.011 |  | Table B.10, col (1), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | By analytical test score (std.) |  | robustness |  |  |  |  | 0.001 | 0.011 |  | Table B.10, col (2), row Analytical test score (std.) × AI Interviewer |
| T1 | C |  | Received job offer | Recruiters who consider interview <= test (survey), by interview score (std.) |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (1), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview <= test (survey), by interview score (std.) |  | main | ✓ |  |  |  | -0.021 | 0.018 |  | Table B.11, col (1), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview <= test (survey), by interview score (std.) |  | robustness |  |  |  |  | -0.024 | 0.017 |  | Table B.11, col (2), row Interview score (std.) × AI Interviewer |
| T1 | C |  | Received job offer | Recruiters who consider interview <= test (survey), by language test score (std.) |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (1), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview <= test (survey), by language test score (std.) |  | main | ✓ |  |  |  | 0.042** | 0.017 |  | Table B.11, col (1), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview <= test (survey), by language test score (std.) |  | robustness |  |  |  |  | 0.036** | 0.016 |  | Table B.11, col (2), row Language test score (std.) × AI Interviewer |
| T1 | C |  | Received job offer | Recruiters who consider interview <= test (survey), by analytical test score (std.) |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (1), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview <= test (survey), by analytical test score (std.) |  | main | ✓ |  |  |  | -0.001 | 0.018 |  | Table B.11, col (1), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview <= test (survey), by analytical test score (std.) |  | robustness |  |  |  |  | 0.006 | 0.017 |  | Table B.11, col (2), row Analytical test score (std.) × AI Interviewer |
| T1 | C |  | Received job offer | Recruiters who consider interview > test (survey), by interview score (std.) |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (3), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview > test (survey), by interview score (std.) |  | main | ✓ |  |  |  | -0.086*** | 0.029 |  | Table B.11, col (3), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview > test (survey), by interview score (std.) |  | robustness |  |  |  |  | -0.059* | 0.031 |  | Table B.11, col (4), row Interview score (std.) × AI Interviewer |
| T1 | C |  | Received job offer | Recruiters who consider interview > test (survey), by language test score (std.) |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (3), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview > test (survey), by language test score (std.) |  | main | ✓ |  |  |  | 0.045 | 0.031 |  | Table B.11, col (3), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview > test (survey), by language test score (std.) |  | robustness |  |  |  |  | 0.038 | 0.032 |  | Table B.11, col (4), row Language test score (std.) × AI Interviewer |
| T1 | C |  | Received job offer | Recruiters who consider interview > test (survey), by analytical test score (std.) |  | reference | ✓ |  |  |  |  |  |  | Table B.11, col (3), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview > test (survey), by analytical test score (std.) |  | main | ✓ |  |  |  | 0.026 | 0.032 |  | Table B.11, col (3), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | Recruiters who consider interview > test (survey), by analytical test score (std.) |  | robustness |  |  |  |  | 0.031 | 0.031 |  | Table B.11, col (4), row Analytical test score (std.) × AI Interviewer |
| T1 | C2 |  | Choice of Interviewer (AI = 1) | By perceived impact of AI on applicant |  | reference | ✓ |  |  |  |  |  |  | Table B.14, col (1), row Perceived impact of AI on applicant (direction) |
| T1 | T2 | C2 | Choice of Interviewer (AI = 1) | By perceived impact of AI on applicant |  | main | ✓ |  |  |  | 0.058 | 0.04 |  | Table B.14, col (1), row Perceived impact of AI on applicant (direction) |
| T1 | T2 | C2 | Choice of Interviewer (AI = 1) | By perceived impact of AI on applicant |  | robustness |  |  |  |  | 0.108** | 0.043 |  | Table B.14, col (2), row Perceived impact of AI on applicant (direction) |
| T1 | C |  | Average job offer rate (%) | By number of applications assigned to recruiter |  | reference | ✓ |  |  |  |  |  |  | Table E.1, col (2), row Number of applications assigned to recruiter × AI Interviewer |
| T1 | T1 | C | Average job offer rate (%) | By number of applications assigned to recruiter |  | main | ✓ |  |  |  | 0.00007** | 3e-05 |  | Table E.1, col (2), row Number of applications assigned to recruiter × AI Interviewer |

### Checks: 60 failing, 297 warnings

- **fail** `tasks[0].results[60].stats` quote_not_found: quote not found in the PDF text (p. 27): "Figure 3: Panel A p-value (No specificity deficit): p < 0.001; Panel A p-value (Specificity deficit): p < 0.001; Panel B"
- **fail** `tasks[0].results[60].effect` quote_not_found: quote not found in the PDF text (p. 27): "Figure 3: Panel A p-value (No specificity deficit): p < 0.001; Panel A p-value (Specificity deficit): p < 0.001; Panel B"
- **fail** `tasks[0].results[62].stats` quote_not_found: quote not found in the PDF text (p. 27): "Figure 3: Panel A p-value (No specificity deficit): p < 0.001; Panel A p-value (Specificity deficit): p < 0.001; Panel B"
- **fail** `tasks[0].results[62].effect` quote_not_found: quote not found in the PDF text (p. 27): "Figure 3: Panel A p-value (No specificity deficit): p < 0.001; Panel A p-value (Specificity deficit): p < 0.001; Panel B"
- **fail** `tasks[0].results[64].stats` quote_not_found: quote not found in the PDF text (p. 27): "Figure 3: Panel A p-value (No specificity deficit): p < 0.001; Panel A p-value (Specificity deficit): p < 0.001; Panel B"
- **fail** `tasks[0].results[64].effect` quote_not_found: quote not found in the PDF text (p. 27): "Figure 3: Panel A p-value (No specificity deficit): p < 0.001; Panel A p-value (Specificity deficit): p < 0.001; Panel B"
- **fail** `tasks[0].results[66].stats` quote_not_found: quote not found in the PDF text (p. 27): "Figure 3: Panel B p-value (Substantive deficit): p = 0.692"
- **fail** `tasks[0].results[66].effect` quote_not_found: quote not found in the PDF text (p. 27): "Figure 3: Panel B p-value (Substantive deficit): p = 0.692"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.087 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 0.0973 does not appear in its quote
- **fail** `tasks[0].results[6].effect:effect_value` number_not_in_quote: effect_value = 0.0106 does not appear in its quote
- **fail** `tasks[0].results[7].effect:effect_value` number_not_in_quote: effect_value = 0.0106 does not appear in its quote
- **fail** `tasks[0].results[8].effect:effect_value` number_not_in_quote: effect_value = 0.0102 does not appear in its quote
- **fail** `tasks[0].results[9].effect:effect_value` number_not_in_quote: effect_value = 0.0102 does not appear in its quote
- **fail** `tasks[0].results[11].effect:effect_value` number_not_in_quote: effect_value = 0.0091 does not appear in its quote
- **fail** `tasks[0].results[12].effect:effect_value` number_not_in_quote: effect_value = 0.0091 does not appear in its quote
- **fail** `tasks[0].results[13].effect:effect_value` number_not_in_quote: effect_value = 0.0088 does not appear in its quote
- **fail** `tasks[0].results[14].effect:effect_value` number_not_in_quote: effect_value = 0.0088 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 0.0463 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 0.0442 does not appear in its quote
- **fail** `tasks[0].results[21].effect:effect_value` number_not_in_quote: effect_value = 0.0076 does not appear in its quote
- **fail** `tasks[0].results[22].effect:effect_value` number_not_in_quote: effect_value = 0.0076 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 0.0438 does not appear in its quote
- **fail** `tasks[0].results[24].effect:effect_value` number_not_in_quote: effect_value = 0.0082 does not appear in its quote
- **fail** `tasks[0].results[25].effect:effect_value` number_not_in_quote: effect_value = 0.0077 does not appear in its quote
- **fail** `tasks[0].results[26].effect:effect_value` number_not_in_quote: effect_value = 0.0077 does not appear in its quote
- **fail** `tasks[0].results[28].effect:effect_value` number_not_in_quote: effect_value = 0.0452 does not appear in its quote
- **fail** `tasks[0].results[30].effect:effect_value` number_not_in_quote: effect_value = 0.0364 does not appear in its quote
- **fail** `tasks[0].results[31].effect:effect_value` number_not_in_quote: effect_value = 0.0364 does not appear in its quote
- **fail** `tasks[0].results[33].effect:effect_value` number_not_in_quote: effect_value = 0.0372 does not appear in its quote
- **fail** `tasks[0].results[34].effect:effect_value` number_not_in_quote: effect_value = 0.0372 does not appear in its quote
- **fail** `tasks[0].results[35].effect:effect_value` number_not_in_quote: effect_value = 0.0351 does not appear in its quote
- **fail** `tasks[0].results[36].effect:effect_value` number_not_in_quote: effect_value = 0.0351 does not appear in its quote
- **fail** `tasks[0].results[42].effect:effect_value` number_not_in_quote: effect_value = 0.0325 does not appear in its quote
- **fail** `tasks[0].results[43].effect:effect_value` number_not_in_quote: effect_value = 0.0287 does not appear in its quote
- **fail** `tasks[0].results[44].effect:effect_value` number_not_in_quote: effect_value = 0.0287 does not appear in its quote
- **fail** `tasks[0].results[46].effect:effect_value` number_not_in_quote: effect_value = 0.0334 does not appear in its quote
- **fail** `tasks[0].results[47].effect:effect_value` number_not_in_quote: effect_value = 0.0297 does not appear in its quote
- **fail** `tasks[0].results[48].effect:effect_value` number_not_in_quote: effect_value = 0.0297 does not appear in its quote
- **fail** `tasks[0].results[50].effect:effect_value` number_not_in_quote: effect_value = -0.015 does not appear in its quote
- **fail** `tasks[0].results[52].effect:effect_value` number_not_in_quote: effect_value = 0.0056 does not appear in its quote
- **fail** `tasks[0].results[54].effect:effect_value` number_not_in_quote: effect_value = 0.07 does not appear in its quote
- **fail** `tasks[0].results[56].effect:effect_value` number_not_in_quote: effect_value = 0.2 does not appear in its quote
- **fail** `tasks[0].results[58].effect:effect_value` number_not_in_quote: effect_value = 0.16 does not appear in its quote
- **fail** `tasks[0].results[68].effect:effect_value` number_not_in_quote: effect_value = 4.61 does not appear in its quote
- **fail** `tasks[0].results[70].effect:effect_value` number_not_in_quote: effect_value = 0.11 does not appear in its quote
- **fail** `tasks[0].results[72].effect:effect_value` number_not_in_quote: effect_value = 0.07 does not appear in its quote
- **fail** `tasks[0].results[73].stats:mean` number_not_in_quote: mean = 0.3879 does not appear in its quote
- **fail** `tasks[0].results[77].effect:effect_value` number_not_in_quote: effect_value = -0.18 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = 0.07 does not appear in its quote
- **fail** `tasks[0].results[79].effect:effect_value` number_not_in_quote: effect_value = 0.05 does not appear in its quote
- **fail** `tasks[0].results[81].effect:effect_value` number_not_in_quote: effect_value = 0.13 does not appear in its quote
- **fail** `tasks[0].results[107].effect:effect_value` number_not_in_quote: effect_value = 0.19 does not appear in its quote
- **fail** `tasks[0].results[134].effect:effect_value` number_not_in_quote: effect_value = -0.059 does not appear in its quote
- **fail** `tasks[0].results[136].effect:effect_value` number_not_in_quote: effect_value = 0.045 does not appear in its quote
- **fail** `tasks[0].results[137].effect:effect_value` number_not_in_quote: effect_value = 0.038 does not appear in its quote
- **fail** `tasks[0].results[140].effect:effect_value` number_not_in_quote: effect_value = 0.031 does not appear in its quote
- **fail** `tasks[0].results[145].effect:effect_value` number_not_in_quote: effect_value = 7e-05 does not appear in its quote
- **fail** `estimates[e62_main]` source_cell_mismatch: effect 7e-05 is not printed in the cited cell “0.00007**” (Table E.1, row “Number of applications assigned to recruiter × AI Interviewer”, column “(2)”)
- **fail** `estimates[e62_main]` effect_reported_mismatch: effect_value 7e-05 is not in effect_reported “0.00007**”
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 13557 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 40103 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 53660 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0028 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.0026 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.0037 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 13557 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 40103 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 53660 is not in the quote (counts are often stated elsewhere)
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
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.0028 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.0026 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.0158 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.0156 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.0219 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.0167 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.0166 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.0194 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.0201 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 4; outcomes 35 of 43
- estimands: 45 in both runs, 17 only here, 10 only in r2
- estimates: 6 stable, 11 with a differing field, 78 without a counterpart in r2, 10 extra in r2 (4 matched by their cell under another estimand)
- design cells equal: study 13/14, tasks 4/4, arms 19/24
- design cells over 0 runs and the primary: 37 agree, 9 settled by a majority (uncertainty marker), 2 unsettled (for a coder)

Disagreements:

- `tasks[0].results[2]`: estimate e1_rob1: run r2 gives role=main
- `tasks[0].results[6]`: estimate e2_main: run r2 gives n_ref=None, n_treat=None, mean_treat=None, se=0.0023
- `tasks[0].results[12]`: estimate e3_rob1: run r2 gives role=main
- `tasks[0].results[17]`: estimate e4_rob1: run r2 gives mean_ref=0.0442, n_obs=53660, role=main
- `tasks[0].results[28]`: estimate e7_main: run r2 gives mean_treat=None, n_obs=4708, se=0.0158, p_value=None
- `tasks[0].results[34]`: estimate e8_rob1: run r2 gives role=main
- `tasks[0].results[68]`: estimate e22_main: run r2 gives effect_value=None
- `tasks[0].results[107]`: estimate e51_main: run r2 gives mean_ref=52.0, mean_treat=71.0, effect_value=None, p_value=None
- `tasks[0].results[109]`: estimate e52_main: run r2 gives n_obs=9864, effect_value=-0.029
- `tasks[0].results[114]`: estimate e53_main: run r2 gives n_obs=9864, effect_value=0.022, se=0.011
- `tasks[0].results[119]`: estimate e54_main: run r2 gives n_obs=9864, effect_value=0.001
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also yes (1)
- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('other',) (1)
- `study.focus_dimension`: ('supply',) by 2 of 3 readings; also ('demand', 'supply') (1)
- `tasks[0].task_label`: 'evaluation_selection' by 2 of 3 readings; also other (1)
- `tasks[0].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also recipients (1)
- `tasks[0].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also recipients (1)
- `tasks[0].arms[1].ai_role`: 'ai_only' by 2 of 3 readings; also human_review (1)
- `tasks[0].arms[2].sample_population_type`: 'general_population' by 2 of 3 readings; also recipients (1)
- `tasks[0].arms[2].ai_role`: 3 readings, no majority: other (1), human_review (1), ai_only (1)
- `tasks[0].arms[3].sample_population_type`: 2 readings, no majority: recipients (1), general_population (1)
