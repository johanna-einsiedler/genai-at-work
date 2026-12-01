# Split extraction, a trial — Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews (c4c607a8514d)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 466,659 input and 183,536 output tokens, about $3.14. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Job interview and recruitment process | Applicants go through a recruitment process including a job interview, followed by an assessment and a hiring decision. | Applicants for entry-level customer service jobs | p. 3 ✓ “Applicants were randomly assigned to be interviewed by either human recruiters or AI voice agents” |
| T2 | Customer service work | Workers handle customer service requests and are evaluated on performance metrics. | Hired applicants | p. 12 ✓ “After completing training, applicants begin regular employment with the client.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human Interviewer | Interviewed by a human recruiter | Applicants for entry-level customer service jobs | 13557 | p. 14 ✓ “13,557 applications (20.22%) were randomized into the Human Interviewer condition” | p. 13 ✓ “In the Human Interviewer condition, applicants are interviewed by a human recruiter.” |
| T1 | T1 |  |  | AI Interviewer | Interviewed by an AI voice agent | Applicants for entry-level customer service jobs | 40103 | p. 14 ✓ “40,103 applications (59.81%) were randomized into the AI Interviewer condition” | p. 13 ✓ “In the AI Interviewer condition, applicants are instead interviewed by an AI voice agent.” |
| T2 | T1 |  |  | Choice of Interviewer | Choice between a human recruiter and an AI voice agent | Applicants for entry-level customer service jobs | 13396 | p. 14 ✓ “and 13,396 (19.98%) into the Choice of Interviewer condition” | p. 13 ✓ “in the Choice of Interviewer condition, applicants can choose whether a human or an AI voice agent will interview them.” |
| C2 | T2 | yes | no_ai_concurrent | Hired from Human Interviewer | Regular customer service work after being hired through a human-led interview | Hired applicants |  |  | p. 19 ✓ “the Human Interviewer condition” |
| T3 | T2 |  |  | Hired from AI Interviewer | Regular customer service work after being hired through an AI-led interview | Hired applicants |  |  | p. 19 ✓ “workers hired in the AI Interviewer condition” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_job_offer | Received job offer | indicator | up | labour_market |  | employment_hiring | worker | firm records | p. 16 ✓ “We first examine whether applicants receive a job offer” |
| out_started_job | Started job | indicator | up | labour_market |  | employment_hiring | worker | firm records | p. 16 ✓ “The same pattern appears for job starts” |
| out_retention | Employed after | indicator | up | labour_market |  | employment_hiring | worker | firm records | p. 12 ✓ “retention rate among applicants, as the client firms compensate them for hires who remain employed” |
| out_voluntary_separation | Separation was voluntary | indicator | neutral | labour_market |  | employment_hiring | worker | firm records | p. 18 ✓ “whether separation was voluntary (i.e., initiated by the employee) or involuntary” |
| out_handle_time | Average handle time | minutes | down | performance | duration | productivity_time | worker | system data | p. 19 ✓ “The first is average handle time, the average number of minutes a worker spends handling a customer request from start to finish.” |
| out_qa_score | Quality assurance | score (0-100) | up | performance | rating | productivity_quality | worker | employer review | p. 19 ✓ “The second is the quality assurance score (between 0 and 100), the employer’s assessment of a worker’s quality in handling customer requests” |
| out_csat | Customer satisfaction | score (0-100) | up | performance | rating | productivity_quality | recipient | customer feedback | p. 19 ✓ “The third is the customer satisfaction score (between 0 and 100), which measures customer feedback elicited after a request.” |
| out_topic_coverage | Percentage of topics covered | percentage | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | AI transcript analysis | p. 23 ✓ “the percentage of topics covered, i.e., how many out of all topics the recruiter covered” |
| out_topic_order | Correlation of actual with guideline topic order | Kendall's tau | up | performance | other | other | output | AI transcript analysis | p. 23 ✓ “the correlation of the actual with guideline topic order (using Kendall’s τ), measuring how closely recruiters followed the guideline topic order” |
| out_guideline_similarity | Similarity of actual with guideline questions | cosine similarity | up | performance | other | other | output | AI transcript analysis | p. 23 ✓ “the similarity of the actual with guideline questions, measuring how closely recruiters phrased questions following the guidelines.” |
| out_distance_score | Distance between average and actual recruiter question | distance score | neutral | performance | dispersion | performance_dispersion | output | AI transcript analysis | p. 24 ✓ “we compute the distance between each recruiter’s question embedding and the centroid embedding of all recruiters for that topic” |
| out_follow_up_rate | Likelihood that interviewer next move is follow-up question | indicator | neutral | behaviour |  | other | worker | AI transcript analysis | p. 27 ✓ “we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question depending on whether the applicant’s response showed a specificity deficit or a substantive deficit.” |
| out_unique_info | Number of unique information elements elicited | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | AI transcript analysis | p. 26 ✓ “we construct the variable number of unique information elements elicited, which measures the number of distinct information elements for which the interview collected sufficient information.” |
| out_exchanges | Number of exchanges interviewer-applicant | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | AI transcript analysis | p. 28 ✓ “the number of exchanges between the interviewer and the applicant” |
| out_vocab_richness | Vocabulary richness score | score | up | performance | rating | productivity_quality | worker | AI transcript analysis | p. 28 ✓ “vocabulary richness” |
| out_syntactic_complexity | Syntactic complexity score | score | up | performance | rating | productivity_quality | worker | AI transcript analysis | p. 28 ✓ “syntactic complexity” |
| out_discourse_marker | Discourse marker frequency | frequency | neutral | behaviour |  | other | worker | AI transcript analysis | p. 28 ✓ “frequency of discourse markers (sequential, causal, and clarifying words)” |
| out_style_match | Linguistic style match index | index | neutral | behaviour |  | other | worker | AI transcript analysis | p. 28 ✓ “an index of linguistic style matching between the interviewer and the applicant.” |
| out_filler_word | Filler word frequency | frequency | down | behaviour |  | other | worker | AI transcript analysis | p. 28 ✓ “frequency of filler words” |
| out_applicant_questions | Number of questions by applicant | count | neutral | behaviour |  | other | worker | AI transcript analysis | p. 28 ✓ “the number of questions posed by the applicant.” |
| out_backchannel_cue | Backchannel cue frequency | frequency | neutral | behaviour |  | other | worker | AI transcript analysis | p. 28 ✓ “frequency of backchannel cues (short cues indicating attention or agreement).” |
| out_interview_score | Interview score by recruiter | score (1-3) | up | performance | rating | productivity_quality | output | recruiter rating | p. 22 ✓ “the score (1, 2, 3) with which recruiters rate applicants’ interview performance” |
| out_justification_sentiment | Positive sentiment in interview justification | fraction | up | performance | rating | productivity_quality | output | AI transcript analysis | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment” |
| out_weight_interview | Predictive weight of interview score on job offer | coefficient | neutral | behaviour |  | other | worker | regression | p. 31 ✓ “the interview score is significantly less predictive.” |
| out_weight_language | Predictive weight of language test score on job offer | coefficient | neutral | behaviour |  | other | worker | regression | p. 31 ✓ “The language score is significantly more predictive of offers in AI Interviewer” |
| out_weight_analytical | Predictive weight of analytical test score on job offer | coefficient | neutral | behaviour |  | other | worker | regression | p. 32 ✓ “Analytical test score (std.) × AI Interviewer” |
| out_comprehensive | Interview is comprehensive | indicator | up | performance | pass_rate | productivity_quality | output | AI transcript analysis | p. 83 ✓ “We find that the largest share of interviews is classified as comprehensive interviews” |
| out_acceptance | Accepted job offer | indicator | up | behaviour |  | adoption_usage | worker | firm records | p. 34 ✓ “influence their decision about whether to accept a job offer.” |
| out_nps | Net promoter score | score (1-10) | up | subjective |  | secondary_outcome | worker | applicant survey | p. 34 ✓ “the NPS – how applicants rate their propensity to recommend the recruiting firm to a friend” |
| out_knowledge_company | Recruiter knowledgeable about company | score | up | subjective |  | secondary_outcome | worker | applicant survey | p. 35 ✓ “how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm” |
| out_knowledge_role | Recruiter knowledgeable about role | score | up | subjective |  | secondary_outcome | worker | applicant survey | p. 35 ✓ “how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm (p = 0.58, t-test) or the role” |
| out_time_valued | Time valued during recruitment process | score | up | subjective |  | secondary_outcome | worker | applicant survey | p. 35 ✓ “the extent to which applicants felt their time was valued by the recruiter” |
| out_relevant_questions | Questions relevant to job | score | up | subjective |  | secondary_outcome | worker | applicant survey | p. 35 ✓ “the perceived relevance of the interview questions, with applicants rating the AI voice agent as asking slightly more relevant questions” |
| out_recruiter_quality_index | Perceived recruiter quality index | index | up | subjective |  | secondary_outcome | worker | applicant survey | p. 35 ✓ “The index of perceived recruiter quality, which averages the individual items” |
| out_stress | Interview stressful | score | down | subjective |  | secondary_outcome | worker | applicant survey | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful” |
| out_comfort | Interview comfortable | score | up | subjective |  | secondary_outcome | worker | applicant survey | p. 35 ✓ “and more comfortable” |
| out_naturalness | Interview natural | score | up | subjective |  | secondary_outcome | worker | applicant survey | p. 35 ✓ “applicants rate the interview experience with the AI voice agent as significantly less natural” |
| out_interview_quality_index | Perceived interview quality index | index | up | subjective |  | secondary_outcome | worker | applicant survey | p. 35 ✓ “This results in a higher index of perceived interview quality” |
| out_follow_up_survey | Follow-up flow and frequency of feedback | score | up | subjective |  | secondary_outcome | worker | applicant survey | p. 35 ✓ “When asked about the follow-up flow and the frequency of feedback, the applicants in both treatments rate their experience similarly” |
| out_fairness | Interview fair | score | up | subjective |  | secondary_outcome | worker | applicant survey | p. 35 ✓ “When asked to rate the fairness of their interview, applicants rate it similarly across both treatments” |
| out_open_feedback_sentiment | Positive sentiment in open-ended survey response | fraction | up | subjective |  | secondary_outcome | worker | AI transcript analysis | p. 35 ✓ “We use sentiment analysis to classify whether applicants express negative, positive, or neutral sentiment in their text.” |
| out_language_score | Language test score | score (1-6) | up | performance | rating | productivity_quality | worker | standardized test | p. 11 ✓ “The language component assesses applicants’ writing and reading capabilities in English through classic language testing tasks.” |
| out_analytical_score | Analytical test score | score (0-100) | up | performance | rating | productivity_quality | worker | standardized test | p. 11 ✓ “The quantitative skill component consists of three individual parts: attention to detail, verbal reasoning, and numerical ability.” |
| out_recruiter_offer_rate | Average job offer rate (recruiter level) | percentage | up | behaviour |  | other | worker | firm records | p. 33 ✓ “we calculate the average offer rate of each recruiter, separately for the Human Interviewer and AI Interviewer conditions.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_job_offer | T1 | T1 vs C | out_job_offer | full sample |  | ai_vs_no_ai |  | Figure 1, Table B.5, Table B.10 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Received job offer | p. 16 ✓ “The likelihood of receiving a job offer is 8.70% in the Human Interviewer condition (1,179 out of 13,557 applicants) and 9.73% in the AI Interviewer condition” |
| est_started_job | T1 | T1 vs C | out_started_job | full sample |  | ai_vs_no_ai |  | Figure 1, Table B.5 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Started job | p. 16 ✓ “The same pattern appears for job starts: 5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job” |
| est_retention_1m | T1 | T1 vs C | out_retention | full sample | one month | ai_vs_no_ai |  | Figure 1, Table B.5 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, at one month | p. 16 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” |
| est_retention_2m | T1 | T1 vs C | out_retention | full sample | two months | ai_vs_no_ai |  | Figure 1, Table B.5 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, at two months | p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months” |
| est_retention_3m | T1 | T1 vs C | out_retention | full sample | three months | ai_vs_no_ai |  | Figure 1, Table B.5 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, at three months | p. 17 ✓ “18% higher after three months” |
| est_retention_4m | T1 | T1 vs C | out_retention | full sample | four months | ai_vs_no_ai |  | Figure 1, Table B.5 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, at four months | p. 17 ✓ “and 19% higher after four months (p < 0.001, p < 0.001, and p < 0.001, respectively, two-sample proportion tests).” |
| est_started_job_acc | T1 | T1 vs C | out_started_job | applicants who accepted an offer |  | ai_vs_no_ai |  | Figure A.3, Table B.6 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Started job, for applicants who accepted an offer | p. 17 ✓ “Among applicants who accepted an offer, 68.84% in Human Interviewer and 73.36% in AI Interviewer successfully start their job.” |
| est_retention_1m_acc | T1 | T1 vs C | out_retention | applicants who accepted an offer | one month | ai_vs_no_ai |  | Figure A.3, Table B.6 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, for applicants who accepted an offer, at one month | p. 17 ✓ “After one month, 60.60% and 64.32%, respectively, are still employed.” |
| est_retention_2m_acc | T1 | T1 vs C | out_retention | applicants who accepted an offer | two months | ai_vs_no_ai |  | Figure A.3, Table B.6 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, for applicants who accepted an offer, at two months | p. 18 ✓ “after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed” |
| est_retention_3m_acc | T1 | T1 vs C | out_retention | applicants who accepted an offer | three months | ai_vs_no_ai |  | Figure A.3, Table B.6 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, for applicants who accepted an offer, at three months | p. 18 ✓ “after three months, these numbers are 53.71% and 56.96% ( p = 0.057)” |
| est_retention_4m_acc | T1 | T1 vs C | out_retention | applicants who accepted an offer | four months | ai_vs_no_ai |  | Figure A.3, Table B.6 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, for applicants who accepted an offer, at four months | p. 18 ✓ “and after four months, they are 53.26% and 56.60% ( p = 0.050).” |
| est_voluntary_separation | T2 | T3 vs C2 | out_voluntary_separation | full sample |  | ai_vs_no_ai |  |  | In Customer service work, Hired from AI Interviewer versus Hired from Human Interviewer on Separation was voluntary | p. 18 ✓ “58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” |
| est_handle_time | T2 | T3 vs C2 | out_handle_time | full sample |  | ai_vs_no_ai |  | Table 1 | In Customer service work, Hired from AI Interviewer versus Hired from Human Interviewer on Average handle time | p. 19 ✓ “Workers in the AI Interviewer condition take slightly longer to handle requests” |
| est_qa_score | T2 | T3 vs C2 | out_qa_score | full sample |  | ai_vs_no_ai |  | Table 1 | In Customer service work, Hired from AI Interviewer versus Hired from Human Interviewer on Quality assurance | p. 20 ✓ “The dependent variable in (3)-(4) is a monthly quality assurance score (from 0 to 100) by the employer about the worker” |
| est_csat | T2 | T3 vs C2 | out_csat | full sample |  | ai_vs_no_ai |  | Table 1 | In Customer service work, Hired from AI Interviewer versus Hired from Human Interviewer on Customer satisfaction | p. 19 ✓ “while customers are also slightly more likely to be satisfied.” |
| est_topic_coverage | T1 | T1 vs C | out_topic_coverage | full sample |  | ai_vs_no_ai |  | Figure 2, Figure A.4 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Percentage of topics covered | p. 23 ✓ “an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%” |
| est_topic_order | T1 | T1 vs C | out_topic_order | full sample |  | ai_vs_no_ai |  | Figure 2, Figure A.4 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Correlation of actual with guideline topic order | p. 23 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer” |
| est_guideline_similarity | T1 | T1 vs C | out_guideline_similarity | full sample |  | ai_vs_no_ai |  | Figure 2, Figure A.4 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Similarity of actual with guideline questions | p. 23 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer” |
| est_distance_intro | T1 | T1 vs C | out_distance_score | Introduction |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Introduction | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_source | T1 | T1 vs C | out_distance_score | Source verification |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Source verification | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_location | T1 | T1 vs C | out_distance_score | Location and commute |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Location and commute | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_mot_goals | T1 | T1 vs C | out_distance_score | Motivation & attrition risks – Motivation and goals |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Motivation and goals | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_mot_shifting | T1 | T1 vs C | out_distance_score | Motivation & attrition risks – Shifting schedule |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Shifting schedule | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_mot_age | T1 | T1 vs C | out_distance_score | Motivation & attrition risks – Age verification |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Age verification | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_mot_training | T1 | T1 vs C | out_distance_score | Motivation & attrition risks – Training |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Training | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_mot_vacation | T1 | T1 vs C | out_distance_score | Motivation & attrition risks – Planned vacation |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Planned vacation | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_mot_other | T1 | T1 vs C | out_distance_score | Motivation & attrition risks – Other |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Other | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_education | T1 | T1 vs C | out_distance_score | Education verification |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Education verification | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_compensation | T1 | T1 vs C | out_distance_score | Compensation expectations |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Compensation expectations | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_employment | T1 | T1 vs C | out_distance_score | Employment history |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Employment history | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_rehire | T1 | T1 vs C | out_distance_score | Re-hire eligibility check |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Re-hire eligibility check | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_availability | T1 | T1 vs C | out_distance_score | Availability |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Availability | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_data_verif | T1 | T1 vs C | out_distance_score | Data verification |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Data verification | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_needs | T1 | T1 vs C | out_distance_score | Needs assessment |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Needs assessment | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_profiling | T1 | T1 vs C | out_distance_score | Profiling |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Profiling | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_further | T1 | T1 vs C | out_distance_score | Further procedure |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Further procedure | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_referral | T1 | T1 vs C | out_distance_score | Wrap-up & referrals – Referral |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Wrap-up & referrals – Referral | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_distance_closing | T1 | T1 vs C | out_distance_score | Wrap-up & referrals – Closing |  | ai_vs_no_ai |  | Table B.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Wrap-up & referrals – Closing | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer” |
| est_follow_up_no_spec | T1 | T1 vs C | out_follow_up_rate | responses with no specificity deficit |  | ai_vs_no_ai |  | Figure 3, Figure A.6 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for responses with no specificity deficit | p. 27 ✓ “human interviewers have a significantly higher Adaptive follow-up rate for answers classified as sufficient” |
| est_follow_up_spec | T1 | T1 vs C | out_follow_up_rate | responses with specificity deficit |  | ai_vs_no_ai |  | Figure 3, Figure A.6 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for responses with specificity deficit | p. 27 ✓ “only a small, albeit statistically significant, difference for specificity deficit” |
| est_follow_up_no_subs | T1 | T1 vs C | out_follow_up_rate | responses with no substantive deficit |  | ai_vs_no_ai |  | Figure 3, Figure A.6 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for responses with no substantive deficit | p. 27 ✓ “human interviewers have a significantly higher Adaptive follow-up rate for answers classified as sufficient” |
| est_follow_up_subs | T1 | T1 vs C | out_follow_up_rate | responses with substantive deficit |  | ai_vs_no_ai |  | Figure 3, Figure A.6 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for responses with substantive deficit | p. 27 ✓ “we find no difference between AI and human interviewers for substantive deficit” |
| est_unique_info_topic | T1 | T1 vs C | out_unique_info | topic-opening questions only |  | ai_vs_no_ai |  | Figure 3, Figure A.5 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Number of unique information elements elicited, for topic-opening questions only | p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview... In AI Interviewer, the corresponding numbers are 13.02” |
| est_unique_info_follow | T1 | T1 vs C | out_unique_info | topic-opening and follow-up questions |  | ai_vs_no_ai |  | Figure 3, Figure A.5 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Number of unique information elements elicited, for topic-opening and follow-up questions | p. 27 ✓ “including Adaptive follow-up questions increases this number to 10.06... In AI Interviewer, the corresponding numbers are... 14.67” |
| est_exchanges | T1 | T1 vs C | out_exchanges | full sample |  | ai_vs_no_ai |  | Figure 4 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Number of exchanges interviewer-applicant | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| est_vocab_richness | T1 | T1 vs C | out_vocab_richness | full sample |  | ai_vs_no_ai |  | Figure 4 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Vocabulary richness score | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly” |
| est_syntactic_complexity | T1 | T1 vs C | out_syntactic_complexity | full sample |  | ai_vs_no_ai |  | Figure 4 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Syntactic complexity score | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly” |
| est_discourse_marker | T1 | T1 vs C | out_discourse_marker | full sample |  | ai_vs_no_ai |  | Figure 4 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Discourse marker frequency | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly” |
| est_style_match | T1 | T1 vs C | out_style_match | full sample |  | ai_vs_no_ai |  | Figure 4 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Linguistic style match index | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly” |
| est_filler_word | T1 | T1 vs C | out_filler_word | full sample |  | ai_vs_no_ai |  | Figure 4 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Filler word frequency | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly” |
| est_applicant_questions | T1 | T1 vs C | out_applicant_questions | full sample |  | ai_vs_no_ai |  | Figure 4 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Number of questions by applicant | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly” |
| est_backchannel_cue | T1 | T1 vs C | out_backchannel_cue | full sample |  | ai_vs_no_ai |  | Figure 4 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Backchannel cue frequency | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly” |
| est_interview_score | T1 | T1 vs C | out_interview_score | full sample |  | ai_vs_no_ai |  | Figure A.8 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview score by recruiter | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference” |
| est_justification_sentiment | T1 | T1 vs C | out_justification_sentiment | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Positive sentiment in interview justification | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer” |
| est_weight_interview | T1 | T1 vs C | out_weight_interview | full sample |  | ai_vs_no_ai |  | Table 2, Table B.10 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of interview score on job offer | p. 31 ✓ “the interview score is significantly less predictive.” |
| est_weight_language | T1 | T1 vs C | out_weight_language | full sample |  | ai_vs_no_ai |  | Table 2, Table B.10 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of language test score on job offer | p. 31 ✓ “The language score is significantly more predictive of offers in AI Interviewer” |
| est_weight_analytical | T1 | T1 vs C | out_weight_analytical | full sample |  | ai_vs_no_ai |  | Table 2, Table B.10 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of analytical test score on job offer | p. 32 ✓ “Analytical test score (std.) × AI Interviewer” |
| est_weight_interview_le | T1 | T1 vs C | out_weight_interview | recruiters who consider interview <= test (survey) |  | ai_vs_no_ai |  | Table B.11 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of interview score on job offer, for recruiters who consider interview <= test (survey) | p. 62 ✓ “Interview score (std.) × AI Interviewer” |
| est_weight_language_le | T1 | T1 vs C | out_weight_language | recruiters who consider interview <= test (survey) |  | ai_vs_no_ai |  | Table B.11 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of language test score on job offer, for recruiters who consider interview <= test (survey) | p. 62 ✓ “Language test score (std.) × AI Interviewer” |
| est_weight_analytical_le | T1 | T1 vs C | out_weight_analytical | recruiters who consider interview <= test (survey) |  | ai_vs_no_ai |  | Table B.11 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of analytical test score on job offer, for recruiters who consider interview <= test (survey) | p. 62 ✓ “Analytical test score (std.) × AI Interviewer” |
| est_weight_interview_gt | T1 | T1 vs C | out_weight_interview | recruiters who consider interview > test (survey) |  | ai_vs_no_ai |  | Table B.11 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of interview score on job offer, for recruiters who consider interview > test (survey) | p. 62 ✓ “Interview score (std.) × AI Interviewer” |
| est_weight_language_gt | T1 | T1 vs C | out_weight_language | recruiters who consider interview > test (survey) |  | ai_vs_no_ai |  | Table B.11 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of language test score on job offer, for recruiters who consider interview > test (survey) | p. 62 ✓ “Language test score (std.) × AI Interviewer” |
| est_weight_analytical_gt | T1 | T1 vs C | out_weight_analytical | recruiters who consider interview > test (survey) |  | ai_vs_no_ai |  | Table B.11 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of analytical test score on job offer, for recruiters who consider interview > test (survey) | p. 62 ✓ “Analytical test score (std.) × AI Interviewer” |
| est_comprehensive | T1 | T1 vs C | out_comprehensive | full sample |  | ai_vs_no_ai |  | Figure A.7, Table B.17 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview is comprehensive | p. 83 ✓ “We find that the largest share of interviews is classified as comprehensive interviews” |
| est_acceptance | T1 | T1 vs C | out_acceptance | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Accepted job offer | p. 34 ✓ “we cannot reject the equality of acceptance rates between the two treatments at the 5% level” |
| est_acceptance_chosen_human | T1 | T2 vs C | out_acceptance | chosen human vs assigned human |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Accepted job offer, for chosen human vs assigned human | p. 34 ✓ “We find no significant differences in acceptance rates when comparing the Human Interviewer condition with applicants who selected the human interviewer” |
| est_acceptance_chosen_ai_assigned | T1 | T2 vs T1 | out_acceptance | chosen AI vs assigned AI |  | other |  |  | In Job interview and recruitment process, Choice of Interviewer versus AI Interviewer on Accepted job offer, for chosen AI vs assigned AI | p. 34 ✓ “or the AI Interviewer condition with those who selected the AI voice agent” |
| est_acceptance_chosen | T1 | T2 vs C | out_acceptance | chosen AI vs chosen human |  | association |  |  | In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Accepted job offer, for chosen AI vs chosen human | p. 34 ✓ “Similarly, we find no significant difference in acceptance rates between applicants who chose the human interviewer and those who chose the AI voice agent” |
| est_nps | T1 | T1 vs C | out_nps | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Net promoter score | p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” |
| est_knowledge_company | T1 | T1 vs C | out_knowledge_company | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Recruiter knowledgeable about company | p. 35 ✓ “how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm (p = 0.58, t-test)” |
| est_knowledge_role | T1 | T1 vs C | out_knowledge_role | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Recruiter knowledgeable about role | p. 35 ✓ “how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm (p = 0.58, t-test) or the role (p = 0.11, t-test)” |
| est_time_valued | T1 | T1 vs C | out_time_valued | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Time valued during recruitment process | p. 35 ✓ “the extent to which applicants felt their time was valued by the recruiter (p = 0.24, t-test).” |
| est_relevant_questions | T1 | T1 vs C | out_relevant_questions | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Questions relevant to job | p. 35 ✓ “with applicants rating the AI voice agent as asking slightly more relevant questions (p = 0.044, t-test).” |
| est_recruiter_quality_index | T1 | T1 vs C | out_recruiter_quality_index | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Perceived recruiter quality index | p. 35 ✓ “The index of perceived recruiter quality, which averages the individual items, also shows no difference between treatments (p = 0.92, t-test).” |
| est_stress | T1 | T1 vs C | out_stress | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview stressful | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful” |
| est_comfort | T1 | T1 vs C | out_comfort | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview comfortable | p. 35 ✓ “and more comfortable” |
| est_naturalness | T1 | T1 vs C | out_naturalness | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview natural | p. 35 ✓ “applicants rate the interview experience with the AI voice agent as significantly less natural ( p = 0.014, t-test).” |
| est_interview_quality_index | T1 | T1 vs C | out_interview_quality_index | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Perceived interview quality index | p. 35 ✓ “This results in a higher index of perceived interview quality for human-led interviews than for AI-led interviews ( p = 0.076, t-test).” |
| est_follow_up_survey | T1 | T1 vs C | out_follow_up_survey | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Follow-up flow and frequency of feedback | p. 35 ✓ “When asked about the follow-up flow and the frequency of feedback, the applicants in both treatments rate their experience similarly (follow-up flow: p = 0.78, frequency of feedback: p = 0.25, t-test).” |
| est_fairness | T1 | T1 vs C | out_fairness | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview fair | p. 35 ✓ “When asked to rate the fairness of their interview, applicants rate it similarly across both treatments (p = 0.68, t-test).” |
| est_open_feedback_sentiment | T1 | T1 vs C | out_open_feedback_sentiment | full sample |  | ai_vs_no_ai |  |  | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Positive sentiment in open-ended survey response | p. 35 ✗ “the likelihood that applicants express a positive sentiment is higher in the AI Interviewer condition (p = 0.005, two-sample test of proportion).” |
| est_language_score_chosen | T1 | T2 vs C | out_language_score | chosen AI vs chosen human |  | association |  | Table B.15, Figure A.11 | In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Language test score, for chosen AI vs chosen human | p. 65 ✓ “Has chosen AI” |
| est_analytical_score_chosen | T1 | T2 vs C | out_analytical_score | chosen AI vs chosen human |  | association |  | Table B.15, Figure A.11 | In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Analytical test score, for chosen AI vs chosen human | p. 65 ✓ “Has chosen AI” |
| est_language_score_chosen_ai | T1 | T2 vs T1 | out_language_score | chosen AI vs assigned AI |  | other |  | Table B.16 | In Job interview and recruitment process, Choice of Interviewer versus AI Interviewer on Language test score, for chosen AI vs assigned AI | p. 66 ✓ “Has chosen AI” |
| est_analytical_score_chosen_ai | T1 | T2 vs T1 | out_analytical_score | chosen AI vs assigned AI |  | other |  | Table B.16 | In Job interview and recruitment process, Choice of Interviewer versus AI Interviewer on Analytical test score, for chosen AI vs assigned AI | p. 66 ✓ “Has chosen AI” |
| est_language_score_chosen_human | T1 | T2 vs C | out_language_score | chosen human vs assigned human |  | ai_vs_no_ai |  | Table B.16 | In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Language test score, for chosen human vs assigned human | p. 66 ✓ “Has chosen human” |
| est_analytical_score_chosen_human | T1 | T2 vs C | out_analytical_score | chosen human vs assigned human |  | ai_vs_no_ai |  | Table B.16 | In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Analytical test score, for chosen human vs assigned human | p. 66 ✓ “Has chosen human” |
| est_recruiter_offer_rate | T1 | T1 vs C | out_recruiter_offer_rate | full sample |  | ai_vs_no_ai |  | Table E.1 | In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Average job offer rate (recruiter level) | p. 88 ✓ “Number of applications assigned to recruiter × AI Interviewer” |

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

- p. 5 ✓ “We conducted our natural field experiment in partnership with a recruitment firm involving 70,884 applications for entry-level customer service jobs.” — Total applications in the experiment
- p. 5 ✓ “We find that applicants in the Human Interviewer condition receive a job offer in 8.70% of cases, compared with 9.73% in the AI Interviewer condition – a 12% higher likelihood of receiving a job offer.” — Job offer rates across conditions
- p. 5 ✓ “Among all applicants randomized into either treatment, applicants in the AI Interviewer condition also have an 18% higher likelihood of starting their job (p < 0.001) and an 18% higher likelihood of having an employment spell lasting at least one month ( p < 0.001).” — Job start and retention rates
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

### est_job_offer — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Received job offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_job_offer_1 | main | Table B.5, panel Panel A, col Received job offer (1), row AI Interviewer | OLS without controls |  | 0.087 |  |  |  |  | 53660 | 0.0104*** | 0.0104 | regression_coefficient | proportion | 0.0028 |  |  |  |  | Applicant | p. 59 ✓ “0.0104***” | p. 18 ✓ “Thus, applicants interviewed by the AI voice agent have a 1.03 percentage point, or 12%, higher likelihood of receiving a job offer ( p < 0.001, two-sample proportion test).” |
| est_job_offer_2 | robustness | Table B.5, panel Panel A, col Received job offer (2), row AI Interviewer | OLS with controls and FE |  | 0.087 |  |  |  |  | 52367 | 0.0101*** | 0.0101 | regression_coefficient | proportion | 0.0026 |  |  |  |  | Applicant | p. 59 ✓ “0.0101***” |  |
| est_job_offer_3 | robustness | Table B.5, panel Panel A, col Received job offer (3), row AI Interviewer | OLS with controls and FE, clustered by recruiter |  | 0.087 |  |  |  |  | 52367 | 0.0101*** | 0.0101 | regression_coefficient | proportion | 0.0037 |  |  |  |  | Recruiter | p. 59 ✓ “0.0101***” |  |

*Why est_job_offer_1 is the main estimate:* Quoted in text as the main raw difference.

### est_started_job — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Started job

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_started_job_1 | main | Table B.5, panel Panel A, col Started job (4), row AI Interviewer | OLS without controls |  | 0.0565 |  |  |  |  | 53660 | 0.0106*** | 0.0106 | regression_coefficient | proportion | 0.0023 |  |  |  |  | Applicant | p. 59 ✓ “0.0106***” | p. 18 ✓ “5.65% of applicants in Human Interviewer (766) and 6.71% in AI Interviewer (2,691) start their job (p < 0.001, two-sample proportion test).” |
| est_started_job_2 | robustness | Table B.5, panel Panel A, col Started job (5), row AI Interviewer | OLS with controls and FE |  | 0.0571 |  |  |  |  | 52367 | 0.0102*** | 0.0102 | regression_coefficient | proportion | 0.0023 |  |  |  |  | Applicant | p. 59 ✓ “0.0102***” |  |
| est_started_job_3 | robustness | Table B.5, panel Panel A, col Started job (6), row AI Interviewer | OLS with controls and FE, clustered by recruiter |  | 0.0571 |  |  |  |  | 52367 | 0.0102*** | 0.0102 | regression_coefficient | proportion | 0.0032 |  |  |  |  | Recruiter | p. 59 ✓ “0.0102***” |  |

*Why est_started_job_1 is the main estimate:* Quoted in text as the main raw difference.

### est_retention_1m — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, at one month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_1m_1 | main | Table B.5, panel Panel A, col Employed after one month (7), row AI Interviewer | OLS without controls |  | 0.0498 |  |  |  |  | 53660 | 0.0091*** | 0.0091 | regression_coefficient | proportion | 0.0022 |  |  |  |  | Applicant | p. 59 ✓ “0.0091***” | p. 18 ✓ “One month after starting, 4.98% of applicants in Human Interviewer (675) and 5.89% in AI Interviewer (2,363) are still employed.” |
| est_retention_1m_2 | robustness | Table B.5, panel Panel A, col Employed after one month (8), row AI Interviewer | OLS with controls and FE |  | 0.0504 |  |  |  |  | 52367 | 0.0088*** | 0.0088 | regression_coefficient | proportion | 0.0021 |  |  |  |  | Applicant | p. 59 ✓ “0.0088***” |  |
| est_retention_1m_3 | robustness | Table B.5, panel Panel A, col Employed after one month (9), row AI Interviewer | OLS with controls and FE, clustered by recruiter |  | 0.0504 |  |  |  |  | 52367 | 0.0088*** | 0.0088 | regression_coefficient | proportion | 0.0031 |  |  |  |  | Recruiter | p. 59 ✓ “0.0088***” |  |

*Why est_retention_1m_1 is the main estimate:* Quoted in text as the main raw difference.

### est_retention_2m — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, at two months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_2m_1 | main | Table B.5, panel Panel B, col Employed after two months (1), row AI Interviewer | OLS without controls |  | 0.0463 |  |  |  |  | 53660 | 0.0087*** | 0.0087 | regression_coefficient | proportion | 0.0021 |  |  |  |  | Applicant | p. 59 ✓ “0.0087***” | p. 18 ✓ “These positive effects persist at longer horizons: applicants are 19% more likely to be employed after two months” |
| est_retention_2m_2 | robustness | Table B.5, panel Panel B, col Employed after two months (2), row AI Interviewer | OLS with controls and FE |  | 0.0469 |  |  |  |  | 52367 | 0.0081*** | 0.0081 | regression_coefficient | proportion | 0.0021 |  |  |  |  | Applicant | p. 59 ✓ “0.0081***” |  |
| est_retention_2m_3 | robustness | Table B.5, panel Panel B, col Employed after two months (3), row AI Interviewer | OLS with controls and FE, clustered by recruiter |  | 0.0469 |  |  |  |  | 52367 | 0.0081*** | 0.0081 | regression_coefficient | proportion | 0.003 |  |  |  |  | Recruiter | p. 59 ✓ “0.0081***” |  |

*Why est_retention_2m_1 is the main estimate:* Quoted in text as the main raw difference.

### est_retention_3m — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, at three months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_3m_1 | main | Table B.5, panel Panel B, col Employed after three months (4), row AI Interviewer | OLS without controls |  | 0.0442 |  |  |  |  | 53660 | 0.0081*** | 0.0081 | regression_coefficient | proportion | 0.0021 |  |  |  |  | Applicant | p. 59 ✓ “0.0081***” | p. 18 ✓ “18% after three months” |
| est_retention_3m_2 | robustness | Table B.5, panel Panel B, col Employed after three months (5), row AI Interviewer | OLS with controls and FE |  | 0.0448 |  |  |  |  | 52367 | 0.0076*** | 0.0076 | regression_coefficient | proportion | 0.002 |  |  |  |  | Applicant | p. 59 ✓ “0.0076***” |  |
| est_retention_3m_3 | robustness | Table B.5, panel Panel B, col Employed after three months (6), row AI Interviewer | OLS with controls and FE, clustered by recruiter |  | 0.0448 |  |  |  |  | 52367 | 0.0076*** | 0.0076 | regression_coefficient | proportion | 0.0028 |  |  |  |  | Recruiter | p. 59 ✓ “0.0076***” |  |

*Why est_retention_3m_1 is the main estimate:* Quoted in text as the main raw difference.

### est_retention_4m — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, at four months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_4m_1 | main | Table B.5, panel Panel B, col Employed after four months (7), row AI Interviewer | OLS without controls |  | 0.0438 |  |  |  |  | 53660 | 0.0082*** | 0.0082 | regression_coefficient | proportion | 0.0021 |  |  |  |  | Applicant | p. 59 ✓ “0.0082***” | p. 18 ✓ “and 19% after four months.” |
| est_retention_4m_2 | robustness | Table B.5, panel Panel B, col Employed after four months (8), row AI Interviewer | OLS with controls and FE |  | 0.0444 |  |  |  |  | 52367 | 0.0077*** | 0.0077 | regression_coefficient | proportion | 0.002 |  |  |  |  | Applicant | p. 59 ✓ “0.0077***” |  |
| est_retention_4m_3 | robustness | Table B.5, panel Panel B, col Employed after four months (9), row AI Interviewer | OLS with controls and FE, clustered by recruiter |  | 0.0444 |  |  |  |  | 52367 | 0.0077*** | 0.0077 | regression_coefficient | proportion | 0.0026 |  |  |  |  | Recruiter | p. 59 ✓ “0.0077***” |  |

*Why est_retention_4m_1 is the main estimate:* Quoted in text as the main raw difference.

### est_started_job_acc — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Started job, for applicants who accepted an offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_started_job_acc_1 | main | Table B.6, panel Panel A, col Started job (4), row AI Interviewer | OLS without controls |  | 0.6884 |  |  |  |  | 4708 | 0.0452*** | 0.0452 | regression_coefficient | proportion | 0.0158 |  |  |  |  | Applicant | p. 60 ✓ “0.0452***” | p. 19 ✓ “Among applicants who accepted an offer, 68.84% in Human Interviewer and 73.36% in AI Interviewer successfully start their job.” |
| est_started_job_acc_2 | robustness | Table B.6, panel Panel A, col Started job (5), row AI Interviewer | OLS with controls and FE |  | 0.6962 |  |  |  |  | 4575 | 0.0364** | 0.0364 | regression_coefficient | proportion | 0.0156 |  |  |  |  | Applicant | p. 60 ✓ “0.0364**” |  |
| est_started_job_acc_3 | robustness | Table B.6, panel Panel A, col Started job (6), row AI Interviewer | OLS with controls and FE, clustered by recruiter |  | 0.6962 |  |  |  |  | 4575 | 0.0364* | 0.0364 | regression_coefficient | proportion | 0.0219 |  |  |  |  | Recruiter | p. 60 ✓ “0.0364*” |  |

*Why est_started_job_acc_1 is the main estimate:* Quoted in text as the main raw difference.

### est_retention_1m_acc — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, for applicants who accepted an offer, at one month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_1m_acc_1 | main | Table B.6, panel Panel A, col Employed after one month (7), row AI Interviewer | OLS without controls |  | 0.606 |  |  |  |  | 4708 | 0.0372** | 0.0372 | regression_coefficient | proportion | 0.0167 |  |  |  |  | Applicant | p. 60 ✓ “0.0372**” | p. 19 ✓ “After one month, 60.60% and 64.32%, respectively, are still employed.” |
| est_retention_1m_acc_2 | robustness | Table B.6, panel Panel A, col Employed after one month (8), row AI Interviewer | OLS with controls and FE |  | 0.6132 |  |  |  |  | 4575 | 0.0351** | 0.0351 | regression_coefficient | proportion | 0.0166 |  |  |  |  | Applicant | p. 60 ✓ “0.0351**” |  |
| est_retention_1m_acc_3 | robustness | Table B.6, panel Panel A, col Employed after one month (9), row AI Interviewer | OLS with controls and FE, clustered by recruiter |  | 0.6132 |  |  |  |  | 4575 | 0.0351* | 0.0351 | regression_coefficient | proportion | 0.0194 |  |  |  |  | Recruiter | p. 60 ✓ “0.0351*” |  |

*Why est_retention_1m_acc_1 is the main estimate:* Quoted in text as the main raw difference.

### est_retention_2m_acc — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, for applicants who accepted an offer, at two months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_2m_acc_1 | main | Table B.6, panel Panel B, col Employed after two months (1), row AI Interviewer | OLS without controls |  | 0.5634 |  |  |  |  | 4708 | 0.0359** | 0.0359 | regression_coefficient | proportion | 0.017 |  |  |  |  | Applicant | p. 60 ✓ “0.0359**” | p. 20 ✓ “after two months, 56.34% in Human Interviewer and 59.93% in AI Interviewer are still employed (p = 0.034);” |
| est_retention_2m_acc_2 | robustness | Table B.6, panel Panel B, col Employed after two months (2), row AI Interviewer | OLS with controls and FE |  | 0.5708 |  |  |  |  | 4575 | 0.0326* | 0.0326 | regression_coefficient | proportion | 0.017 |  |  |  |  | Applicant | p. 60 ✓ “0.0326*” |  |
| est_retention_2m_acc_3 | robustness | Table B.6, panel Panel B, col Employed after two months (3), row AI Interviewer | OLS with controls and FE, clustered by recruiter |  | 0.5708 |  |  |  |  | 4575 | 0.0326 | 0.0326 | regression_coefficient | proportion | 0.0201 |  |  |  |  | Recruiter | p. 60 ✓ “0.0326” |  |

*Why est_retention_2m_acc_1 is the main estimate:* Quoted in text as the main raw difference.

### est_retention_3m_acc — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, for applicants who accepted an offer, at three months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_3m_acc_1 | main | Table B.6, panel Panel B, col Employed after three months (4), row AI Interviewer | OLS without controls |  | 0.5371 |  |  |  |  | 4708 | 0.0325* | 0.0325 | regression_coefficient | proportion | 0.0171 |  |  |  |  | Applicant | p. 60 ✓ “0.0325*” | p. 20 ✓ “after three months, these numbers are 53.71% and 56.96% ( p = 0.057);” |
| est_retention_3m_acc_2 | robustness | Table B.6, panel Panel B, col Employed after three months (5), row AI Interviewer | OLS with controls and FE |  | 0.5443 |  |  |  |  | 4575 | 0.0287* | 0.0287 | regression_coefficient | proportion | 0.0171 |  |  |  |  | Applicant | p. 60 ✓ “0.0287*” |  |
| est_retention_3m_acc_3 | robustness | Table B.6, panel Panel B, col Employed after three months (6), row AI Interviewer | OLS with controls and FE, clustered by recruiter |  | 0.5443 |  |  |  |  | 4575 | 0.0287 | 0.0287 | regression_coefficient | proportion | 0.0183 |  |  |  |  | Recruiter | p. 60 ✓ “0.0287” |  |

*Why est_retention_3m_acc_1 is the main estimate:* Quoted in text as the main raw difference.

### est_retention_4m_acc — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Employed after, for applicants who accepted an offer, at four months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_retention_4m_acc_1 | main | Table B.6, panel Panel B, col Employed after four months (7), row AI Interviewer | OLS without controls |  | 0.5326 |  |  |  |  | 4708 | 0.0334* | 0.0334 | regression_coefficient | proportion | 0.0171 |  |  |  |  | Applicant | p. 60 ✓ “0.0334*” | p. 20 ✓ “and after four months, they are 53.26% and 56.60% ( p = 0.050).” |
| est_retention_4m_acc_2 | robustness | Table B.6, panel Panel B, col Employed after four months (8), row AI Interviewer | OLS with controls and FE |  | 0.5396 |  |  |  |  | 4575 | 0.0297* | 0.0297 | regression_coefficient | proportion | 0.0172 |  |  |  |  | Applicant | p. 60 ✓ “0.0297*” |  |
| est_retention_4m_acc_3 | robustness | Table B.6, panel Panel B, col Employed after four months (9), row AI Interviewer | OLS with controls and FE, clustered by recruiter |  | 0.5396 |  |  |  |  | 4575 | 0.0297* | 0.0297 | regression_coefficient | proportion | 0.0172 |  |  |  |  | Recruiter | p. 60 ✓ “0.0297*” |  |

*Why est_retention_4m_acc_1 is the main estimate:* Quoted in text as the main raw difference.

### est_voluntary_separation — In Customer service work, Hired from AI Interviewer versus Hired from Human Interviewer on Separation was voluntary

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_voluntary_separation_1 | main | text | Difference of means |  | 0.5825 |  |  | 0.5881 |  |  |  |  |  |  |  |  |  | p = 0.95 |  |  | p. 20 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition. ... Hence, there is no difference in separation reasons between conditions (p = 0.95, two-sample proportion test).” |  |

*Why est_voluntary_separation_1 is the main estimate:* Main estimate in text

### est_handle_time — In Customer service work, Hired from AI Interviewer versus Hired from Human Interviewer on Average handle time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_handle_time_1 | main | Table 1, col Average handle time (minutes) (1), row AI Interviewer | OLS with client FE |  | 23.992 |  |  |  |  | 7560 | 1.519 | 1.519 | regression_coefficient | minutes | 1.027 |  |  |  |  | Worker | p. 22 ✓ “1.519” |  |
| est_handle_time_2 | supporting | Table 1, col Average handle time (minutes) (2), row AI Interviewer | OLS with client, month and tenure FE |  | 23.992 |  |  |  |  | 7560 | 1.332 | 1.332 | regression_coefficient | minutes | 1.005 |  |  |  |  | Worker | p. 22 ✓ “1.332” |  |

*Why est_handle_time_1 is the main estimate:* First column in the main table.

### est_qa_score — In Customer service work, Hired from AI Interviewer versus Hired from Human Interviewer on Quality assurance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qa_score_1 | main | Table 1, col Quality assurance (0-100) (3), row AI Interviewer | OLS with client FE |  | 86.265 |  |  |  |  | 4512 | -0.293 | -0.293 | regression_coefficient | score | 0.535 |  |  |  |  | Worker | p. 22 ✓ “-0.293” |  |
| est_qa_score_2 | supporting | Table 1, col Quality assurance (0-100) (4), row AI Interviewer | OLS with client, month and tenure FE |  | 86.265 |  |  |  |  | 4512 | -0.318 | -0.318 | regression_coefficient | score | 0.516 |  |  |  |  | Worker | p. 22 ✓ “-0.318” |  |

*Why est_qa_score_1 is the main estimate:* First column in the main table.

### est_csat — In Customer service work, Hired from AI Interviewer versus Hired from Human Interviewer on Customer satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_csat_1 | main | Table 1, col Customer satisfaction (0-100) (5), row AI Interviewer | OLS with client FE |  | 66.946 |  |  |  |  | 3877 | 1.618 | 1.618 | regression_coefficient | score | 0.99 |  |  |  |  | Worker | p. 22 ✓ “1.618” |  |
| est_csat_2 | supporting | Table 1, col Customer satisfaction (0-100) (6), row AI Interviewer | OLS with client, month and tenure FE |  | 66.946 |  |  |  |  | 3877 | 1.444 | 1.444 | regression_coefficient | score | 0.971 |  |  |  |  | Worker | p. 22 ✓ “1.444” |  |

*Why est_csat_1 is the main estimate:* First column in the main table.

### est_topic_coverage — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Percentage of topics covered

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_topic_coverage_1 | main | text | Difference of means |  | 0.38 |  |  | 0.45 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 25 ✓ “an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference ( p < 0.001, two-sample t-test).” |  |

*Why est_topic_coverage_1 is the main estimate:* Main estimate in text

### est_topic_order — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Correlation of actual with guideline topic order

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_topic_order_1 | main | text | Difference of means |  | 0.33 |  |  | 0.53 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 25 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer (p < 0.001, two-sample t-test).” |  |

*Why est_topic_order_1 is the main estimate:* Main estimate in text

### est_guideline_similarity — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Similarity of actual with guideline questions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_guideline_similarity_1 | main | text | Difference of means |  | 0.43 |  |  | 0.59 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 25 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer, again a significant difference (p < 0.001, two-sample t-test).” |  |

*Why est_guideline_similarity_1 is the main estimate:* Main estimate in text

### est_distance_intro — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_intro_1 | main | Table B.8, col AI Interviewer distance score (2), row Introduction | Difference of means |  | 0.217 |  |  | 0.103 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.103” |  |

*Why est_distance_intro_1 is the main estimate:* Main table for distance outcomes

### est_distance_source — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Source verification

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_source_1 | main | Table B.8, col AI Interviewer distance score (2), row Source verification | Difference of means |  | 0.364 |  |  | 0.486 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.486” |  |

*Why est_distance_source_1 is the main estimate:* Main table for distance outcomes

### est_distance_location — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Location and commute

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_location_1 | main | Table B.8, col AI Interviewer distance score (2), row Location and commute | Difference of means |  | 0.288 |  |  | 0.166 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.166” |  |

*Why est_distance_location_1 is the main estimate:* Main table for distance outcomes

### est_distance_mot_goals — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Motivation and goals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_mot_goals_1 | main | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Motivation and goals | Difference of means |  | 0.332 |  |  | 0.091 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.091” |  |

*Why est_distance_mot_goals_1 is the main estimate:* Main table for distance outcomes

### est_distance_mot_shifting — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Shifting schedule

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_mot_shifting_1 | main | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Shifting schedule | Difference of means |  | 0.189 |  |  | 0.046 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.046” |  |

*Why est_distance_mot_shifting_1 is the main estimate:* Main table for distance outcomes

### est_distance_mot_age — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Age verification

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_mot_age_1 | main | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Age verification | Difference of means |  | 0.33 |  |  | 0.041 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.041” |  |

*Why est_distance_mot_age_1 is the main estimate:* Main table for distance outcomes

### est_distance_mot_training — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Training

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_mot_training_1 | main | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Training | Difference of means |  | 0.248 |  |  | 0.027 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.027” |  |

*Why est_distance_mot_training_1 is the main estimate:* Main table for distance outcomes

### est_distance_mot_vacation — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Planned vacation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_mot_vacation_1 | main | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Planned vacation | Difference of means |  | 0.101 |  |  | 0.031 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.031” |  |

*Why est_distance_mot_vacation_1 is the main estimate:* Main table for distance outcomes

### est_distance_mot_other — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Motivation & attrition risks – Other

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_mot_other_1 | main | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Other | Difference of means |  | 0.341 |  |  | 0.118 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.118” |  |

*Why est_distance_mot_other_1 is the main estimate:* Main table for distance outcomes

### est_distance_education — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Education verification

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_education_1 | main | Table B.8, col AI Interviewer distance score (2), row Education verification | Difference of means |  | 0.187 |  |  | 0.089 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.089” |  |

*Why est_distance_education_1 is the main estimate:* Main table for distance outcomes

### est_distance_compensation — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Compensation expectations

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_compensation_1 | main | Table B.8, col AI Interviewer distance score (2), row Compensation expectations | Difference of means |  | 0.208 |  |  | 0.035 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.035” |  |

*Why est_distance_compensation_1 is the main estimate:* Main table for distance outcomes

### est_distance_employment — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Employment history

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_employment_1 | main | Table B.8, col AI Interviewer distance score (2), row Employment history | Difference of means |  | 0.272 |  |  | 0.141 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.141” |  |

*Why est_distance_employment_1 is the main estimate:* Main table for distance outcomes

### est_distance_rehire — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Re-hire eligibility check

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_rehire_1 | main | Table B.8, col AI Interviewer distance score (2), row Re-hire eligibility check | Difference of means |  | 0.27 |  |  | 0.041 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.041” |  |

*Why est_distance_rehire_1 is the main estimate:* Main table for distance outcomes

### est_distance_availability — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Availability

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_availability_1 | main | Table B.8, col AI Interviewer distance score (2), row Availability | Difference of means |  | 0.276 |  |  | 0.099 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.099” |  |

*Why est_distance_availability_1 is the main estimate:* Main table for distance outcomes

### est_distance_data_verif — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Data verification

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_data_verif_1 | main | Table B.8, col AI Interviewer distance score (2), row Data verification | Difference of means |  | 0.254 |  |  | 0.095 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.095” |  |

*Why est_distance_data_verif_1 is the main estimate:* Main table for distance outcomes

### est_distance_needs — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Needs assessment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_needs_1 | main | Table B.8, col AI Interviewer distance score (2), row Needs assessment | Difference of means |  | 0.36 |  |  | 0.462 |  |  |  |  |  |  |  |  |  | p < 0.05 |  |  | p. 61 ✓ “0.462” |  |

*Why est_distance_needs_1 is the main estimate:* Main table for distance outcomes

### est_distance_profiling — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Profiling

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_profiling_1 | main | Table B.8, col AI Interviewer distance score (2), row Profiling | Difference of means |  | 0.445 |  |  | 0.283 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.283” |  |

*Why est_distance_profiling_1 is the main estimate:* Main table for distance outcomes

### est_distance_further — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Further procedure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_further_1 | main | Table B.8, col AI Interviewer distance score (2), row Further procedure | Difference of means |  | 0.326 |  |  | 0.064 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.064” |  |

*Why est_distance_further_1 is the main estimate:* Main table for distance outcomes

### est_distance_referral — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Wrap-up & referrals – Referral

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_referral_1 | main | Table B.8, col AI Interviewer distance score (2), row Wrap-up & referrals – Referral | Difference of means |  | 0.341 |  |  | 0.412 |  |  |  |  |  |  |  |  |  | p > 0.10 |  |  | p. 61 ✓ “0.412” |  |

*Why est_distance_referral_1 is the main estimate:* Main table for distance outcomes

### est_distance_closing — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for Wrap-up & referrals – Closing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_distance_closing_1 | main | Table B.8, col AI Interviewer distance score (2), row Wrap-up & referrals – Closing | Difference of means |  | 0.301 |  |  | 0.191 |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 61 ✓ “0.191” |  |

*Why est_distance_closing_1 is the main estimate:* Main table for distance outcomes

### est_follow_up_no_spec — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for responses with no specificity deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_follow_up_no_spec_1 | main | text | Difference of means |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p < 0.001 |  |  | p. 27 ✓ “human interviewers have a significantly higher Adaptive follow-up rate for answers classified as sufficient, i.e., without either a specificity deficit or a substantive deficit (p < 0.001).” |  |

*Why est_follow_up_no_spec_1 is the main estimate:* Main estimate in text

### est_follow_up_spec — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for responses with specificity deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_follow_up_spec_fig3 | main | text | Difference in follow-up rate after responses with specificity deficit |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 27 ✓ “For insufficient answers, we find no difference between AI and human interviewers for substantive deficit (p = 0.69), and only a small, albeit statistically significant, difference for specificity deficit (p < 0.001).” |  |

*Why est_follow_up_spec_fig3 is the main estimate:* Main text report of this test

### est_follow_up_no_subs — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for responses with no substantive deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_follow_up_no_subs_fig3 | main | text | Difference in follow-up rate after responses with no substantive deficit |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 27 ✓ “human interviewers have a significantly higher Adaptive follow-up rate for answers classified as sufficient, i.e., without either a specificity deficit or a substantive deficit (p < 0.001).” |  |

*Why est_follow_up_no_subs_fig3 is the main estimate:* Main text report of this test

### est_follow_up_subs — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for responses with substantive deficit

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_follow_up_subs_fig3 | main | text | Difference in follow-up rate after responses with substantive deficit |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.69 |  |  |  | p. 27 ✓ “For insufficient answers, we find no difference between AI and human interviewers for substantive deficit (p = 0.69)” |  |

*Why est_follow_up_subs_fig3 is the main estimate:* Main text report of this test

### est_unique_info_topic — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Number of unique information elements elicited, for topic-opening questions only

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_unique_info_topic_text | main | text | Means comparison for topic-opening questions |  | 8.26 |  |  | 13.02 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview... In AI Interviewer, the corresponding numbers are 13.02...” | p. 27 ✓ “The AI voice agent elicits significantly more unique information elements, both at the initial stage and when including the adaptive stage (p < 0.001).” |

*Why est_unique_info_topic_text is the main estimate:* Main text report of means

### est_unique_info_follow — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Number of unique information elements elicited, for topic-opening and follow-up questions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_unique_info_follow_text | main | text | Means comparison for topic-opening and follow-up questions |  | 10.06 |  |  | 14.67 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 27 ✓ “including Adaptive follow-up questions increases this number to 10.06. In AI Interviewer, the corresponding numbers are 13.02 and 14.67.” | p. 27 ✓ “The AI voice agent elicits significantly more unique information elements, both at the initial stage and when including the adaptive stage (p < 0.001).” |

*Why est_unique_info_follow_text is the main estimate:* Main text report of means

### est_exchanges — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Number of exchanges interviewer-applicant

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_exchanges_fig4 | main | Figure 4, panel Panel B, row Number of exchanges interviewer-applicant | Test of differences in distributions |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 32 ✗ “***” | p. 28 ✓ “The average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance ( p < 0.01, Kolmogorov–Smirnov test, Bonferroni corrected).” |

*Why est_exchanges_fig4 is the main estimate:* Report of significance in figure

### est_vocab_richness — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Vocabulary richness score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_vocab_richness_fig4 | main | Figure 4, panel Panel B, row Vocabulary richness score | Test of differences in distributions |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ns. |  |  | p. 32 ✗ “ns.” | p. 28 ✓ “The average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance ( p < 0.01, Kolmogorov–Smirnov test, Bonferroni corrected).” |

*Why est_vocab_richness_fig4 is the main estimate:* Report of significance in figure

### est_syntactic_complexity — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Syntactic complexity score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_syntactic_complexity_fig4 | main | Figure 4, panel Panel B, row Syntactic complexity score | Test of differences in distributions |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 32 ✗ “***” | p. 28 ✓ “The average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance ( p < 0.01, Kolmogorov–Smirnov test, Bonferroni corrected).” |

*Why est_syntactic_complexity_fig4 is the main estimate:* Report of significance in figure

### est_discourse_marker — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Discourse marker frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_discourse_marker_fig4 | main | Figure 4, panel Panel B, row Discourse marker frequency | Test of differences in distributions |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 32 ✗ “***” | p. 28 ✓ “The average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance ( p < 0.01, Kolmogorov–Smirnov test, Bonferroni corrected).” |

*Why est_discourse_marker_fig4 is the main estimate:* Report of significance in figure

### est_style_match — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Linguistic style match index

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_style_match_fig4 | main | Figure 4, panel Panel B, row Linguistic style match Index | Test of differences in distributions |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 32 ✗ “***” | p. 28 ✓ “The average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance ( p < 0.01, Kolmogorov–Smirnov test, Bonferroni corrected).” |

*Why est_style_match_fig4 is the main estimate:* Report of significance in figure

### est_filler_word — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Filler word frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_filler_word_fig4 | main | Figure 4, panel Panel B, row Filler word frequency | Test of differences in distributions |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 32 ✗ “***” | p. 28 ✓ “The average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance ( p < 0.01, Kolmogorov–Smirnov test, Bonferroni corrected).” |

*Why est_filler_word_fig4 is the main estimate:* Report of significance in figure

### est_applicant_questions — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Number of questions by applicant

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_applicant_questions_fig4 | main | Figure 4, panel Panel B, row Number of questions by applicant | Test of differences in distributions |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ns. |  |  | p. 32 ✗ “ns.” | p. 28 ✓ “The average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance ( p < 0.01, Kolmogorov–Smirnov test, Bonferroni corrected).” |

*Why est_applicant_questions_fig4 is the main estimate:* Report of significance in figure

### est_backchannel_cue — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Backchannel cue frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_backchannel_cue_fig4 | main | Figure 4, panel Panel B, row Backchannel cue frequency | Test of differences in distributions |  |  |  |  |  |  |  |  |  |  |  |  |  |  | *** |  |  | p. 32 ✗ “***” | p. 28 ✓ “The average scores differ significantly for six of the eight features, and we reject the equality of distributions in every instance ( p < 0.01, Kolmogorov–Smirnov test, Bonferroni corrected).” |

*Why est_backchannel_cue_fig4 is the main estimate:* Report of significance in figure

### est_interview_score — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview score by recruiter

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interview_score_text | main | text | Means comparison of interview scores |  | 1.9 |  |  | 2.01 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 31 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference ( p < 0.001, two-sample t-test).” |  |

*Why est_interview_score_text is the main estimate:* Main text report of means

### est_justification_sentiment — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Positive sentiment in interview justification

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_justification_sentiment_text | main | text | Difference in percentage of positive sentiment |  | 24.0 |  |  | 31.0 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” | p. 31 ✓ “This difference is statistically significant ( p < 0.001, two-sample test of proportions).” |

*Why est_justification_sentiment_text is the main estimate:* Main text report of difference

### est_weight_interview — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of interview score on job offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_weight_interview_tab2_1 | main | Table 2, col Job Offer Made (1), row Interview score (std.) × AI Interviewer | OLS without controls |  | 0.38 |  |  |  |  | 9965 | -0.047*** | -0.047 | interaction | outcome_units | 0.012 |  |  | *** |  | applicant level | p. 34 ✓ “-0.047***” |  |
| est_weight_interview_tab2_2 | supporting | Table 2, col Job Offer Made (2), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects |  | 0.38 |  |  |  |  | 9864 | -0.029** | -0.029 | interaction | outcome_units | 0.012 |  |  | ** |  | applicant level | p. 34 ✓ “-0.029**” |  |
| est_weight_interview_tabB10_1 | robustness | Table B.10, col Job Offer Made (1), row Interview score (std.) × AI Interviewer | OLS without controls on full sample |  | 0.38 |  |  |  |  | 12934 | -0.038*** | -0.038 | interaction | outcome_units | 0.011 |  |  | *** |  | applicant level | p. 63 ✓ “-0.038***” |  |
| est_weight_interview_tabB10_2 | robustness | Table B.10, col Job Offer Made (2), row Interview score (std.) × AI Interviewer | OLS with controls on full sample |  | 0.37 |  |  |  |  | 12732 | -0.026** | -0.026 | interaction | outcome_units | 0.011 |  |  | ** |  | applicant level | p. 63 ✓ “-0.026**” |  |

*Why est_weight_interview_tab2_1 is the main estimate:* First column without controls

### est_weight_language — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of language test score on job offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_weight_language_tab2_1 | main | Table 2, col Job Offer Made (1), row Language test score (std.) × AI Interviewer | OLS without controls |  | 0.38 |  |  |  |  | 9965 | 0.028** | 0.028 | interaction | outcome_units | 0.012 |  |  | ** |  | applicant level | p. 34 ✓ “0.028**” |  |
| est_weight_language_tab2_2 | supporting | Table 2, col Job Offer Made (2), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects |  | 0.38 |  |  |  |  | 9864 | 0.022* | 0.022 | interaction | outcome_units | 0.011 |  |  | * |  | applicant level | p. 34 ✓ “0.022*” |  |
| est_weight_language_tabB10_1 | robustness | Table B.10, col Job Offer Made (1), row Language test score (std.) × AI Interviewer | OLS without controls on full sample |  | 0.38 |  |  |  |  | 12934 | 0.015 | 0.015 | interaction | outcome_units | 0.011 |  |  |  |  | applicant level | p. 63 ✓ “0.015” |  |
| est_weight_language_tabB10_2 | robustness | Table B.10, col Job Offer Made (2), row Language test score (std.) × AI Interviewer | OLS with controls on full sample |  | 0.37 |  |  |  |  | 12732 | 0.015 | 0.015 | interaction | outcome_units | 0.01 |  |  |  |  | applicant level | p. 63 ✓ “0.015” |  |

*Why est_weight_language_tab2_1 is the main estimate:* First column without controls

### est_weight_analytical — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of analytical test score on job offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_weight_analytical_tab2_1 | main | Table 2, col Job Offer Made (1), row Analytical test score (std.) × AI Interviewer | OLS without controls |  | 0.38 |  |  |  |  | 9965 | -0.003 | -0.003 | interaction | outcome_units | 0.012 |  |  |  |  | applicant level | p. 34 ✓ “-0.003” |  |
| est_weight_analytical_tab2_2 | supporting | Table 2, col Job Offer Made (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects |  | 0.38 |  |  |  |  | 9864 | 0.001 | 0.001 | interaction | outcome_units | 0.012 |  |  |  |  | applicant level | p. 34 ✓ “0.001” |  |
| est_weight_analytical_tabB10_1 | robustness | Table B.10, col Job Offer Made (1), row Analytical test score (std.) × AI Interviewer | OLS without controls on full sample |  | 0.38 |  |  |  |  | 12934 | -0.003 | -0.003 | interaction | outcome_units | 0.011 |  |  |  |  | applicant level | p. 63 ✓ “-0.003” |  |
| est_weight_analytical_tabB10_2 | robustness | Table B.10, col Job Offer Made (2), row Analytical test score (std.) × AI Interviewer | OLS with controls on full sample |  | 0.37 |  |  |  |  | 12732 | 0.001 | 0.001 | interaction | outcome_units | 0.011 |  |  |  |  | applicant level | p. 63 ✓ “0.001” |  |

*Why est_weight_analytical_tab2_1 is the main estimate:* First column without controls

### est_weight_interview_le — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of interview score on job offer, for recruiters who consider interview <= test (survey)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_weight_interview_le_1 | main | Table B.11, col Recruiters who consider interview ≤ test (survey) (1), row Interview score (std.) × AI Interviewer | OLS without controls |  | 0.32 |  |  |  |  | 4574 | -0.021 | -0.021 | interaction | outcome_units | 0.018 |  |  |  |  | applicant level | p. 64 ✓ “-0.021” |  |
| est_weight_interview_le_2 | supporting | Table B.11, col Recruiters who consider interview ≤ test (survey) (2), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects |  | 0.32 |  |  |  |  | 4538 | -0.024 | -0.024 | interaction | outcome_units | 0.017 |  |  |  |  | applicant level | p. 64 ✓ “-0.024” |  |

*Why est_weight_interview_le_1 is the main estimate:* First column without controls

### est_weight_language_le — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of language test score on job offer, for recruiters who consider interview <= test (survey)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_weight_language_le_1 | main | Table B.11, col Recruiters who consider interview ≤ test (survey) (1), row Language test score (std.) × AI Interviewer | OLS without controls |  | 0.32 |  |  |  |  | 4574 | 0.042** | 0.042 | interaction | outcome_units | 0.017 |  |  | ** |  | applicant level | p. 64 ✓ “0.042**” |  |
| est_weight_language_le_2 | supporting | Table B.11, col Recruiters who consider interview ≤ test (survey) (2), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects |  | 0.32 |  |  |  |  | 4538 | 0.036** | 0.036 | interaction | outcome_units | 0.016 |  |  | ** |  | applicant level | p. 64 ✓ “0.036**” |  |

*Why est_weight_language_le_1 is the main estimate:* First column without controls

### est_weight_analytical_le — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of analytical test score on job offer, for recruiters who consider interview <= test (survey)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_weight_analytical_le_1 | main | Table B.11, col Recruiters who consider interview ≤ test (survey) (1), row Analytical test score (std.) × AI Interviewer | OLS without controls |  | 0.32 |  |  |  |  | 4574 | -0.001 | -0.001 | interaction | outcome_units | 0.018 |  |  |  |  | applicant level | p. 64 ✓ “-0.001” |  |
| est_weight_analytical_le_2 | supporting | Table B.11, col Recruiters who consider interview ≤ test (survey) (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects |  | 0.32 |  |  |  |  | 4538 | 0.006 | 0.006 | interaction | outcome_units | 0.017 |  |  |  |  | applicant level | p. 64 ✓ “0.006” |  |

*Why est_weight_analytical_le_1 is the main estimate:* First column without controls

### est_weight_interview_gt — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of interview score on job offer, for recruiters who consider interview > test (survey)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_weight_interview_gt_1 | main | Table B.11, col Recruiters who consider interview > test (survey) (3), row Interview score (std.) × AI Interviewer | OLS without controls |  | 0.42 |  |  |  |  | 2147 | -0.086*** | -0.086 | interaction | outcome_units | 0.029 |  |  | *** |  | applicant level | p. 64 ✓ “-0.086***” |  |
| est_weight_interview_gt_2 | supporting | Table B.11, col Recruiters who consider interview > test (survey) (4), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects |  | 0.41 |  |  |  |  | 2091 | -0.059* | -0.059 | interaction | outcome_units | 0.031 |  |  | * |  | applicant level | p. 64 ✓ “-0.059*” |  |

*Why est_weight_interview_gt_1 is the main estimate:* First column without controls

### est_weight_language_gt — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of language test score on job offer, for recruiters who consider interview > test (survey)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_weight_language_gt_1 | main | Table B.11, col Recruiters who consider interview > test (survey) (3), row Language test score (std.) × AI Interviewer | OLS without controls |  | 0.42 |  |  |  |  | 2147 | 0.045 | 0.045 | interaction | outcome_units | 0.031 |  |  |  |  | applicant level | p. 64 ✓ “0.045” |  |
| est_weight_language_gt_2 | supporting | Table B.11, col Recruiters who consider interview > test (survey) (4), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects |  | 0.41 |  |  |  |  | 2091 | 0.038 | 0.038 | interaction | outcome_units | 0.032 |  |  |  |  | applicant level | p. 64 ✓ “0.038” |  |

*Why est_weight_language_gt_1 is the main estimate:* First column without controls

### est_weight_analytical_gt — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Predictive weight of analytical test score on job offer, for recruiters who consider interview > test (survey)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_weight_analytical_gt_1 | main | Table B.11, col Recruiters who consider interview > test (survey) (3), row Analytical test score (std.) × AI Interviewer | OLS without controls |  | 0.42 |  |  |  |  | 2147 | 0.026 | 0.026 | interaction | outcome_units | 0.032 |  |  |  |  | applicant level | p. 64 ✓ “0.026” |  |
| est_weight_analytical_gt_2 | supporting | Table B.11, col Recruiters who consider interview > test (survey) (4), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects |  | 0.41 |  |  |  |  | 2091 | 0.031 | 0.031 | interaction | outcome_units | 0.031 |  |  |  |  | applicant level | p. 64 ✓ “0.031” |  |

*Why est_weight_analytical_gt_1 is the main estimate:* First column without controls

### est_comprehensive — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview is comprehensive

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_comprehensive_1 | main | Table B.17, col Interview is comprehensive (1), row Direct AI Interview | OLS without controls |  | 0.3879 |  |  |  |  | 29221 | 0.0299*** | 0.0299 | mean_difference | outcome_units | 0.0116 |  |  | *** |  | applicant level | p. 69 ✓ “0.0299***” |  |
| est_comprehensive_2 | supporting | Table B.17, col Interview is comprehensive (2), row Direct AI Interview | OLS with controls and fixed effects |  | 0.388 |  |  |  |  | 28785 | 0.0482*** | 0.0482 | mean_difference | outcome_units | 0.0099 |  |  | *** |  | applicant level | p. 69 ✓ “0.0482***” |  |

*Why est_comprehensive_1 is the main estimate:* First column without controls

### est_acceptance — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Accepted job offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acceptance_text | main | text | Means comparison of acceptance rates |  | 93.64 |  |  | 92.14 |  |  |  |  |  |  |  |  | 0.086 |  |  |  | p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%.” | p. 34 ✓ “we cannot reject the equality of acceptance rates between the two treatments at the 5% level (p = 0.086, two-sample proportion test).” |

*Why est_acceptance_text is the main estimate:* Main text report of means and test

### est_acceptance_chosen_human — In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Accepted job offer, for chosen human vs assigned human

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acceptance_chosen_human_text | main | text | Means comparison of acceptance rates |  | 93.64 |  |  | 92.73 |  |  |  |  |  |  |  |  | 0.55 |  |  |  | p. 34 ✓ “In the Choice of interviewer condition, 92.73% of applicants who chose the human interviewer accepted an offer” | p. 34 ✓ “We find no significant differences in acceptance rates when comparing the Human Interviewer condition with applicants who selected the human interviewer ... (Human: p = 0.55...” |

*Why est_acceptance_chosen_human_text is the main estimate:* Main text report of means and test

### est_acceptance_chosen_ai_assigned — In Job interview and recruitment process, Choice of Interviewer versus AI Interviewer on Accepted job offer, for chosen AI vs assigned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acceptance_chosen_ai_assigned_text | main | text | Means comparison of acceptance rates |  | 92.14 |  |  | 92.57 |  |  |  |  |  |  |  |  | 0.67 |  |  |  | p. 34 ✓ “92.57% of those who chose the AI interviewer.” | p. 34 ✓ “or the AI Interviewer condition with those who selected the AI voice agent (Human: p = 0.55; AI: p = 0.67; two-sample test of proportions).” |

*Why est_acceptance_chosen_ai_assigned_text is the main estimate:* Main text report of means and test

### est_acceptance_chosen — In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Accepted job offer, for chosen AI vs chosen human

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acceptance_chosen_text | main | text | Means comparison of acceptance rates |  | 92.73 |  |  | 92.57 |  |  |  |  |  |  |  |  | 0.92 |  |  |  | p. 34 ✓ “Similarly, we find no significant difference in acceptance rates between applicants who chose the human interviewer and those who chose the AI voice agent ( p = 0.92, two-sample test of proportions).” |  |

*Why est_acceptance_chosen_text is the main estimate:* Main text report of means and test

### est_nps — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Net promoter score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_nps_text | main | text | Means comparison of NPS |  | 8.84 |  |  | 8.97 |  |  |  |  |  |  |  |  | 0.25 |  |  |  | p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” | p. 35 ✓ “AI voice agents yield a small and insignificant increase in the NPS score (p = 0.25, t-test).” |

*Why est_nps_text is the main estimate:* Main text report of means and test

### est_knowledge_company — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Recruiter knowledgeable about company

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_knowledge_company_text | main | text | Means comparison test of knowledge about company |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.58 |  |  |  | p. 35 ✓ “there were no significant differences in how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm (p = 0.58, t-test)” |  |

*Why est_knowledge_company_text is the main estimate:* Main text report of this test

### est_knowledge_role — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Recruiter knowledgeable about role

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_knowledge_role_text | main | text | Means comparison test of knowledge about role |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.11 |  |  |  | p. 35 ✓ “or the role (p = 0.11, t-test)” |  |

*Why est_knowledge_role_text is the main estimate:* Main text report of this test

### est_time_valued — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Time valued during recruitment process

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_valued_text | main | text | Means comparison test of time valued |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.24 |  |  |  | p. 35 ✓ “and in the extent to which applicants felt their time was valued by the recruiter (p = 0.24, t-test).” |  |

*Why est_time_valued_text is the main estimate:* Main text report of this test

### est_relevant_questions — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Questions relevant to job

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_relevant_questions_text | main | text | Means comparison test of relevant questions |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.044 |  |  |  | p. 35 ✓ “The only notable difference is in the perceived relevance of the interview questions, with applicants rating the AI voice agent as asking slightly more relevant questions (p = 0.044, t-test).” |  |

*Why est_relevant_questions_text is the main estimate:* Main text report of this test

### est_recruiter_quality_index — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Perceived recruiter quality index

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_recruiter_quality_index_text | main | text | Means comparison test of recruiter quality index |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.92 |  |  |  | p. 35 ✓ “The index of perceived recruiter quality, which averages the individual items, also shows no difference between treatments (p = 0.92, t-test).” |  |

*Why est_recruiter_quality_index_text is the main estimate:* Main text report of this test

### est_stress — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview stressful

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_stress_text | main | text | Means comparison test of stress |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.65 |  |  |  | p. 35 ✓ “(stressful: p = 0.65, comfortable: p = 0.69, t-test)” |  |

*Why est_stress_text is the main estimate:* Main text report of this test

### est_comfort — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview comfortable

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_comfort_text | main | text | Means comparison test of comfort |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.69 |  |  |  | p. 35 ✓ “(stressful: p = 0.65, comfortable: p = 0.69, t-test)” |  |

*Why est_comfort_text is the main estimate:* Main text report of this test

### est_naturalness — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview natural

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_naturalness_text | main | text | Means comparison test of naturalness |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.014 |  |  |  | p. 35 ✓ “In terms of naturalness, applicants rate the interview experience with the AI voice agent as significantly less natural ( p = 0.014, t-test).” |  |

*Why est_naturalness_text is the main estimate:* Main text report of this test

### est_interview_quality_index — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Perceived interview quality index

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_interview_quality_index_text | main | text | Means comparison test of interview quality index |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.076 |  |  |  | p. 35 ✓ “This results in a higher index of perceived interview quality for human-led interviews than for AI-led interviews ( p = 0.076, t-test).” |  |

*Why est_interview_quality_index_text is the main estimate:* Main text report of this test

### est_follow_up_survey — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Follow-up flow and frequency of feedback

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_follow_up_survey_text | main | text | t-test |  |  |  |  |  |  |  |  |  | mean_difference | score |  |  | 0.78 | 0.78 |  |  | p. 35 ✓ “When asked about the follow-up flow and the frequency of feedback, the applicants in both treatments rate their experience similarly (follow-up flow: p = 0.78, frequency of feedback: p = 0.25, t-test).” |  |

*Why est_follow_up_survey_text is the main estimate:* Only estimate reported for this estimand.

### est_fairness — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Interview fair

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fairness_text | main | text | t-test |  |  |  |  |  |  |  |  |  | mean_difference | score |  |  | 0.68 | 0.68 |  |  | p. 35 ✓ “When asked to rate the fairness of their interview, applicants rate it similarly across both treatments (p = 0.68, t-test).” |  |

*Why est_fairness_text is the main estimate:* Only estimate reported for this estimand.

### est_open_feedback_sentiment — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Positive sentiment in open-ended survey response

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_open_feedback_sentiment_text | main | text | Difference in proportions |  | 52 |  |  | 71 |  |  |  |  | mean_difference | percent |  |  | 0.005 | 0.005 |  |  | p. 35 ✗ “We find that of those applicants who provide a response, in AI Interviewer 71% of the responses have a positive... In contrast, in the Human Interviewer condition, 52%... exhibit positive... sentiment, respectively... The likelihood that applicants express a positive sentiment is higher in the AI Interviewer condition (p = 0.005, two-sample test of proportion).” |  |

*Why est_open_feedback_sentiment_text is the main estimate:* Only estimate reported for this estimand.

### est_language_score_chosen — In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Language test score, for chosen AI vs chosen human

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_language_score_chosen_raw | supporting | Table B.15, col (1), row Has chosen AI | OLS without controls |  | 3.37 |  |  | 3.14 |  | 3377 | -0.227*** | -0.227 | regression_coefficient | score | 0.04 |  |  | < 0.001 |  | applicant | p. 67 ✓ “Has chosen AI	-0.227***	-0.170***	-2.228***	-1.665**” | p. 37 ✓ “Applicants who selected the AI voice agent scored an average of 3.14 (out of 6) on the language test... In contrast, applicants who chose the human interviewer obtained higher test scores of 3.37... (p < 0.001 and p = 0.001, respectively, t-tests).” |
| est_language_score_chosen_controls | main | Table B.15, col (2), row Has chosen AI | OLS with controls |  | 3.37 |  |  |  |  | 3318 | -0.170*** | -0.17 | regression_coefficient | score | 0.044 |  |  |  |  | applicant | p. 67 ✓ “Has chosen AI	-0.227***	-0.170***	-2.228***	-1.665**” |  |

*Why est_language_score_chosen_controls is the main estimate:* First specification in the table that carries controls.

### est_analytical_score_chosen — In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Analytical test score, for chosen AI vs chosen human

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_analytical_score_chosen_raw | supporting | Table B.15, col (3), row Has chosen AI | OLS without controls |  | 49.77 |  |  | 47.54 |  | 3435 | -2.228*** | -2.228 | regression_coefficient | score | 0.689 |  |  | 0.001 |  | applicant | p. 67 ✓ “Has chosen AI	-0.227***	-0.170***	-2.228***	-1.665**” | p. 37 ✓ “Applicants who selected the AI voice agent scored an average of... 47.54 (out of 100) on the analytical test. In contrast, applicants who chose the human interviewer obtained higher test scores of... 49.77 on the language and analytical tests, respectively... (p < 0.001 and p = 0.001, respectively, t-tests).” |
| est_analytical_score_chosen_controls | main | Table B.15, col (4), row Has chosen AI | OLS with controls |  | 49.82 |  |  |  |  | 3374 | -1.665** | -1.665 | regression_coefficient | score | 0.775 |  |  |  |  | applicant | p. 67 ✓ “Has chosen AI	-0.227***	-0.170***	-2.228***	-1.665**” |  |

*Why est_analytical_score_chosen_controls is the main estimate:* First specification in the table that carries controls.

### est_language_score_chosen_ai — In Job interview and recruitment process, Choice of Interviewer versus AI Interviewer on Language test score, for chosen AI vs assigned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_language_score_chosen_ai_raw | supporting | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (1), row Has chosen AI | OLS without controls |  | 3.18 |  |  |  |  | 13857 | -0.040* | -0.04 | regression_coefficient | score | 0.022 |  |  |  |  | applicant | p. 68 ✓ “Has chosen AI	-0.040*	-0.005	-1.179***	-0.686*” |  |
| est_language_score_chosen_ai_controls | main | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (2), row Has chosen AI | OLS with controls |  | 3.18 |  |  |  |  | 13601 | -0.005 | -0.005 | regression_coefficient | score | 0.022 |  |  |  |  | applicant | p. 68 ✓ “Has chosen AI	-0.040*	-0.005	-1.179***	-0.686*” |  |

*Why est_language_score_chosen_ai_controls is the main estimate:* Preferred specification with controls.

### est_analytical_score_chosen_ai — In Job interview and recruitment process, Choice of Interviewer versus AI Interviewer on Analytical test score, for chosen AI vs assigned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_analytical_score_chosen_ai_raw | supporting | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (3), row Has chosen AI | OLS without controls |  | 48.72 |  |  |  |  | 14120 | -1.179*** | -1.179 | regression_coefficient | score | 0.374 |  |  |  |  | applicant | p. 68 ✓ “Has chosen AI	-0.040*	-0.005	-1.179***	-0.686*” |  |
| est_analytical_score_chosen_ai_controls | main | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (4), row Has chosen AI | OLS with controls |  | 48.62 |  |  |  |  | 13861 | -0.686* | -0.686 | regression_coefficient | score | 0.376 |  |  |  |  | applicant | p. 68 ✓ “Has chosen AI	-0.040*	-0.005	-1.179***	-0.686*” |  |

*Why est_analytical_score_chosen_ai_controls is the main estimate:* Preferred specification with controls.

### est_language_score_chosen_human — In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Language test score, for chosen human vs assigned human

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_language_score_chosen_human_raw | supporting | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (1), row Has chosen human | OLS without controls |  | 3.27 |  |  |  |  | 3672 | 0.099 ** | 0.099 | regression_coefficient | score | 0.039 |  |  |  |  | applicant | p. 68 ✓ “Has chosen human	0.099 **	0.036	0.598	-0.091” |  |
| est_language_score_chosen_human_controls | main | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (2), row Has chosen human | OLS with controls |  | 3.26 |  |  |  |  | 3583 | 0.036 | 0.036 | regression_coefficient | score | 0.04 |  |  |  |  | applicant | p. 68 ✓ “Has chosen human	0.099 **	0.036	0.598	-0.091” |  |

*Why est_language_score_chosen_human_controls is the main estimate:* Preferred specification with controls.

### est_analytical_score_chosen_human — In Job interview and recruitment process, Choice of Interviewer versus Human Interviewer on Analytical test score, for chosen human vs assigned human

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_analytical_score_chosen_human_raw | supporting | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (3), row Has chosen human | OLS without controls |  | 49.17 |  |  |  |  | 3740 | 0.598 | 0.598 | regression_coefficient | score | 0.683 |  |  |  |  | applicant | p. 68 ✓ “Has chosen human	0.099 **	0.036	0.598	-0.091” |  |
| est_analytical_score_chosen_human_controls | main | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (4), row Has chosen human | OLS with controls |  | 49.11 |  |  |  |  | 3649 | -0.091 | -0.091 | regression_coefficient | score | 0.713 |  |  |  |  | applicant | p. 68 ✓ “Has chosen human	0.099 **	0.036	0.598	-0.091” |  |

*Why est_analytical_score_chosen_human_controls is the main estimate:* Preferred specification with controls.

### est_recruiter_offer_rate — In Job interview and recruitment process, AI Interviewer versus Human Interviewer on Average job offer rate (recruiter level)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_recruiter_offer_rate | main | Table E.1, col (2), row AI Interviewer | OLS |  |  |  |  |  |  | 224 | 0.01862 | 0.01862 | regression_coefficient | proportion | 0.0215 |  |  |  |  | recruiter | p. 88 ✓ “AI Interviewer		0.01862” |  |

*Why est_recruiter_offer_rate is the main estimate:* The only specification that includes the treatment assignment variable for this outcome.

*Pass c was asked in 3 request(s) of 39, 39, 10 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 15 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 15 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 4 ✓) |
| period_start_year | 2025 (p. 15 ✓) |
| period_start_month | 3 |
| period_end_year | 2025 (p. 15 ✓) |
| period_end_month | 6 |
| sample_size | 67056 (p. 15 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| preregistration_id | "15385" (p. 3 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 7 ✓) |
| focus_dimension | ["supply", "demand"] (p. 4 ✓) |
| study_notes | "Reversed design setup where the AI replaces the worker (human recruiter) in conducting the interview. Outcomes such as hiring and retention are tracked on the recipients of the work (the applicants)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "conducting a job interview" |
| task_label | "other" [proposed: conducting a job interview] (p. 4 ✓) |
| soc_major_group | "13" (p. 7 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 14 ✓) |
| task_notes | "Reversed design: the AI replaces the human recruiter in conducting the job interview. Outcomes are primarily measured on the applicants." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "Applicants for entry-level customer service jobs" (p. 4 ✓) |
| sample_population_type | "recipients" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines"] (p. 10 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Interviewed by a human recruiter" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Applicants for entry-level customer service jobs" (p. 4 ✓) |
| sample_population_type | "recipients" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines"] (p. 10 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Interviewed by an AI voice agent" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_only" (p. 7 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | true (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Choice of Interviewer" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Applicants for entry-level customer service jobs" (p. 4 ✓) |
| sample_population_type | "recipients" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Philippines"] (p. 10 ✓) |
| n_arm | 13396 (p. 14 ✓) |
| arm_description | "Choice between a human recruiter and an AI voice agent" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: Applicant choice between AI or Human] (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | true (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "handling customer service requests" |
| task_label | "customer_interaction" (p. 21 ✓) |
| soc_major_group | "43" (p. 10 ✓) |
| task_structure | "open_ended" (p. 21 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "This measures the productivity and on-the-job outcomes of workers conditional on them being hired. The workers themselves do not use AI to perform the customer service tasks; they were merely screened by AI." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Hired from Human Interviewer" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 19 ✓) |
| sample_population | "Hired applicants" (p. 20 ✓) |
| sample_population_type | "professionals_in_domain" (p. 19 ✓) |
| sample_expertise | "expert" (p. 20 ✓) |
| sample_representativeness | "non_representative_sample" (p. 20 ✓) |
| countries | ["Philippines"] (p. 10 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Regular customer service work after being hired through a human-led interview" (p. 19 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 20 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Hired from AI Interviewer" |
| is_baseline | false |
| control_type | null (p. 19 ✓) |
| sample_population | "Hired applicants" (p. 20 ✓) |
| sample_population_type | "professionals_in_domain" (p. 20 ✓) |
| sample_expertise | "expert" (p. 20 ✓) |
| sample_representativeness | "non_representative_sample" (p. 20 ✓) |
| countries | ["Philippines"] (p. 10 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Regular customer service work after being hired through an AI-led interview" (p. 19 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 20 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

2 task(s), 5 arm(s), 223 result row(s) (88 reference-arm rows, 170 marked main). Quotes found: 437/440.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Received job offer | full sample |  | reference | ✓ |  | 0.087 |  |  |  |  | Table B.5, panel Panel A, col Received job offer (1), row AI Interviewer |
| T1 | T1 | C | Received job offer | full sample |  | main | ✓ |  |  |  | 0.0104*** | 0.0028 |  | Table B.5, panel Panel A, col Received job offer (1), row AI Interviewer |
| T1 | T1 | C | Received job offer | full sample |  | robustness |  |  |  |  | 0.0101*** | 0.0026 |  | Table B.5, panel Panel A, col Received job offer (2), row AI Interviewer |
| T1 | T1 | C | Received job offer | full sample |  | robustness |  |  |  |  | 0.0101*** | 0.0037 |  | Table B.5, panel Panel A, col Received job offer (3), row AI Interviewer |
| T1 | C |  | Started job | full sample |  | reference | ✓ |  | 0.0565 |  |  |  |  | Table B.5, panel Panel A, col Started job (4), row AI Interviewer |
| T1 | T1 | C | Started job | full sample |  | main | ✓ |  |  |  | 0.0106*** | 0.0023 |  | Table B.5, panel Panel A, col Started job (4), row AI Interviewer |
| T1 | T1 | C | Started job | full sample |  | robustness |  |  |  |  | 0.0102*** | 0.0023 |  | Table B.5, panel Panel A, col Started job (5), row AI Interviewer |
| T1 | T1 | C | Started job | full sample |  | robustness |  |  |  |  | 0.0102*** | 0.0032 |  | Table B.5, panel Panel A, col Started job (6), row AI Interviewer |
| T1 | C |  | Employed after | full sample | one month | reference | ✓ |  | 0.0498 |  |  |  |  | Table B.5, panel Panel A, col Employed after one month (7), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | one month | main | ✓ |  |  |  | 0.0091*** | 0.0022 |  | Table B.5, panel Panel A, col Employed after one month (7), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | one month | robustness |  |  |  |  | 0.0088*** | 0.0021 |  | Table B.5, panel Panel A, col Employed after one month (8), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | one month | robustness |  |  |  |  | 0.0088*** | 0.0031 |  | Table B.5, panel Panel A, col Employed after one month (9), row AI Interviewer |
| T1 | C |  | Employed after | full sample | two months | reference | ✓ |  | 0.0463 |  |  |  |  | Table B.5, panel Panel B, col Employed after two months (1), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | two months | main | ✓ |  |  |  | 0.0087*** | 0.0021 |  | Table B.5, panel Panel B, col Employed after two months (1), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | two months | robustness |  |  |  |  | 0.0081*** | 0.0021 |  | Table B.5, panel Panel B, col Employed after two months (2), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | two months | robustness |  |  |  |  | 0.0081*** | 0.003 |  | Table B.5, panel Panel B, col Employed after two months (3), row AI Interviewer |
| T1 | C |  | Employed after | full sample | three months | reference | ✓ |  | 0.0442 |  |  |  |  | Table B.5, panel Panel B, col Employed after three months (4), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | three months | main | ✓ |  |  |  | 0.0081*** | 0.0021 |  | Table B.5, panel Panel B, col Employed after three months (4), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | three months | robustness |  |  |  |  | 0.0076*** | 0.002 |  | Table B.5, panel Panel B, col Employed after three months (5), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | three months | robustness |  |  |  |  | 0.0076*** | 0.0028 |  | Table B.5, panel Panel B, col Employed after three months (6), row AI Interviewer |
| T1 | C |  | Employed after | full sample | four months | reference | ✓ |  | 0.0438 |  |  |  |  | Table B.5, panel Panel B, col Employed after four months (7), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | four months | main | ✓ |  |  |  | 0.0082*** | 0.0021 |  | Table B.5, panel Panel B, col Employed after four months (7), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | four months | robustness |  |  |  |  | 0.0077*** | 0.002 |  | Table B.5, panel Panel B, col Employed after four months (8), row AI Interviewer |
| T1 | T1 | C | Employed after | full sample | four months | robustness |  |  |  |  | 0.0077*** | 0.0026 |  | Table B.5, panel Panel B, col Employed after four months (9), row AI Interviewer |
| T1 | C |  | Started job | applicants who accepted an offer |  | reference | ✓ |  | 0.6884 |  |  |  |  | Table B.6, panel Panel A, col Started job (4), row AI Interviewer |
| T1 | T1 | C | Started job | applicants who accepted an offer |  | main | ✓ |  |  |  | 0.0452*** | 0.0158 |  | Table B.6, panel Panel A, col Started job (4), row AI Interviewer |
| T1 | T1 | C | Started job | applicants who accepted an offer |  | robustness |  |  |  |  | 0.0364** | 0.0156 |  | Table B.6, panel Panel A, col Started job (5), row AI Interviewer |
| T1 | T1 | C | Started job | applicants who accepted an offer |  | robustness |  |  |  |  | 0.0364* | 0.0219 |  | Table B.6, panel Panel A, col Started job (6), row AI Interviewer |
| T1 | C |  | Employed after | applicants who accepted an offer | one month | reference | ✓ |  | 0.606 |  |  |  |  | Table B.6, panel Panel A, col Employed after one month (7), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | one month | main | ✓ |  |  |  | 0.0372** | 0.0167 |  | Table B.6, panel Panel A, col Employed after one month (7), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | one month | robustness |  |  |  |  | 0.0351** | 0.0166 |  | Table B.6, panel Panel A, col Employed after one month (8), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | one month | robustness |  |  |  |  | 0.0351* | 0.0194 |  | Table B.6, panel Panel A, col Employed after one month (9), row AI Interviewer |
| T1 | C |  | Employed after | applicants who accepted an offer | two months | reference | ✓ |  | 0.5634 |  |  |  |  | Table B.6, panel Panel B, col Employed after two months (1), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | two months | main | ✓ |  |  |  | 0.0359** | 0.017 |  | Table B.6, panel Panel B, col Employed after two months (1), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | two months | robustness |  |  |  |  | 0.0326* | 0.017 |  | Table B.6, panel Panel B, col Employed after two months (2), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | two months | robustness |  |  |  |  | 0.0326 | 0.0201 |  | Table B.6, panel Panel B, col Employed after two months (3), row AI Interviewer |
| T1 | C |  | Employed after | applicants who accepted an offer | three months | reference | ✓ |  | 0.5371 |  |  |  |  | Table B.6, panel Panel B, col Employed after three months (4), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | three months | main | ✓ |  |  |  | 0.0325* | 0.0171 |  | Table B.6, panel Panel B, col Employed after three months (4), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | three months | robustness |  |  |  |  | 0.0287* | 0.0171 |  | Table B.6, panel Panel B, col Employed after three months (5), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | three months | robustness |  |  |  |  | 0.0287 | 0.0183 |  | Table B.6, panel Panel B, col Employed after three months (6), row AI Interviewer |
| T1 | C |  | Employed after | applicants who accepted an offer | four months | reference | ✓ |  | 0.5326 |  |  |  |  | Table B.6, panel Panel B, col Employed after four months (7), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | four months | main | ✓ |  |  |  | 0.0334* | 0.0171 |  | Table B.6, panel Panel B, col Employed after four months (7), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | four months | robustness |  |  |  |  | 0.0297* | 0.0172 |  | Table B.6, panel Panel B, col Employed after four months (8), row AI Interviewer |
| T1 | T1 | C | Employed after | applicants who accepted an offer | four months | robustness |  |  |  |  | 0.0297* | 0.0172 |  | Table B.6, panel Panel B, col Employed after four months (9), row AI Interviewer |
| T1 | C |  | Percentage of topics covered | full sample |  | reference | ✓ |  | 0.38 |  |  |  |  | text |
| T1 | T1 | C | Percentage of topics covered | full sample |  | main | ✓ |  | 0.45 |  |  |  | p < 0.001 | text |
| T1 | C |  | Correlation of actual with guideline topic order | full sample |  | reference | ✓ |  | 0.33 |  |  |  |  | text |
| T1 | T1 | C | Correlation of actual with guideline topic order | full sample |  | main | ✓ |  | 0.53 |  |  |  | p < 0.001 | text |
| T1 | C |  | Similarity of actual with guideline questions | full sample |  | reference | ✓ |  | 0.43 |  |  |  |  | text |
| T1 | T1 | C | Similarity of actual with guideline questions | full sample |  | main | ✓ |  | 0.59 |  |  |  | p < 0.001 | text |
| T1 | C |  | Distance between average and actual recruiter question | Introduction |  | reference | ✓ |  | 0.217 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Introduction |
| T1 | T1 | C | Distance between average and actual recruiter question | Introduction |  | main | ✓ |  | 0.103 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Introduction |
| T1 | C |  | Distance between average and actual recruiter question | Source verification |  | reference | ✓ |  | 0.364 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Source verification |
| T1 | T1 | C | Distance between average and actual recruiter question | Source verification |  | main | ✓ |  | 0.486 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Source verification |
| T1 | C |  | Distance between average and actual recruiter question | Location and commute |  | reference | ✓ |  | 0.288 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Location and commute |
| T1 | T1 | C | Distance between average and actual recruiter question | Location and commute |  | main | ✓ |  | 0.166 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Location and commute |
| T1 | C |  | Distance between average and actual recruiter question | Motivation & attrition risks – Motivation and goals |  | reference | ✓ |  | 0.332 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Motivation and goals |
| T1 | T1 | C | Distance between average and actual recruiter question | Motivation & attrition risks – Motivation and goals |  | main | ✓ |  | 0.091 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Motivation and goals |
| T1 | C |  | Distance between average and actual recruiter question | Motivation & attrition risks – Shifting schedule |  | reference | ✓ |  | 0.189 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Shifting schedule |
| T1 | T1 | C | Distance between average and actual recruiter question | Motivation & attrition risks – Shifting schedule |  | main | ✓ |  | 0.046 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Shifting schedule |
| T1 | C |  | Distance between average and actual recruiter question | Motivation & attrition risks – Age verification |  | reference | ✓ |  | 0.33 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Age verification |
| T1 | T1 | C | Distance between average and actual recruiter question | Motivation & attrition risks – Age verification |  | main | ✓ |  | 0.041 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Age verification |
| T1 | C |  | Distance between average and actual recruiter question | Motivation & attrition risks – Training |  | reference | ✓ |  | 0.248 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Training |
| T1 | T1 | C | Distance between average and actual recruiter question | Motivation & attrition risks – Training |  | main | ✓ |  | 0.027 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Training |
| T1 | C |  | Distance between average and actual recruiter question | Motivation & attrition risks – Planned vacation |  | reference | ✓ |  | 0.101 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Planned vacation |
| T1 | T1 | C | Distance between average and actual recruiter question | Motivation & attrition risks – Planned vacation |  | main | ✓ |  | 0.031 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Planned vacation |
| T1 | C |  | Distance between average and actual recruiter question | Motivation & attrition risks – Other |  | reference | ✓ |  | 0.341 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Other |
| T1 | T1 | C | Distance between average and actual recruiter question | Motivation & attrition risks – Other |  | main | ✓ |  | 0.118 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Motivation & attrition risks – Other |
| T1 | C |  | Distance between average and actual recruiter question | Education verification |  | reference | ✓ |  | 0.187 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Education verification |
| T1 | T1 | C | Distance between average and actual recruiter question | Education verification |  | main | ✓ |  | 0.089 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Education verification |
| T1 | C |  | Distance between average and actual recruiter question | Compensation expectations |  | reference | ✓ |  | 0.208 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Compensation expectations |
| T1 | T1 | C | Distance between average and actual recruiter question | Compensation expectations |  | main | ✓ |  | 0.035 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Compensation expectations |
| T1 | C |  | Distance between average and actual recruiter question | Employment history |  | reference | ✓ |  | 0.272 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Employment history |
| T1 | T1 | C | Distance between average and actual recruiter question | Employment history |  | main | ✓ |  | 0.141 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Employment history |
| T1 | C |  | Distance between average and actual recruiter question | Re-hire eligibility check |  | reference | ✓ |  | 0.27 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Re-hire eligibility check |
| T1 | T1 | C | Distance between average and actual recruiter question | Re-hire eligibility check |  | main | ✓ |  | 0.041 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Re-hire eligibility check |
| T1 | C |  | Distance between average and actual recruiter question | Availability |  | reference | ✓ |  | 0.276 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Availability |
| T1 | T1 | C | Distance between average and actual recruiter question | Availability |  | main | ✓ |  | 0.099 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Availability |
| T1 | C |  | Distance between average and actual recruiter question | Data verification |  | reference | ✓ |  | 0.254 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Data verification |
| T1 | T1 | C | Distance between average and actual recruiter question | Data verification |  | main | ✓ |  | 0.095 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Data verification |
| T1 | C |  | Distance between average and actual recruiter question | Needs assessment |  | reference | ✓ |  | 0.36 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Needs assessment |
| T1 | T1 | C | Distance between average and actual recruiter question | Needs assessment |  | main | ✓ |  | 0.462 |  |  |  | p < 0.05 | Table B.8, col AI Interviewer distance score (2), row Needs assessment |
| T1 | C |  | Distance between average and actual recruiter question | Profiling |  | reference | ✓ |  | 0.445 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Profiling |
| T1 | T1 | C | Distance between average and actual recruiter question | Profiling |  | main | ✓ |  | 0.283 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Profiling |
| T1 | C |  | Distance between average and actual recruiter question | Further procedure |  | reference | ✓ |  | 0.326 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Further procedure |
| T1 | T1 | C | Distance between average and actual recruiter question | Further procedure |  | main | ✓ |  | 0.064 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Further procedure |
| T1 | C |  | Distance between average and actual recruiter question | Wrap-up & referrals – Referral |  | reference | ✓ |  | 0.341 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Wrap-up & referrals – Referral |
| T1 | T1 | C | Distance between average and actual recruiter question | Wrap-up & referrals – Referral |  | main | ✓ |  | 0.412 |  |  |  | p > 0.10 | Table B.8, col AI Interviewer distance score (2), row Wrap-up & referrals – Referral |
| T1 | C |  | Distance between average and actual recruiter question | Wrap-up & referrals – Closing |  | reference | ✓ |  | 0.301 |  |  |  |  | Table B.8, col AI Interviewer distance score (2), row Wrap-up & referrals – Closing |
| T1 | T1 | C | Distance between average and actual recruiter question | Wrap-up & referrals – Closing |  | main | ✓ |  | 0.191 |  |  |  | p < 0.001 | Table B.8, col AI Interviewer distance score (2), row Wrap-up & referrals – Closing |
| T1 | C |  | Likelihood that interviewer next move is follow-up question | responses with no specificity deficit |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Likelihood that interviewer next move is follow-up question | responses with no specificity deficit |  | main | ✓ |  |  |  |  |  | p < 0.001 | text |
| T1 | C |  | Likelihood that interviewer next move is follow-up question | responses with specificity deficit |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Likelihood that interviewer next move is follow-up question | responses with specificity deficit |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T1 | C |  | Likelihood that interviewer next move is follow-up question | responses with no substantive deficit |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Likelihood that interviewer next move is follow-up question | responses with no substantive deficit |  | main | ✓ |  |  |  |  |  | <0.001 | text |
| T1 | C |  | Likelihood that interviewer next move is follow-up question | responses with substantive deficit |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Likelihood that interviewer next move is follow-up question | responses with substantive deficit |  | main | ✓ |  |  |  |  |  | 0.69 | text |
| T1 | C |  | Number of unique information elements elicited | topic-opening questions only |  | reference | ✓ |  | 8.26 |  |  |  |  | text |
| T1 | T1 | C | Number of unique information elements elicited | topic-opening questions only |  | main | ✓ |  | 13.02 |  |  |  | <0.001 | text |
| T1 | C |  | Number of unique information elements elicited | topic-opening and follow-up questions |  | reference | ✓ |  | 10.06 |  |  |  |  | text |
| T1 | T1 | C | Number of unique information elements elicited | topic-opening and follow-up questions |  | main | ✓ |  | 14.67 |  |  |  | <0.001 | text |
| T1 | C |  | Number of exchanges interviewer-applicant | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Number of exchanges interviewer-applicant |
| T1 | T1 | C | Number of exchanges interviewer-applicant | full sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Number of exchanges interviewer-applicant |
| T1 | C |  | Vocabulary richness score | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Vocabulary richness score |
| T1 | T1 | C | Vocabulary richness score | full sample |  | main | ✓ |  |  |  |  |  | ns. | Figure 4, panel Panel B, row Vocabulary richness score |
| T1 | C |  | Syntactic complexity score | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Syntactic complexity score |
| T1 | T1 | C | Syntactic complexity score | full sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Syntactic complexity score |
| T1 | C |  | Discourse marker frequency | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Discourse marker frequency |
| T1 | T1 | C | Discourse marker frequency | full sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Discourse marker frequency |
| T1 | C |  | Linguistic style match index | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Linguistic style match Index |
| T1 | T1 | C | Linguistic style match index | full sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Linguistic style match Index |
| T1 | C |  | Filler word frequency | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Filler word frequency |
| T1 | T1 | C | Filler word frequency | full sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Filler word frequency |
| T1 | C |  | Number of questions by applicant | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Number of questions by applicant |
| T1 | T1 | C | Number of questions by applicant | full sample |  | main | ✓ |  |  |  |  |  | ns. | Figure 4, panel Panel B, row Number of questions by applicant |
| T1 | C |  | Backchannel cue frequency | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Panel B, row Backchannel cue frequency |
| T1 | T1 | C | Backchannel cue frequency | full sample |  | main | ✓ |  |  |  |  |  | *** | Figure 4, panel Panel B, row Backchannel cue frequency |
| T1 | C |  | Interview score by recruiter | full sample |  | reference | ✓ |  | 1.9 |  |  |  |  | text |
| T1 | T1 | C | Interview score by recruiter | full sample |  | main | ✓ |  | 2.01 |  |  |  | <0.001 | text |
| T1 | C |  | Positive sentiment in interview justification | full sample |  | reference | ✓ |  | 24.0 |  |  |  |  | text |
| T1 | T1 | C | Positive sentiment in interview justification | full sample |  | main | ✓ |  | 31.0 |  |  |  | <0.001 | text |
| T1 | C |  | Predictive weight of interview score on job offer | full sample |  | reference | ✓ |  | 0.38 |  |  |  |  | Table 2, col Job Offer Made (1), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of interview score on job offer | full sample |  | main | ✓ |  |  |  | -0.047*** | 0.012 | *** | Table 2, col Job Offer Made (1), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of interview score on job offer | full sample |  | supporting |  |  |  |  | -0.029** | 0.012 | ** | Table 2, col Job Offer Made (2), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of interview score on job offer | full sample |  | robustness |  |  |  |  | -0.038*** | 0.011 | *** | Table B.10, col Job Offer Made (1), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of interview score on job offer | full sample |  | robustness |  |  |  |  | -0.026** | 0.011 | ** | Table B.10, col Job Offer Made (2), row Interview score (std.) × AI Interviewer |
| T1 | C |  | Predictive weight of language test score on job offer | full sample |  | reference | ✓ |  | 0.38 |  |  |  |  | Table 2, col Job Offer Made (1), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of language test score on job offer | full sample |  | main | ✓ |  |  |  | 0.028** | 0.012 | ** | Table 2, col Job Offer Made (1), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of language test score on job offer | full sample |  | supporting |  |  |  |  | 0.022* | 0.011 | * | Table 2, col Job Offer Made (2), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of language test score on job offer | full sample |  | robustness |  |  |  |  | 0.015 | 0.011 |  | Table B.10, col Job Offer Made (1), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of language test score on job offer | full sample |  | robustness |  |  |  |  | 0.015 | 0.01 |  | Table B.10, col Job Offer Made (2), row Language test score (std.) × AI Interviewer |
| T1 | C |  | Predictive weight of analytical test score on job offer | full sample |  | reference | ✓ |  | 0.38 |  |  |  |  | Table 2, col Job Offer Made (1), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of analytical test score on job offer | full sample |  | main | ✓ |  |  |  | -0.003 | 0.012 |  | Table 2, col Job Offer Made (1), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of analytical test score on job offer | full sample |  | supporting |  |  |  |  | 0.001 | 0.012 |  | Table 2, col Job Offer Made (2), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of analytical test score on job offer | full sample |  | robustness |  |  |  |  | -0.003 | 0.011 |  | Table B.10, col Job Offer Made (1), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of analytical test score on job offer | full sample |  | robustness |  |  |  |  | 0.001 | 0.011 |  | Table B.10, col Job Offer Made (2), row Analytical test score (std.) × AI Interviewer |
| T1 | C |  | Predictive weight of interview score on job offer | recruiters who consider interview <= test (survey) |  | reference | ✓ |  | 0.32 |  |  |  |  | Table B.11, col Recruiters who consider interview ≤ test (survey) (1), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of interview score on job offer | recruiters who consider interview <= test (survey) |  | main | ✓ |  |  |  | -0.021 | 0.018 |  | Table B.11, col Recruiters who consider interview ≤ test (survey) (1), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of interview score on job offer | recruiters who consider interview <= test (survey) |  | supporting |  |  |  |  | -0.024 | 0.017 |  | Table B.11, col Recruiters who consider interview ≤ test (survey) (2), row Interview score (std.) × AI Interviewer |
| T1 | C |  | Predictive weight of language test score on job offer | recruiters who consider interview <= test (survey) |  | reference | ✓ |  | 0.32 |  |  |  |  | Table B.11, col Recruiters who consider interview ≤ test (survey) (1), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of language test score on job offer | recruiters who consider interview <= test (survey) |  | main | ✓ |  |  |  | 0.042** | 0.017 | ** | Table B.11, col Recruiters who consider interview ≤ test (survey) (1), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of language test score on job offer | recruiters who consider interview <= test (survey) |  | supporting |  |  |  |  | 0.036** | 0.016 | ** | Table B.11, col Recruiters who consider interview ≤ test (survey) (2), row Language test score (std.) × AI Interviewer |
| T1 | C |  | Predictive weight of analytical test score on job offer | recruiters who consider interview <= test (survey) |  | reference | ✓ |  | 0.32 |  |  |  |  | Table B.11, col Recruiters who consider interview ≤ test (survey) (1), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of analytical test score on job offer | recruiters who consider interview <= test (survey) |  | main | ✓ |  |  |  | -0.001 | 0.018 |  | Table B.11, col Recruiters who consider interview ≤ test (survey) (1), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of analytical test score on job offer | recruiters who consider interview <= test (survey) |  | supporting |  |  |  |  | 0.006 | 0.017 |  | Table B.11, col Recruiters who consider interview ≤ test (survey) (2), row Analytical test score (std.) × AI Interviewer |
| T1 | C |  | Predictive weight of interview score on job offer | recruiters who consider interview > test (survey) |  | reference | ✓ |  | 0.42 |  |  |  |  | Table B.11, col Recruiters who consider interview > test (survey) (3), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of interview score on job offer | recruiters who consider interview > test (survey) |  | main | ✓ |  |  |  | -0.086*** | 0.029 | *** | Table B.11, col Recruiters who consider interview > test (survey) (3), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of interview score on job offer | recruiters who consider interview > test (survey) |  | supporting |  |  |  |  | -0.059* | 0.031 | * | Table B.11, col Recruiters who consider interview > test (survey) (4), row Interview score (std.) × AI Interviewer |
| T1 | C |  | Predictive weight of language test score on job offer | recruiters who consider interview > test (survey) |  | reference | ✓ |  | 0.42 |  |  |  |  | Table B.11, col Recruiters who consider interview > test (survey) (3), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of language test score on job offer | recruiters who consider interview > test (survey) |  | main | ✓ |  |  |  | 0.045 | 0.031 |  | Table B.11, col Recruiters who consider interview > test (survey) (3), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of language test score on job offer | recruiters who consider interview > test (survey) |  | supporting |  |  |  |  | 0.038 | 0.032 |  | Table B.11, col Recruiters who consider interview > test (survey) (4), row Language test score (std.) × AI Interviewer |
| T1 | C |  | Predictive weight of analytical test score on job offer | recruiters who consider interview > test (survey) |  | reference | ✓ |  | 0.42 |  |  |  |  | Table B.11, col Recruiters who consider interview > test (survey) (3), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of analytical test score on job offer | recruiters who consider interview > test (survey) |  | main | ✓ |  |  |  | 0.026 | 0.032 |  | Table B.11, col Recruiters who consider interview > test (survey) (3), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Predictive weight of analytical test score on job offer | recruiters who consider interview > test (survey) |  | supporting |  |  |  |  | 0.031 | 0.031 |  | Table B.11, col Recruiters who consider interview > test (survey) (4), row Analytical test score (std.) × AI Interviewer |
| T1 | C |  | Interview is comprehensive | full sample |  | reference | ✓ |  | 0.3879 |  |  |  |  | Table B.17, col Interview is comprehensive (1), row Direct AI Interview |
| T1 | T1 | C | Interview is comprehensive | full sample |  | main | ✓ |  |  |  | 0.0299*** | 0.0116 | *** | Table B.17, col Interview is comprehensive (1), row Direct AI Interview |
| T1 | T1 | C | Interview is comprehensive | full sample |  | supporting |  |  |  |  | 0.0482*** | 0.0099 | *** | Table B.17, col Interview is comprehensive (2), row Direct AI Interview |
| T1 | C |  | Accepted job offer | full sample |  | reference | ✓ |  | 93.64 |  |  |  |  | text |
| T1 | T1 | C | Accepted job offer | full sample |  | main | ✓ |  | 92.14 |  |  |  | 0.086 | text |
| T1 | C |  | Accepted job offer | chosen human vs assigned human |  | reference | ✓ |  | 93.64 |  |  |  |  | text |
| T1 | T2 | C | Accepted job offer | chosen human vs assigned human |  | main | ✓ |  | 92.73 |  |  |  | 0.55 | text |
| T1 | T1 |  | Accepted job offer | chosen AI vs assigned AI |  | reference | ✓ |  | 92.14 |  |  |  |  | text |
| T1 | T2 | T1 | Accepted job offer | chosen AI vs assigned AI |  | main | ✓ |  | 92.57 |  |  |  | 0.67 | text |
| T1 | C |  | Accepted job offer | chosen AI vs chosen human |  | reference | ✓ |  | 92.73 |  |  |  |  | text |
| T1 | T2 | C | Accepted job offer | chosen AI vs chosen human |  | main | ✓ |  | 92.57 |  |  |  | 0.92 | text |
| T1 | C |  | Net promoter score | full sample |  | reference | ✓ |  | 8.84 |  |  |  |  | text |
| T1 | T1 | C | Net promoter score | full sample |  | main | ✓ |  | 8.97 |  |  |  | 0.25 | text |
| T1 | C |  | Recruiter knowledgeable about company | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Recruiter knowledgeable about company | full sample |  | main | ✓ |  |  |  |  |  | 0.58 | text |
| T1 | C |  | Recruiter knowledgeable about role | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Recruiter knowledgeable about role | full sample |  | main | ✓ |  |  |  |  |  | 0.11 | text |
| T1 | C |  | Time valued during recruitment process | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time valued during recruitment process | full sample |  | main | ✓ |  |  |  |  |  | 0.24 | text |
| T1 | C |  | Questions relevant to job | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Questions relevant to job | full sample |  | main | ✓ |  |  |  |  |  | 0.044 | text |
| T1 | C |  | Perceived recruiter quality index | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived recruiter quality index | full sample |  | main | ✓ |  |  |  |  |  | 0.92 | text |
| T1 | C |  | Interview stressful | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Interview stressful | full sample |  | main | ✓ |  |  |  |  |  | 0.65 | text |
| T1 | C |  | Interview comfortable | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Interview comfortable | full sample |  | main | ✓ |  |  |  |  |  | 0.69 | text |
| T1 | C |  | Interview natural | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Interview natural | full sample |  | main | ✓ |  |  |  |  |  | 0.014 | text |
| T1 | C |  | Perceived interview quality index | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived interview quality index | full sample |  | main | ✓ |  |  |  |  |  | 0.076 | text |
| T1 | C |  | Follow-up flow and frequency of feedback | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Follow-up flow and frequency of feedback | full sample |  | main | ✓ |  |  |  |  |  | 0.78 | text |
| T1 | C |  | Interview fair | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Interview fair | full sample |  | main | ✓ |  |  |  |  |  | 0.68 | text |
| T1 | C |  | Positive sentiment in open-ended survey response | full sample |  | reference | ✓ |  | 52 |  |  |  |  | text |
| T1 | T1 | C | Positive sentiment in open-ended survey response | full sample |  | main | ✓ |  | 71 |  |  |  | 0.005 | text |
| T1 | C |  | Language test score | chosen AI vs chosen human |  | reference |  |  | 3.37 |  |  |  |  | Table B.15, col (1), row Has chosen AI |
| T1 | T2 | C | Language test score | chosen AI vs chosen human |  | supporting |  |  | 3.14 |  | -0.227*** | 0.04 | < 0.001 | Table B.15, col (1), row Has chosen AI |
| T1 | T2 | C | Language test score | chosen AI vs chosen human |  | main | ✓ |  |  |  | -0.170*** | 0.044 |  | Table B.15, col (2), row Has chosen AI |
| T1 | C |  | Analytical test score | chosen AI vs chosen human |  | reference |  |  | 49.77 |  |  |  |  | Table B.15, col (3), row Has chosen AI |
| T1 | T2 | C | Analytical test score | chosen AI vs chosen human |  | supporting |  |  | 47.54 |  | -2.228*** | 0.689 | 0.001 | Table B.15, col (3), row Has chosen AI |
| T1 | T2 | C | Analytical test score | chosen AI vs chosen human |  | main | ✓ |  |  |  | -1.665** | 0.775 |  | Table B.15, col (4), row Has chosen AI |
| T1 | T1 |  | Language test score | chosen AI vs assigned AI |  | reference |  |  | 3.18 |  |  |  |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (1), row Has chosen AI |
| T1 | T2 | T1 | Language test score | chosen AI vs assigned AI |  | supporting |  |  |  |  | -0.040* | 0.022 |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (1), row Has chosen AI |
| T1 | T2 | T1 | Language test score | chosen AI vs assigned AI |  | main | ✓ |  |  |  | -0.005 | 0.022 |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (2), row Has chosen AI |
| T1 | T1 |  | Analytical test score | chosen AI vs assigned AI |  | reference |  |  | 48.72 |  |  |  |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (3), row Has chosen AI |
| T1 | T2 | T1 | Analytical test score | chosen AI vs assigned AI |  | supporting |  |  |  |  | -1.179*** | 0.374 |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (3), row Has chosen AI |
| T1 | T2 | T1 | Analytical test score | chosen AI vs assigned AI |  | main | ✓ |  |  |  | -0.686* | 0.376 |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col (4), row Has chosen AI |
| T1 | C |  | Language test score | chosen human vs assigned human |  | reference |  |  | 3.27 |  |  |  |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (1), row Has chosen human |
| T1 | T2 | C | Language test score | chosen human vs assigned human |  | supporting |  |  |  |  | 0.099 ** | 0.039 |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (1), row Has chosen human |
| T1 | T2 | C | Language test score | chosen human vs assigned human |  | main | ✓ |  |  |  | 0.036 | 0.04 |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (2), row Has chosen human |
| T1 | C |  | Analytical test score | chosen human vs assigned human |  | reference |  |  | 49.17 |  |  |  |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (3), row Has chosen human |
| T1 | T2 | C | Analytical test score | chosen human vs assigned human |  | supporting |  |  |  |  | 0.598 | 0.683 |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (3), row Has chosen human |
| T1 | T2 | C | Analytical test score | chosen human vs assigned human |  | main | ✓ |  |  |  | -0.091 | 0.713 |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col (4), row Has chosen human |
| T1 | C |  | Average job offer rate (recruiter level) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E.1, col (2), row AI Interviewer |
| T1 | T1 | C | Average job offer rate (recruiter level) | full sample |  | main | ✓ |  |  |  | 0.01862 | 0.0215 |  | Table E.1, col (2), row AI Interviewer |
| T2 | C2 |  | Separation was voluntary | full sample |  | reference | ✓ |  | 0.5825 |  |  |  |  | text |
| T2 | T3 | C2 | Separation was voluntary | full sample |  | main | ✓ |  | 0.5881 |  |  |  | p = 0.95 | text |
| T2 | C2 |  | Average handle time | full sample |  | reference | ✓ |  | 23.992 |  |  |  |  | Table 1, col Average handle time (minutes) (1), row AI Interviewer |
| T2 | T3 | C2 | Average handle time | full sample |  | main | ✓ |  |  |  | 1.519 | 1.027 |  | Table 1, col Average handle time (minutes) (1), row AI Interviewer |
| T2 | T3 | C2 | Average handle time | full sample |  | supporting |  |  |  |  | 1.332 | 1.005 |  | Table 1, col Average handle time (minutes) (2), row AI Interviewer |
| T2 | C2 |  | Quality assurance | full sample |  | reference | ✓ |  | 86.265 |  |  |  |  | Table 1, col Quality assurance (0-100) (3), row AI Interviewer |
| T2 | T3 | C2 | Quality assurance | full sample |  | main | ✓ |  |  |  | -0.293 | 0.535 |  | Table 1, col Quality assurance (0-100) (3), row AI Interviewer |
| T2 | T3 | C2 | Quality assurance | full sample |  | supporting |  |  |  |  | -0.318 | 0.516 |  | Table 1, col Quality assurance (0-100) (4), row AI Interviewer |
| T2 | C2 |  | Customer satisfaction | full sample |  | reference | ✓ |  | 66.946 |  |  |  |  | Table 1, col Customer satisfaction (0-100) (5), row AI Interviewer |
| T2 | T3 | C2 | Customer satisfaction | full sample |  | main | ✓ |  |  |  | 1.618 | 0.99 |  | Table 1, col Customer satisfaction (0-100) (5), row AI Interviewer |
| T2 | T3 | C2 | Customer satisfaction | full sample |  | supporting |  |  |  |  | 1.444 | 0.971 |  | Table 1, col Customer satisfaction (0-100) (6), row AI Interviewer |

### Checks: 49 failing, 329 warnings

- **fail** `tasks[0].results[190].stats` quote_not_found: quote not found in the PDF text (p. 35): "We find that of those applicants who provide a response, in AI Interviewer 71% of the responses have a positive... In co"
- **fail** `tasks[0].results[191].stats` quote_not_found: quote not found in the PDF text (p. 35): "We find that of those applicants who provide a response, in AI Interviewer 71% of the responses have a positive... In co"
- **fail** `tasks[0].results[191].effect` quote_not_found: quote not found in the PDF text (p. 35): "We find that of those applicants who provide a response, in AI Interviewer 71% of the responses have a positive... In co"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.087 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 0.0463 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 0.0442 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.0438 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = 0.217 does not appear in its quote
- **fail** `tasks[0].results[52].stats:mean` number_not_in_quote: mean = 0.364 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 0.288 does not appear in its quote
- **fail** `tasks[0].results[56].stats:mean` number_not_in_quote: mean = 0.332 does not appear in its quote
- **fail** `tasks[0].results[58].stats:mean` number_not_in_quote: mean = 0.189 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 0.33 does not appear in its quote
- **fail** `tasks[0].results[62].stats:mean` number_not_in_quote: mean = 0.248 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 0.101 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 0.341 does not appear in its quote
- **fail** `tasks[0].results[68].stats:mean` number_not_in_quote: mean = 0.187 does not appear in its quote
- **fail** `tasks[0].results[70].stats:mean` number_not_in_quote: mean = 0.208 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 0.272 does not appear in its quote
- **fail** `tasks[0].results[74].stats:mean` number_not_in_quote: mean = 0.27 does not appear in its quote
- **fail** `tasks[0].results[76].stats:mean` number_not_in_quote: mean = 0.276 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = 0.254 does not appear in its quote
- **fail** `tasks[0].results[80].stats:mean` number_not_in_quote: mean = 0.36 does not appear in its quote
- **fail** `tasks[0].results[82].stats:mean` number_not_in_quote: mean = 0.445 does not appear in its quote
- **fail** `tasks[0].results[84].stats:mean` number_not_in_quote: mean = 0.326 does not appear in its quote
- **fail** `tasks[0].results[86].stats:mean` number_not_in_quote: mean = 0.341 does not appear in its quote
- **fail** `tasks[0].results[88].stats:mean` number_not_in_quote: mean = 0.301 does not appear in its quote
- **fail** `tasks[0].results[122].stats:mean` number_not_in_quote: mean = 0.38 does not appear in its quote
- **fail** `tasks[0].results[127].stats:mean` number_not_in_quote: mean = 0.38 does not appear in its quote
- **fail** `tasks[0].results[132].stats:mean` number_not_in_quote: mean = 0.38 does not appear in its quote
- **fail** `tasks[0].results[137].stats:mean` number_not_in_quote: mean = 0.32 does not appear in its quote
- **fail** `tasks[0].results[140].stats:mean` number_not_in_quote: mean = 0.32 does not appear in its quote
- **fail** `tasks[0].results[143].stats:mean` number_not_in_quote: mean = 0.32 does not appear in its quote
- **fail** `tasks[0].results[146].stats:mean` number_not_in_quote: mean = 0.42 does not appear in its quote
- **fail** `tasks[0].results[149].stats:mean` number_not_in_quote: mean = 0.42 does not appear in its quote
- **fail** `tasks[0].results[152].stats:mean` number_not_in_quote: mean = 0.42 does not appear in its quote
- **fail** `tasks[0].results[155].stats:mean` number_not_in_quote: mean = 0.3879 does not appear in its quote
- **fail** `tasks[0].results[160].stats:mean` number_not_in_quote: mean = 93.64 does not appear in its quote
- **fail** `tasks[0].results[162].stats:mean` number_not_in_quote: mean = 92.14 does not appear in its quote
- **fail** `tasks[0].results[164].stats:mean` number_not_in_quote: mean = 92.73 does not appear in its quote
- **fail** `tasks[0].results[165].stats:mean` number_not_in_quote: mean = 92.57 does not appear in its quote
- **fail** `tasks[0].results[198].stats:mean` number_not_in_quote: mean = 3.18 does not appear in its quote
- **fail** `tasks[0].results[201].stats:mean` number_not_in_quote: mean = 48.72 does not appear in its quote
- **fail** `tasks[0].results[204].stats:mean` number_not_in_quote: mean = 3.27 does not appear in its quote
- **fail** `tasks[0].results[207].stats:mean` number_not_in_quote: mean = 49.17 does not appear in its quote
- **fail** `tasks[0].results[211].effect:se` number_not_in_quote: se = 0.0215 does not appear in its quote
- **fail** `tasks[1].results[2].stats:mean` number_not_in_quote: mean = 23.992 does not appear in its quote
- **fail** `tasks[1].results[5].stats:mean` number_not_in_quote: mean = 86.265 does not appear in its quote
- **fail** `tasks[1].results[8].stats:mean` number_not_in_quote: mean = 66.946 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0028 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0026 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.0037 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0023 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.0023 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0032 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.0022 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.0031 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.0028 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.0026 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.0158 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.0156 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.0219 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.0167 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.0166 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.0194 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.0201 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.0171 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.0171 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 4575 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.0183 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 5 of 5; outcomes 44 of 44
- estimands: 88 in both runs, 0 only here, 0 only in r2
- estimates: 135 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 8/8, arms 39/40
- design cells over 0 runs and the primary: 51 agree, 8 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data', 'private_admin_data') by 2 of 3 readings; also ('experimental_data', 'firm_survey', 'private_admin_data', 'worker_household_survey') (1)
- `study.incentivized`: 'yes' by 2 of 3 readings; also not_stated (1)
- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: 3 readings, no majority: ('substitute_complement',) (1), () (1), ('productivity',) (1)
- `study.focus_dimension`: ('supply',) by 2 of 3 readings; also ('demand', 'supply') (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].ai_role`: 'ai_only' by 2 of 3 readings; also other (1)
