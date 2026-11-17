# Split extraction, a trial — Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews (c4c607a8514d)

Four passes run 2026-11-17 06:13 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 320,386 input and 103,931 output tokens, about $1.89. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Recruitment Process | Applicants participate in a job interview and standardized tests, and human recruiters evaluate them to make job offer decisions. Hired applicants are tracked for retention and job performance. | Applicants for customer service jobs and human recruiters | p. 5 ✓ “We conducted our natural field experiment in partnership with a recruitment firm2 involving 70,884 applications for entry-level customer service jobs” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human Interviewer | Applicants are interviewed by a human recruiter. | Applicants randomized into the Human Interviewer condition | 13557 | p. 14 ✓ “13,557 applications (20.22%) were randomized into the Human Interviewer condition” | p. 13 ✓ “In the Human Interviewer condition, applicants are interviewed by a human recruiter.” |
| T1 | T1 |  |  | AI Interviewer | Applicants are interviewed by an AI voice agent. | Applicants randomized into the AI Interviewer condition | 40103 | p. 14 ✓ “In total, 40,103 applications (59.81%) were randomized into the AI Interviewer condition” | p. 13 ✓ “In the AI Interviewer condition, applicants are instead interviewed by an AI voice agent.” |
| T2 | T1 |  |  | Choice of Interviewer | Applicants choose whether to be interviewed by a human or an AI voice agent. | Applicants randomized into the Choice of Interviewer condition | 13396 | p. 14 ✓ “and 13,396 (19.98%) into the Choice of Interviewer condition” | p. 13 ✓ “Lastly, in the Choice of Interviewer condition, applicants can choose whether a human or an AI voice agent will interview them.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| job_offer | Received job offer | indicator | up | labour_market |  | employment_hiring | worker | Company records | p. 16 ✓ “Figure 1 displays the treatment effects in the unconditional sample.” |
| started_job | Started job | indicator | up | labour_market |  | employment_hiring | worker | Company records | p. 16 ✓ “Figure 1 displays the treatment effects in the unconditional sample.” |
| retention | Employed after period | indicator | up | labour_market |  | employment_hiring | worker | Company records | p. 16 ✓ “Figure 1 displays the treatment effects in the unconditional sample.” |
| handle_time | Average handle time | minutes | down | performance | duration | productivity_time | worker | Company records | p. 19 ✓ “Across all three performance variables, we find no significant differences between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition.” |
| quality_assurance | Quality assurance score | 0-100 scale | up | performance | rating | productivity_quality | worker | Evaluated by employer | p. 19 ✓ “Across all three performance variables, we find no significant differences between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition.” |
| customer_satisfaction | Customer satisfaction score | 0-100 scale | up | performance | rating | productivity_quality | worker | Customer feedback | p. 19 ✓ “Across all three performance variables, we find no significant differences between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition.” |
| voluntary_separation | Voluntary separation rate | indicator | neutral | labour_market |  | employment_hiring | worker | Company records | p. 18 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” |
| comprehensive_interview | Interview is comprehensive | indicator | up | performance | pass_rate | productivity_quality | worker | Algorithm classification of transcripts | p. 83 ✓ “In total, 42% of interviews conducted by the AI voice agent and 39% of interviews conducted by a human recruiter are classified in this way.” |
| topic_coverage | Percentage of topics covered | percentage | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | worker | Algorithm classification of transcripts | p. 23 ✓ “Figure 2 provides the distributions of the variables separately for both treatments.” |
| topic_order | Correlation actual with guideline topic order | Kendall's tau | up | performance | other | productivity_quality | worker | Algorithm classification of transcripts | p. 23 ✓ “Figure 2 provides the distributions of the variables separately for both treatments.” |
| question_similarity | Similarity actual with guideline questions | cosine similarity | up | performance | other | productivity_quality | worker | Algorithm classification of transcripts | p. 23 ✓ “Figure 2 provides the distributions of the variables separately for both treatments.” |
| question_distance | Distance between average and actual recruiter question | score | down | performance | dispersion | performance_dispersion | worker | Algorithm classification of transcripts | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer (see Appendix Table B.8 for details).” |
| follow_up_rate | Likelihood that interviewer next move is follow-up question | indicator | neutral | behaviour |  | other | worker | Algorithm classification of transcripts | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question” |
| info_elicited | Unique information elements elicited | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | worker | Algorithm classification of transcripts | p. 27 ✓ “Panel C of Figure 3 connects interviewer behavior to the information collected through the interview.” |
| num_exchanges | Number of exchanges interviewer-applicant | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | worker | Algorithm classification of transcripts | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| vocab_richness | Vocabulary richness score | score | up | performance | rating | productivity_quality | worker | Algorithm classification of transcripts | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| syntactic_complexity | Syntactic complexity score | score | up | performance | rating | productivity_quality | worker | Algorithm classification of transcripts | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| discourse_markers | Discourse marker frequency | frequency per minute | neutral | behaviour |  | other | worker | Algorithm classification of transcripts | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| style_match | Linguistic style match index | score | up | performance | other | productivity_quality | worker | Algorithm classification of transcripts | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| filler_words | Filler word frequency | frequency per minute | down | performance | error_count | productivity_quality | worker | Algorithm classification of transcripts | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| applicant_questions | Number of questions by applicant | count | neutral | behaviour |  | other | worker | Algorithm classification of transcripts | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| backchannel_cues | Backchannel cue frequency | frequency per minute | neutral | behaviour |  | other | worker | Algorithm classification of transcripts | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| interview_score | Interview score | 1 to 3 scale | up | performance | rating | productivity_quality | worker | Assessed by human recruiter | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference” |
| justification_sentiment | Sentiment of interview justification | indicator for positive sentiment | up | subjective |  | secondary_outcome | worker | Algorithm classification of recruiter text | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” |
| offer_accepted | Applicant acceptance of job offer | indicator | up | labour_market |  | employment_hiring | worker | Company records | p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%.” |
| nps | Net promoter score | 1 to 10 scale | up | subjective |  | secondary_outcome | worker | Self-report survey | p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” |
| perceived_knowledge | Perceived recruiter quality (knowledgeable) | scale | up | subjective |  | secondary_outcome | worker | Self-report survey | p. 35 ✓ “In particular, there were no significant differences in how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm” |
| perceived_time_valued | Perceived recruiter quality (time valued) | scale | up | subjective |  | secondary_outcome | worker | Self-report survey | p. 35 ✓ “and in the extent to which applicants felt their time was valued by the recruiter (p = 0.24, t-test).” |
| perceived_relevance | Perceived recruiter quality (relevant questions) | scale | up | subjective |  | secondary_outcome | worker | Self-report survey | p. 35 ✓ “The only notable difference is in the perceived relevance of the interview questions, with applicants rating the AI voice agent as asking slightly more relevant questions” |
| perceived_stress | Perceived interview quality (stressful) | scale | down | subjective |  | secondary_outcome | worker | Self-report survey | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful and more comfortable” |
| perceived_comfort | Perceived interview quality (comfortable) | scale | up | subjective |  | secondary_outcome | worker | Self-report survey | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful and more comfortable” |
| perceived_naturalness | Perceived interview quality (natural) | scale | up | subjective |  | secondary_outcome | worker | Self-report survey | p. 35 ✓ “applicants rate the interview experience with the AI voice agent as significantly less natural” |
| perceived_fairness | Perceived interview quality (fair) | scale | up | subjective |  | secondary_outcome | worker | Self-report survey | p. 35 ✓ “When asked to rate the fairness of their interview, applicants rate it similarly across both treatments” |
| feedback_flow | Perceived interview quality (follow-up flow and feedback) | scale | up | subjective |  | secondary_outcome | worker | Self-report survey | p. 35 ✓ “When asked about the follow-up flow and the frequency of feedback, the applicants in both treatments rate their experience similarly” |
| open_feedback_positive | Open-ended feedback positive sentiment | indicator | up | subjective |  | secondary_outcome | worker | Algorithm classification of text | p. 37 ✓ “the likelihood that applicants express a positive sentiment is higher in the 23The analysis was conducted on” |
| language_score | Language test score | 1 to 6 scale | up | performance | rating | productivity_quality | worker | Standardized test | p. 38 ✓ “We regress on test scores a dummy that is equal to one if the applicant has chosen the respective interviewer and zero if the applicant got assigned the interviewer.” |
| analytical_score | Analytical test score | 0 to 100 score | up | performance | rating | productivity_quality | worker | Standardized test | p. 38 ✓ “We regress on test scores a dummy that is equal to one if the applicant has chosen the respective interviewer and zero if the applicant got assigned the interviewer.” |
| recruiter_offer_rate | Average job offer rate | percentage | neutral | behaviour |  | employment_hiring | worker | Company records | p. 88 ✓ “Hence, the negative association of the number of applications with offer rates is less pronounced in the AI Interviewer condition relative to the Human Interviewer condition.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T1 | T1 vs C | job_offer | full sample |  | ai_vs_no_ai |  | Figure 1, Table B.5 | In Recruitment Process, AI Interviewer versus Human Interviewer on Received job offer, for full sample | p. 16 ✓ “Figure 1 displays the treatment effects in the unconditional sample.” |
| est_2 | T1 | T1 vs C | started_job | full sample |  | ai_vs_no_ai |  | Figure 1, Table B.5 | In Recruitment Process, AI Interviewer versus Human Interviewer on Started job, for full sample | p. 16 ✓ “Figure 1 displays the treatment effects in the unconditional sample.” |
| est_3 | T1 | T1 vs C | retention | full sample | 1 month | ai_vs_no_ai |  | Figure 1, Table B.5 | In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for full sample, at 1 month | p. 16 ✓ “Figure 1 displays the treatment effects in the unconditional sample.” |
| est_4 | T1 | T1 vs C | retention | full sample | 2 months | ai_vs_no_ai |  | Figure 1, Table B.5 | In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for full sample, at 2 months | p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months” |
| est_5 | T1 | T1 vs C | retention | full sample | 3 months | ai_vs_no_ai |  | Figure 1, Table B.5 | In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for full sample, at 3 months | p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months, 18% higher after three months” |
| est_6 | T1 | T1 vs C | retention | full sample | 4 months | ai_vs_no_ai |  | Figure 1, Table B.5 | In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for full sample, at 4 months | p. 17 ✓ “The positive effect persists over longer horizons (Panels D–F): the likelihood that applicants are still employed is 19% higher after two months, 18% higher after three months, and 19% higher after four months” |
| est_7 | T1 | T1 vs C | started_job | accepted offer |  | ai_vs_no_ai |  | Figure A.3, Table B.6 | In Recruitment Process, AI Interviewer versus Human Interviewer on Started job, for accepted offer | p. 17 ✓ “We next repeat the analysis among applicants who accepted a job offer (see Appendix Figure A.3 for a graphical presentation).” |
| est_8 | T1 | T1 vs C | retention | accepted offer | 1 month | ai_vs_no_ai |  | Figure A.3, Table B.6 | In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for accepted offer, at 1 month | p. 17 ✓ “We next repeat the analysis among applicants who accepted a job offer (see Appendix Figure A.3 for a graphical presentation).” |
| est_9 | T1 | T1 vs C | retention | accepted offer | 2 months | ai_vs_no_ai |  | Figure A.3, Table B.6 | In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for accepted offer, at 2 months | p. 17 ✓ “We next repeat the analysis among applicants who accepted a job offer (see Appendix Figure A.3 for a graphical presentation).” |
| est_10 | T1 | T1 vs C | retention | accepted offer | 3 months | ai_vs_no_ai |  | Figure A.3, Table B.6 | In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for accepted offer, at 3 months | p. 17 ✓ “We next repeat the analysis among applicants who accepted a job offer (see Appendix Figure A.3 for a graphical presentation).” |
| est_11 | T1 | T1 vs C | retention | accepted offer | 4 months | ai_vs_no_ai |  | Figure A.3, Table B.6 | In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for accepted offer, at 4 months | p. 17 ✓ “We next repeat the analysis among applicants who accepted a job offer (see Appendix Figure A.3 for a graphical presentation).” |
| est_12 | T1 | T1 vs C | handle_time | full sample |  | ai_vs_no_ai |  | Table 1 | In Recruitment Process, AI Interviewer versus Human Interviewer on Average handle time, for full sample | p. 19 ✓ “Across all three performance variables, we find no significant differences between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition.” |
| est_13 | T1 | T1 vs C | quality_assurance | full sample |  | ai_vs_no_ai |  | Table 1 | In Recruitment Process, AI Interviewer versus Human Interviewer on Quality assurance score, for full sample | p. 19 ✓ “Across all three performance variables, we find no significant differences between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition.” |
| est_14 | T1 | T1 vs C | customer_satisfaction | full sample |  | ai_vs_no_ai |  | Table 1 | In Recruitment Process, AI Interviewer versus Human Interviewer on Customer satisfaction score, for full sample | p. 19 ✓ “Across all three performance variables, we find no significant differences between workers hired in the AI Interviewer condition and those hired in the Human Interviewer condition.” |
| est_15 | T1 | T1 vs C | voluntary_separation | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Voluntary separation rate, for full sample | p. 18 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition.” |
| est_16 | T1 | T1 vs C | comprehensive_interview | full sample |  | ai_vs_no_ai |  | Table B.17, Figure A.7 | In Recruitment Process, AI Interviewer versus Human Interviewer on Interview is comprehensive, for full sample | p. 83 ✓ “In total, 42% of interviews conducted by the AI voice agent and 39% of interviews conducted by a human recruiter are classified in this way.” |
| est_17 | T1 | T1 vs C | topic_coverage | full sample |  | ai_vs_no_ai |  | Figure 2 | In Recruitment Process, AI Interviewer versus Human Interviewer on Percentage of topics covered, for full sample | p. 23 ✓ “Figure 2 provides the distributions of the variables separately for both treatments.” |
| est_18 | T1 | T1 vs C | topic_order | full sample |  | ai_vs_no_ai |  | Figure 2 | In Recruitment Process, AI Interviewer versus Human Interviewer on Correlation actual with guideline topic order, for full sample | p. 23 ✓ “Figure 2 provides the distributions of the variables separately for both treatments.” |
| est_19 | T1 | T1 vs C | question_similarity | full sample |  | ai_vs_no_ai |  | Figure 2 | In Recruitment Process, AI Interviewer versus Human Interviewer on Similarity actual with guideline questions, for full sample | p. 23 ✓ “Figure 2 provides the distributions of the variables separately for both treatments.” |
| est_20 | T1 | T1 vs C | question_distance | full sample |  | ai_vs_no_ai |  | Table B.8 | In Recruitment Process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for full sample | p. 24 ✓ “Across nearly all topics, we find that the distance is significantly lower for the AI Interviewer than for the Human Interviewer (see Appendix Table B.8 for details).” |
| est_21 | T1 | T1 vs C | follow_up_rate | no specificity deficit |  | ai_vs_no_ai |  | Figure 3 | In Recruitment Process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for no specificity deficit | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question” |
| est_22 | T1 | T1 vs C | follow_up_rate | specificity deficit |  | ai_vs_no_ai |  | Figure 3 | In Recruitment Process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for specificity deficit | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question” |
| est_23 | T1 | T1 vs C | follow_up_rate | no substantive deficit |  | ai_vs_no_ai |  | Figure 3 | In Recruitment Process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for no substantive deficit | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question” |
| est_24 | T1 | T1 vs C | follow_up_rate | substantive deficit |  | ai_vs_no_ai |  | Figure 3 | In Recruitment Process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for substantive deficit | p. 27 ✓ “In Panels A and B of Figure 3, we compare, across treatments, the likelihood that an interviewer poses an Adaptive follow-up question” |
| est_25 | T1 | T1 vs C | info_elicited | topic-opening questions only |  | ai_vs_no_ai |  | Figure 3, Figure A.5 | In Recruitment Process, AI Interviewer versus Human Interviewer on Unique information elements elicited, for topic-opening questions only | p. 27 ✓ “Panel C of Figure 3 connects interviewer behavior to the information collected through the interview.” |
| est_26 | T1 | T1 vs C | info_elicited | topic-opening and follow-up questions |  | ai_vs_no_ai |  | Figure 3, Figure A.5 | In Recruitment Process, AI Interviewer versus Human Interviewer on Unique information elements elicited, for topic-opening and follow-up questions | p. 27 ✓ “Panel C of Figure 3 connects interviewer behavior to the information collected through the interview.” |
| est_27 | T1 | T1 vs C | num_exchanges | full sample |  | ai_vs_no_ai |  | Figure 4 | In Recruitment Process, AI Interviewer versus Human Interviewer on Number of exchanges interviewer-applicant, for full sample | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| est_28 | T1 | T1 vs C | vocab_richness | full sample |  | ai_vs_no_ai |  | Figure 4 | In Recruitment Process, AI Interviewer versus Human Interviewer on Vocabulary richness score, for full sample | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| est_29 | T1 | T1 vs C | syntactic_complexity | full sample |  | ai_vs_no_ai |  | Figure 4 | In Recruitment Process, AI Interviewer versus Human Interviewer on Syntactic complexity score, for full sample | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| est_30 | T1 | T1 vs C | discourse_markers | full sample |  | ai_vs_no_ai |  | Figure 4 | In Recruitment Process, AI Interviewer versus Human Interviewer on Discourse marker frequency, for full sample | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| est_31 | T1 | T1 vs C | style_match | full sample |  | ai_vs_no_ai |  | Figure 4 | In Recruitment Process, AI Interviewer versus Human Interviewer on Linguistic style match index, for full sample | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| est_32 | T1 | T1 vs C | filler_words | full sample |  | ai_vs_no_ai |  | Figure 4 | In Recruitment Process, AI Interviewer versus Human Interviewer on Filler word frequency, for full sample | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| est_33 | T1 | T1 vs C | applicant_questions | full sample |  | ai_vs_no_ai |  | Figure 4 | In Recruitment Process, AI Interviewer versus Human Interviewer on Number of questions by applicant, for full sample | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| est_34 | T1 | T1 vs C | backchannel_cues | full sample |  | ai_vs_no_ai |  | Figure 4 | In Recruitment Process, AI Interviewer versus Human Interviewer on Backchannel cue frequency, for full sample | p. 29 ✓ “As shown in Panel B of Figure 4, the average scores differ significantly for six of the eight features” |
| est_35 | T1 | T1 vs C | interview_score | full sample |  | ai_vs_no_ai |  | Figure A.8 | In Recruitment Process, AI Interviewer versus Human Interviewer on Interview score, for full sample | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference” |
| est_36 | T1 | T1 vs C | justification_sentiment | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Sentiment of interview justification, for full sample | p. 31 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition.” |
| est_37 | T1 | T1 vs C | offer_accepted | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Applicant acceptance of job offer, for full sample | p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%.” |
| est_38 | T1 | T1 vs C | nps | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Net promoter score, for full sample | p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” |
| est_39 | T1 | T1 vs C | perceived_knowledge | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived recruiter quality (knowledgeable), for full sample | p. 35 ✓ “In particular, there were no significant differences in how knowledgeable applicants thought the recruiter was when giving information and answering questions about the firm” |
| est_40 | T1 | T1 vs C | perceived_relevance | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived recruiter quality (relevant questions), for full sample | p. 35 ✓ “The only notable difference is in the perceived relevance of the interview questions, with applicants rating the AI voice agent as asking slightly more relevant questions” |
| est_41 | T1 | T1 vs C | perceived_time_valued | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived recruiter quality (time valued), for full sample | p. 35 ✓ “and in the extent to which applicants felt their time was valued by the recruiter (p = 0.24, t-test).” |
| est_42 | T1 | T1 vs C | perceived_stress | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived interview quality (stressful), for full sample | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful and more comfortable” |
| est_43 | T1 | T1 vs C | perceived_comfort | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived interview quality (comfortable), for full sample | p. 35 ✓ “applicants rate interviews conducted with the AI voice agent as slightly less stressful and more comfortable” |
| est_44 | T1 | T1 vs C | perceived_naturalness | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived interview quality (natural), for full sample | p. 35 ✓ “applicants rate the interview experience with the AI voice agent as significantly less natural” |
| est_45 | T1 | T1 vs C | perceived_fairness | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived interview quality (fair), for full sample | p. 35 ✓ “When asked to rate the fairness of their interview, applicants rate it similarly across both treatments” |
| est_46 | T1 | T1 vs C | feedback_flow | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived interview quality (follow-up flow and feedback), for full sample | p. 35 ✓ “When asked about the follow-up flow and the frequency of feedback, the applicants in both treatments rate their experience similarly” |
| est_47 | T1 | T1 vs C | open_feedback_positive | full sample |  | ai_vs_no_ai |  |  | In Recruitment Process, AI Interviewer versus Human Interviewer on Open-ended feedback positive sentiment, for full sample | p. 37 ✓ “the likelihood that applicants express a positive sentiment is higher in the 23The analysis was conducted on” |
| est_48 | T1 | T1 vs C | job_offer | by interview score |  | interaction |  | Table 2, Table B.10, Table B.11 | In Recruitment Process, AI Interviewer versus Human Interviewer on Received job offer, for by interview score | p. 31 ✓ “In Table 2, we regress the recruiters’ decisions about whether to extend a job offer to an applicant on interview, analytical, and language scores.” |
| est_49 | T1 | T1 vs C | job_offer | by language test score |  | interaction |  | Table 2, Table B.10, Table B.11 | In Recruitment Process, AI Interviewer versus Human Interviewer on Received job offer, for by language test score | p. 31 ✓ “In Table 2, we regress the recruiters’ decisions about whether to extend a job offer to an applicant on interview, analytical, and language scores.” |
| est_50 | T1 | T1 vs C | job_offer | by analytical test score |  | interaction |  | Table 2, Table B.10, Table B.11 | In Recruitment Process, AI Interviewer versus Human Interviewer on Received job offer, for by analytical test score | p. 31 ✓ “In Table 2, we regress the recruiters’ decisions about whether to extend a job offer to an applicant on interview, analytical, and language scores.” |
| est_51 | T1 | T2 vs T1 | language_score | choosing versus assigned AI |  | association |  | Table B.16 | In Recruitment Process, Choice of Interviewer versus AI Interviewer on Language test score, for choosing versus assigned AI | p. 38 ✓ “We regress on test scores a dummy that is equal to one if the applicant has chosen the respective interviewer and zero if the applicant got assigned the interviewer.” |
| est_52 | T1 | T2 vs T1 | analytical_score | choosing versus assigned AI |  | association |  | Table B.16 | In Recruitment Process, Choice of Interviewer versus AI Interviewer on Analytical test score, for choosing versus assigned AI | p. 38 ✓ “We regress on test scores a dummy that is equal to one if the applicant has chosen the respective interviewer and zero if the applicant got assigned the interviewer.” |
| est_53 | T1 | T2 vs C | language_score | choosing versus assigned human |  | association |  | Table B.16 | In Recruitment Process, Choice of Interviewer versus Human Interviewer on Language test score, for choosing versus assigned human | p. 38 ✓ “We regress on test scores a dummy that is equal to one if the applicant has chosen the respective interviewer and zero if the applicant got assigned the interviewer.” |
| est_54 | T1 | T2 vs C | analytical_score | choosing versus assigned human |  | association |  | Table B.16 | In Recruitment Process, Choice of Interviewer versus Human Interviewer on Analytical test score, for choosing versus assigned human | p. 38 ✓ “We regress on test scores a dummy that is equal to one if the applicant has chosen the respective interviewer and zero if the applicant got assigned the interviewer.” |
| est_55 | T1 | T1 vs C | recruiter_offer_rate | by number of applications assigned |  | interaction |  | Table E.1 | In Recruitment Process, AI Interviewer versus Human Interviewer on Average job offer rate, for by number of applications assigned | p. 88 ✓ “Hence, the negative association of the number of applications with offer rates is less pronounced in the AI Interviewer condition relative to the Human Interviewer condition.” |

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

*Notes:* The table shows OLS estimates of differences in worker job performance by treatment condition. AI interviewer is an indicator equal to one if the interview leading to the hiring of the worker was AI-led, and zero if it was human-led. The dependent variable in columns (1)-(2) denotes the time (in minutes) a worker spent handling a customer service request, averaged across a month among all requests handled by the worker. The dependent variable in (3)-(4) is a monthly quality assurance score (from 0 to 100) by the employer about the worker, where higher scores indicate better performance by the worker. The dependent variable in (5)-(6) is satisfaction reported by customers for requests handled by a worker (from 0 to 100), averaged across a month. Observations for this regression are at the worker-month level, and all standard errors are clustered at the worker level. Significance levels: * p <0.1, ** p <0.05, ***p <0.01.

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

| Client firm sector (n = 41) | Percentage (%) |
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

*Notes:* The table shows OLS estimates analyzing the treatment effect of receiving an AI voice agent instead of a human recruiter in an interview on several recruitment outcome variables. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are either clustered at the applicant level (“App.“ in row “Clustering”) or recruiter level (“Rec”). Significance levels: *p<0.1, **p<0.05, ***p<0.01.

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

*Notes:* The table shows OLS estimates analyzing the treatment effect of receiving an AI voice agent instead of a human recruiter in an interview on several recruitment outcome variables. The sample is restricted to those applicants who accepted a job offer. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are either clustered at the applicant level (“App.“ in row “Clustering”) or recruiter level (“Rec”). Significance levels: *p<0.1, **p<0.05, ***p<0.01.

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

*Notes:* The table shows OLS estimates analyzing the predictive power of interview variables on job offer decisions in the Human Interviewer condition. The dependent variable is an indicator equal to one if an application leads to a job offer, and zero otherwise. “Interview score by recruiter” is the 1,2,3 score that recruiters assign to applicants’ interview performance, with higher values indicating higher performance. “Sentiment of interview text assessment by recruiter” is a 1, 0, -1 coded variable indicating whether the sentiment of the text with which recruiters describe applicants’ interview performance is positive, neutral or negative, respectively. In columns (2) and (4), we additionally include control variables, fixed effects, and applicants’ test scores in the standardized language and analytical test. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p <0.1, ** p <0.05, ***p <0.01.

### Table B.8 (p. 61) — Treatment differences in the distance between average and actual recruiter question

Cells found on the page: 60/60 (table_cells).

| Topic (1) | % of interviews covered (2) | AI Interviewer distance score (3) | Human Interviewer distance score (4) | H0: (2) = (3) p-value |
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

| Dependent variable: Choice of Interviewer (AI = 1) | (1) | (2) |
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

| Dependent variable: Interview is comprehensive | (1) | (2) |
|---|---|---|
| Direct AI Interview | 0.0299*** | 0.0482*** |
| Direct AI Interview (SE) | (0.0116) | (0.0099) |
| Mean DV in Human Interviewer | 0.3879 | 0.3880 |
| Controls and fixed effects | – | Yes |
| Observations | 29,221 | 28,785 |
| R2 | 0.0002 | 0.2086 |

*Notes:* The table shows OLS estimates analyzing treatment differences between receiving an AI voice agent instead of a human recruiter in an interview on the type of interview. The dependent variable is an indicator variable equal to one if the interview is classified as Comprehensive interview and zero otherwise. Comprehensive interview means it opens and closes organically and covers at least eight canonical topics. Controls include an applicant’s gender, source of application, pre-treatment engagement score, and whether they have applied before to any of the firm’s job postings. Fixed effects include week, recruiter, application site, and job posting fixed effects. An observation is an application. Standard errors in parentheses are clustered at the applicant level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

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

*Notes:* The table shows OLS estimates. The dependent variable is a recruiter’s job offer rate (0-1), i.e., the sum of offers a recruiter gave to applicants during the experiment divided by the total sum of applications evaluated by the recruiter. “Number of applications assigned to recruiter” is the total number of applications a recruiter received per treatment as part of the experiment. In column (1), we pool both AI interviewer and Human interviewer conditions. In column (2), we add an indicator variable indicating treatment status. An observation is a recruiter-treatment unit. Standard errors in parentheses are clustered at the recruiter level. Significance levels: * p < 0.1, ** p < 0.05, *** p < 0.01.

### Figure 1 (p. 19) — Treatment effect on key recruiting outcomes in the unconditional sample

Bar charts displaying the fraction of applicants receiving an offer, starting a job, and meeting 30, 60, 90, and 120 days retention, for AI and Human Interviewer conditions.

| label | value |
|---|---|
| Panel A: Offers made | p < 0.001 |
| Panel B: Job started | p < 0.001 |
| Panel C: 30−day retention met | p < 0.001 |
| Panel D: 60−day retention met | p < 0.001 |
| Panel E: 90−day retention met | p < 0.001 |
| Panel F: 120−day retention met | p < 0.001 |

Numbers found on the page: 6/6.

### Figure 2 (p. 24) — Recruiter behavior with respect to standardization

Histograms displaying the distribution of recruiter variables: topic coverage, following topic order, and following guideline questions for Human and AI conditions.

### Figure 3 (p. 27) — Recruiter behavior with respect to adaptiveness

Bar charts comparing the likelihood of interviewer follow-up questions to responses with and without specificity/substantive deficits, and the mean number of unique information elements elicited per interview across AI and Human Interviewer conditions.

| label | value |
|---|---|
| Panel A: Interviewer response to applicant specificity deficit (No specificity deficit) | p < 0.001 |
| Panel A: Interviewer response to applicant specificity deficit (Specificity deficit) | p < 0.001 |
| Panel B: Interviewer response to applicant substantive deficit (No substantive deficit) | p < 0.001 |
| Panel B: Interviewer response to applicant substantive deficit (Substantive deficit) | p = 0.692 |
| Panel C: Applicant information collected from interviewer questions (Topic-opening question only) | p < 0.001 |
| Panel C: Applicant information collected from interviewer questions (Topic-opening and follow-up questions) | p < 0.001 |

Numbers found on the page: 6/6.

### Figure 4 (p. 32) — Transcript communication signals analysis

Panel A displays regression coefficients predicting job offers. Panel B uses box plots to denote treatment differences in the same standard communication signals, annotated with stars for significance.

| label | value |
|---|---|
| Number of exchanges interviewer−applicant | *** |
| Vocabulary richness score | *** |
| Syntactic complexity score | *** |
| Discourse marker frequency | *** |
| Linguistic style match Index | *** |
| Filler word frequency | *** |
| Number of questions by applicant | ns. |
| Backchannel cue frequency | *** |

Numbers found on the page: 0/0.

### Figure A.1 (p. 47) — Recruitment process

Flowchart representing the recruitment process stages from Profile creation to Employee onboarding.

### Figure A.2 (p. 47) — Distribution of applications by recruitment center location

Bar chart showing the number of applications across regional recruitment centers.

### Figure A.3 (p. 48) — Treatment effect on key recruiting outcomes in the conditional sample

Bar charts displaying the fraction of applicants completing specific recruiting outcomes (conditional on accepting an offer) for AI vs Human Interviewer.

| label | value |
|---|---|
| Panel B: Job started (sample: offer accepted) | p = 0.0033 |
| Panel C: 30−day retention met (sample: offer accepted) | p = 0.025 |
| Panel D: 60−day retention met (sample: offer accepted) | p = 0.034 |
| Panel E: 90−day retention met (sample: offer accepted) | p = 0.057 |
| Panel F: 120−day retention met (sample: offer accepted) | p = 0.05 |

Numbers found on the page: 5/5.

### Figure A.4 (p. 49) — Distribution of interviewers’ language averaged per interviewer across interviews

Scatter and box plots of interviewer-level averages for topic coverage, topic order correlation, and guideline questions similarity.

### Figure A.5 (p. 50) — The distribution of hiring-relevant information pieces per treatment and question type

Histograms showing the number of unique information elements elicited per interview across treatments and types of questions.

### Figure A.6 (p. 51) — Distribution of follow-up question rates averaged per interviewer across interviews

Scatter and box plots showing mean rate of follow-up questions by human recruiters for various deficit conditions compared to AI.

### Figure A.7 (p. 52) — Transcript variables per treatment

Bar chart mapping the distribution of interview types for Human and AI conditions in percent.

| label | value |
|---|---|
| Others (Human) | 11% |
| Others (AI) | 1% |
| Midway Screen-Out (Human) | 10% |
| Midway Screen-Out (AI) | 1% |
| Late Screen-Out (Human) | 3% |
| Late Screen-Out (AI) | 2% |
| Early Screen-Out (Human) | 12% |
| Early Screen-Out (AI) | 4% |
| AI Aversion (Human) | 0% |
| AI Aversion (AI) | 5% |
| AI System Failure (Human) | 0% |
| AI System Failure (AI) | 7% |
| Telephony Failure (Human) | 10% |
| Telephony Failure (AI) | 11% |
| Disengaged Interaction (Human) | 7% |
| Disengaged Interaction (AI) | 12% |
| Candidate Unavailability (Human) | 9% |
| Candidate Unavailability (AI) | 14% |
| Comprehensive Interview (Human) | 39% |
| Comprehensive Interview (AI) | 42% |

Numbers found on the page: 20/20.

### Figure A.8 (p. 52) — Distribution of interview scores across treatments

Stacked bar charts mapping fractions of interview scores across conditions.

| label | value |
|---|---|
| Panel A: Full sample (Human) Score 1 | 43% |
| Panel A: Full sample (Human) Score 2 | 43% |
| Panel A: Full sample (Human) Score 3 | 14% |
| Panel A: Full sample (AI) Score 1 | 22% |
| Panel A: Full sample (AI) Score 2 | 64% |
| Panel A: Full sample (AI) Score 3 | 14% |
| Panel B: Walk-in Mode (Human) Score 1 | 28% |
| Panel B: Walk-in Mode (Human) Score 2 | 54% |
| Panel B: Walk-in Mode (Human) Score 3 | 18% |
| Panel B: Walk-in Mode (AI) Score 1 | 15% |
| Panel B: Walk-in Mode (AI) Score 2 | 68% |
| Panel B: Walk-in Mode (AI) Score 3 | 17% |
| Panel C: Remote Mode (Human) Score 1 | 71% |
| Panel C: Remote Mode (Human) Score 2 | 23% |
| Panel C: Remote Mode (Human) Score 3 | 6% |
| Panel C: Remote Mode (AI) Score 1 | 30% |
| Panel C: Remote Mode (AI) Score 2 | 60% |
| Panel C: Remote Mode (AI) Score 3 | 10% |

Numbers found on the page: 18/18.

### Figure A.9 (p. 53) — Average offer rate of recruiters across treatments

Scatter plots of recruiters’ average offer rate on AI vs Human interviews for Walk-in and Remote modes.

### Figure A.10 (p. 54) — Choices of interviewer in the Choice of interviewer condition over time

Stacked area charts tracking the percentage breakdown of choices (AI vs. Human) over 14 weeks for both Walk-in and Remote modes.

| label | value |
|---|---|
| Panel A: Walk-in Mode Chosen AI Interview Week 1 | 52% |
| Panel A: Walk-in Mode Chosen Human Interview Week 1 | 48% |
| Panel A: Walk-in Mode Chosen AI Interview Week 2 | 65% |
| Panel A: Walk-in Mode Chosen Human Interview Week 2 | 35% |
| Panel A: Walk-in Mode Chosen AI Interview Week 3 | 58% |
| Panel A: Walk-in Mode Chosen Human Interview Week 3 | 42% |
| Panel A: Walk-in Mode Chosen AI Interview Week 4 | 58% |
| Panel A: Walk-in Mode Chosen Human Interview Week 4 | 42% |
| Panel A: Walk-in Mode Chosen AI Interview Week 5 | 71% |
| Panel A: Walk-in Mode Chosen Human Interview Week 5 | 29% |
| Panel A: Walk-in Mode Chosen AI Interview Week 6 | 61% |
| Panel A: Walk-in Mode Chosen Human Interview Week 6 | 39% |
| Panel A: Walk-in Mode Chosen AI Interview Week 7 | 78% |
| Panel A: Walk-in Mode Chosen Human Interview Week 7 | 22% |
| Panel A: Walk-in Mode Chosen AI Interview Week 8 | 73% |
| Panel A: Walk-in Mode Chosen Human Interview Week 8 | 27% |
| Panel A: Walk-in Mode Chosen AI Interview Week 9 | 74% |
| Panel A: Walk-in Mode Chosen Human Interview Week 9 | 26% |
| Panel A: Walk-in Mode Chosen AI Interview Week 10 | 76% |
| Panel A: Walk-in Mode Chosen Human Interview Week 10 | 24% |
| Panel A: Walk-in Mode Chosen AI Interview Week 11 | 75% |
| Panel A: Walk-in Mode Chosen Human Interview Week 11 | 25% |
| Panel A: Walk-in Mode Chosen AI Interview Week 12 | 72% |
| Panel A: Walk-in Mode Chosen Human Interview Week 12 | 28% |
| Panel A: Walk-in Mode Chosen AI Interview Week 13 | 72% |
| Panel A: Walk-in Mode Chosen Human Interview Week 13 | 28% |
| Panel A: Walk-in Mode Chosen AI Interview Week 14 | 60% |
| Panel A: Walk-in Mode Chosen Human Interview Week 14 | 40% |
| Panel B: Remote Mode Chosen AI Interview Week 1 | 82% |
| Panel B: Remote Mode Chosen Human Interview Week 1 | 18% |
| Panel B: Remote Mode Chosen AI Interview Week 2 | 85% |
| Panel B: Remote Mode Chosen Human Interview Week 2 | 15% |
| Panel B: Remote Mode Chosen AI Interview Week 3 | 83% |
| Panel B: Remote Mode Chosen Human Interview Week 3 | 17% |
| Panel B: Remote Mode Chosen AI Interview Week 4 | 83% |
| Panel B: Remote Mode Chosen Human Interview Week 4 | 17% |
| Panel B: Remote Mode Chosen AI Interview Week 5 | 83% |
| Panel B: Remote Mode Chosen Human Interview Week 5 | 17% |
| Panel B: Remote Mode Chosen AI Interview Week 6 | 80% |
| Panel B: Remote Mode Chosen Human Interview Week 6 | 20% |
| Panel B: Remote Mode Chosen AI Interview Week 7 | 84% |
| Panel B: Remote Mode Chosen Human Interview Week 7 | 16% |
| Panel B: Remote Mode Chosen AI Interview Week 8 | 80% |
| Panel B: Remote Mode Chosen Human Interview Week 8 | 20% |
| Panel B: Remote Mode Chosen AI Interview Week 9 | 81% |
| Panel B: Remote Mode Chosen Human Interview Week 9 | 19% |
| Panel B: Remote Mode Chosen AI Interview Week 10 | 84% |
| Panel B: Remote Mode Chosen Human Interview Week 10 | 16% |
| Panel B: Remote Mode Chosen AI Interview Week 11 | 83% |
| Panel B: Remote Mode Chosen Human Interview Week 11 | 17% |
| Panel B: Remote Mode Chosen AI Interview Week 12 | 82% |
| Panel B: Remote Mode Chosen Human Interview Week 12 | 18% |
| Panel B: Remote Mode Chosen AI Interview Week 13 | 82% |
| Panel B: Remote Mode Chosen Human Interview Week 13 | 18% |
| Panel B: Remote Mode Chosen AI Interview Week 14 | 75% |
| Panel B: Remote Mode Chosen Human Interview Week 14 | 25% |

Numbers found on the page: 40/40.

### Figure A.11 (p. 55) — Distribution of standardized test scores depending on applicants’ choice of interviewer

Bar and density plots representing distributions of CEFR language scores and aggregated analytical scores.

### Numbers stated in the text

- p. 5 ✓ “We find that applicants in the Human Interviewer condition receive a job offer in 8.70% of cases, compared with 9.73% in the AI Interviewer condition – a 12% higher likelihood of receiving a job offer.” — Applicants' likelihood of receiving a job offer by condition.
- p. 5 ✓ “Among all applicants randomized into either treatment, applicants in the AI Interviewer condition also have an 18% higher likelihood of starting their job (p < 0.001) and an 18% higher likelihood of having an employment spell lasting at least 2PSG Global Solutions” — Applicants' likelihood of starting and retaining a job by condition.
- p. 6 ✓ “These positive effects persist at longer horizons: applicants are 19% more likely to be employed after two months, 18% after three months, and 19% after four months.” — Higher likelihood of continued employment in AI condition.
- p. 6 ✓ “Conditional on accepting an offer, applicants in the AI Interviewer condition have a 7% higher likelihood of starting their job (p = 0.003) and a 6% higher likelihood of still being employed after one month (p = 0.025)...” — Increase in starting a job and one-month retention for AI condition conditional on offer acceptance.
- p. 14 ✓ “Our full sample consists of 70,884 applications that the firm received from March 7 to June 7, 2025.” — Total count of applications received during the experiment window.
- p. 14 ✓ “In total, 17,621 applications are in the Walk-in mode and 53,263 in the Remote mode.” — Breakdown of applications by interview mode.
- p. 14 ✓ “In total, 40,103 applications (59.81%) were randomized into the AI Interviewer condition (10,421 in Walk-in, 29,682 in Remote), 13,557 applications (20.22%) were randomized into the Human Interviewer condition (3,478 in Walk-in, 10,079 in Remote), and 13,396 (19.98%) into the Choice of Interviewer condition (3,469 in Walk-in, 9,927 in Remote).” — Number of applications randomized into the three experimental conditions.
- p. 14 ✓ “In total, 6,319 applications received job offers, and 4,294 successfully started their job and passed the training so that we can match their applications with employee data.” — Total number of job offers and jobs started successfully across the entire experiment.
- p. 15 ✓ “In total, 58% of applicants learn about the job through digital job postings, 19% of applications are submitted through referrals, and the rest through other sources such as word of mouth.” — Distribution of application sources.
- p. 15 ✓ “Our sample of applications was assessed by a total of 131 recruiters. On average, each recruiter had 512 applicants assigned to them throughout the experiment (Median = 121, SD = 1,153).” — Total count and average assignment rates for evaluating recruiters.
- p. 16 ✓ “The likelihood of receiving a job offer is 8.70% in the Human Interviewer condition (1,179 out of 13,557 applicants) and 9.73% in the AI Interviewer condition (3,904 out of 40,103 applicants).” — Offer rates broken down by interviewer condition for the unconditional sample.
- p. 17 ✓ “In total, 8.14% of applicants in Human Interviewer accept a job offer (1,104), while this fraction is 8.99% in the AI Interviewer treatment (3,604).” — Fraction of all applicants who accept an offer in the two primary conditions.
- p. 17 ✓ “Among applicants who accepted an offer, 68.84% in Human Interviewer and 73.36% in AI Interviewer successfully start their job.” — Job start success percentages conditional on offer acceptance.
- p. 22 ✓ “Each increase in interview score is associated with a 25 percentage-point increase in offer likelihood. Conditional on test score performance and our other controls and fixed effects, the increase remains highly significant at 15 percentage points.” — The association between recruiter interview score and applicant job offer likelihood.
- p. 23 ✓ “Starting with Panels A and D, which display the percentage of topics covered , we find that an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference ( p < 0.001, two-sample t-test).” — Difference in topic coverage percentages between AI-led and human-led interviews.
- p. 23 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer (p < 0.001, two-sample t-test).” — Difference in topic order correlation between the two treatments.
- p. 27 ✓ “Among all interviewer question types from the AI voice agent, 76.53% are Topic-opening questions, and 22.95% are Adaptive follow-up questions. Among human interviewers, these shares are 62.35% and 34.03%, respectively.” — Share of topic-opening versus adaptive follow-up questions posed by AI and human interviewers.
- p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference ( p < 0.001, two-sample t-test).” — Difference in recruiter-assigned interview scores between treatments.
- p. 31 ✓ “Specifically, a one standard deviation increase in interview score is associated with an 8.9 percentage point higher likelihood of offer, keeping performance in language and analytical tests constant, controlling for baseline characteristics and including fixed effects.” — The increased likelihood of a job offer based on higher interview scores.
- p. 33 ✓ “In terms of aggregate offer behavior, we find that 69% of recruiters have a higher average offer rate when reviewing interviews conducted by the AI voice agent relative to reviewing human interviews, while 31% of recruiters have the reverse.” — Fraction of recruiters giving higher offer rates for AI-led interviews compared to human-led ones.
- p. 34 ✓ “In total, of the 6,319 job offers made, applicants accepted 5,854, implying a 92.64% acceptance rate.” — Total job offer acceptance rate across the entire experiment.
- p. 36 ✓ “In the Walk-in mode, out of the 3,469 applicants that were randomized into the Choice of Interviewer treatment, 3,420 (98.59%) made a choice between the human recruiter and the AI voice agent. Of those, 2,370 (69.30%) chose the AI voice agent as interviewer.” — Applicant selections of AI voice agent in the Walk-in mode.
- p. 36 ✓ “In the Remote mode, out of the 9,927 applicants that were randomized into the Choice of Interviewer treatment, 9,659 (97.30%) made a choice between the human interviewer and the AI voice agent.” — Applicant decision rates in the Choice of Interviewer treatment under Remote mode.

## c. The estimates mapped to the estimands

### est_1 — In Recruitment Process, AI Interviewer versus Human Interviewer on Received job offer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1 | main | Table B.5, panel Panel A, col Received job offer (1), row AI Interviewer | OLS without controls |  | 0.087 |  |  |  |  | 53660 | 0.0104*** | 0.0104 | regression_coefficient |  | 0.0028 |  |  |  |  | App. | p. 59 ✓ “AI Interviewer 0.0104∗∗∗ 0.0101” | p. 16 ✓ “We find that applicants in the Human Interviewer condition receive a job offer in 8.70% of cases, compared with 9.73% in the AI Interviewer condition - a 12% higher likelihood of receiving a job offer.” |
| est_1_2 | robustness | Table B.5, panel Panel A, col Received job offer (2), row AI Interviewer | OLS with controls and fixed effects |  | 0.087 |  |  |  |  | 52367 | 0.0101*** | 0.0101 | regression_coefficient |  | 0.0026 |  |  |  |  | App. | p. 59 ✓ “AI Interviewer 0.0104∗∗∗ 0.0101∗∗∗ 0.0101” |  |

*Why est_1_1 is the main estimate:* The unconditional estimate is presented as the main result in the text and figures, while controls are presented as robustness checks.

### est_2 — In Recruitment Process, AI Interviewer versus Human Interviewer on Started job, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_1 | main | Table B.5, panel Panel A, col Started job (4), row AI Interviewer | OLS without controls |  | 0.0565 |  |  |  |  | 53660 | 0.0106*** | 0.0106 | regression_coefficient |  | 0.0023 |  |  |  |  | App. | p. 59 ✓ “AI Interviewer 0.0104∗∗∗ 0.0101” | p. 16 ✓ “Among all applicants randomized into either treatment, applicants in the AI Interviewer condition also have an 18% higher likelihood of starting their job (p < 0.001)” |

*Why est_2_1 is the main estimate:* The unconditional estimate is presented as the main result in the text and figures.

### est_3 — In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for full sample, at 1 month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_1 | main | Table B.5, panel Panel A, col Employed after one month (7), row AI Interviewer | OLS without controls |  | 0.0498 |  |  |  |  | 53660 | 0.0091*** | 0.0091 | regression_coefficient |  | 0.0022 |  |  |  |  | App. | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081∗∗∗ 0.0081” |  |

*Why est_3_1 is the main estimate:* The unconditional estimate is presented as the main result in the text and figures.

### est_4 — In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for full sample, at 2 months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_1 | main | Table B.5, panel Panel B, col Employed after two months (1), row AI Interviewer | OLS without controls |  | 0.0463 |  |  |  |  | 53660 | 0.0087*** | 0.0087 | regression_coefficient |  | 0.0021 |  |  |  |  | App. | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081” | p. 17 ✓ “These positive effects persist at longer horizons: applicants are 19% more likely to be employed after two months” |

*Why est_4_1 is the main estimate:* The unconditional estimate is presented as the main result in the text and figures.

### est_5 — In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for full sample, at 3 months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1 | main | Table B.5, panel Panel B, col Employed after three months (4), row AI Interviewer | OLS without controls |  | 0.0442 |  |  |  |  | 53660 | 0.0081*** | 0.0081 | regression_coefficient |  | 0.0021 |  |  |  |  | App. | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081∗∗∗ 0.0081” |  |

*Why est_5_1 is the main estimate:* The unconditional estimate is presented as the main result in the text and figures.

### est_6 — In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for full sample, at 4 months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1 | main | Table B.5, panel Panel B, col Employed after four months (7), row AI Interviewer | OLS without controls |  | 0.0438 |  |  |  |  | 53660 | 0.0082*** | 0.0082 | regression_coefficient |  | 0.0021 |  |  |  |  | App. | p. 59 ✓ “AI Interviewer 0.0087∗∗∗ 0.0081” |  |

*Why est_6_1 is the main estimate:* The unconditional estimate is presented as the main result in the text and figures.

### est_7 — In Recruitment Process, AI Interviewer versus Human Interviewer on Started job, for accepted offer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1 | main | Table B.6, panel Panel A, col Started job (4), row AI Interviewer | OLS without controls |  | 0.6884 |  |  |  |  | 4708 | 0.0452*** | 0.0452 | regression_coefficient |  | 0.0158 |  |  |  |  | App. | p. 60 ✓ “AI Interviewer 0.0452∗∗∗ 0.0364” | p. 17 ✓ “Conditional on accepting an offer, applicants in the AI Interviewer condition have a 7% higher likelihood of starting their job (p = 0.003)” |

*Why est_7_1 is the main estimate:* The unconditional estimate is presented as the main result in the text and figures.

### est_8 — In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for accepted offer, at 1 month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_1 | main | Table B.6, panel Panel A, col Employed after one month (7), row AI Interviewer | OLS without controls |  | 0.606 |  |  |  |  | 4708 | 0.0372** | 0.0372 | regression_coefficient |  | 0.0167 |  |  |  |  | App. | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326” |  |

*Why est_8_1 is the main estimate:* The unconditional estimate is presented as the main result in the text and figures.

### est_9 — In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for accepted offer, at 2 months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_1 | main | Table B.6, panel Panel B, col Employed after two months (1), row AI Interviewer | OLS without controls |  | 0.5634 |  |  |  |  | 4708 | 0.0359** | 0.0359 | regression_coefficient |  | 0.017 |  |  |  |  | App. | p. 60 ✓ “AI Interviewer 0.0359∗∗ 0.0326∗ 0” |  |

*Why est_9_1 is the main estimate:* The unconditional estimate is presented as the main result in the text and figures.

### est_10 — In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for accepted offer, at 3 months

*No estimate mapped.*

### est_11 — In Recruitment Process, AI Interviewer versus Human Interviewer on Employed after period, for accepted offer, at 4 months

*No estimate mapped.*

### est_12 — In Recruitment Process, AI Interviewer versus Human Interviewer on Average handle time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_1 | main | Table 1, col Average handle time (minutes) (1), row AI Interviewer | OLS with Client FE |  | 23.992 |  |  |  |  | 7560 | 1.519 | 1.519 | regression_coefficient |  | 1.027 |  |  |  |  | worker | p. 22 ✓ “AI Interviewer 1.519 1.332 -0.293” |  |

*Why est_12_1 is the main estimate:* The first column in the main-text table.

### est_13 — In Recruitment Process, AI Interviewer versus Human Interviewer on Quality assurance score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_1 | main | Table 1, col Quality assurance (0-100) (3), row AI Interviewer | OLS with Client FE |  | 86.265 |  |  |  |  | 4512 | -0.293 | -0.293 | regression_coefficient |  | 0.535 |  |  |  |  | worker | p. 59 ✓ “AI Interviewer 0.0104” |  |

*Why est_13_1 is the main estimate:* The first column reporting this outcome in the main-text table.

### est_14 — In Recruitment Process, AI Interviewer versus Human Interviewer on Customer satisfaction score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_1 | main | Table 1, col Customer satisfaction (0-100) (5), row AI Interviewer | OLS with Client FE |  | 66.946 |  |  |  |  | 3877 | 1.618 | 1.618 | regression_coefficient |  | 0.99 |  |  |  |  | worker | p. 63 ✓ “AI Interviewer −0.038∗∗∗ −0.026” |  |

*Why est_14_1 is the main estimate:* The first column reporting this outcome in the main-text table.

### est_15 — In Recruitment Process, AI Interviewer versus Human Interviewer on Voluntary separation rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_1 | main | text | Difference in proportions of separation reasons |  | 58.25 |  |  | 58.81 |  |  |  |  | other |  |  |  |  | p = 0.95 |  |  | p. 18 ✓ “Among employees who left their jobs, 58.25% of those hired from the Human Interviewer condition separate voluntarily, compared with 58.81% of those hired from the AI Interviewer condition. ... (p = 0.95, two-sample proportion test).” |  |

*Why est_15_1 is the main estimate:* The only estimate of this outcome is reported in the text.

### est_16 — In Recruitment Process, AI Interviewer versus Human Interviewer on Interview is comprehensive, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_1 | main | Table B.17, col Interview is comprehensive (1), row Direct AI Interview | OLS without controls |  | 0.3879 |  |  |  |  | 29221 | 0.0299*** | 0.0299 | regression_coefficient |  | 0.0116 |  |  |  |  | App. | p. 69 ✓ “Direct AI Interview 0.0299∗∗∗ 0.0482∗∗∗ (0.0116” |  |

*Why est_16_1 is the main estimate:* The unconditional estimate reported in the first column.

### est_17 — In Recruitment Process, AI Interviewer versus Human Interviewer on Percentage of topics covered, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_1 | main | text | Two-sample t-test |  | 38 |  |  | 45 |  |  |  |  | mean_difference |  |  |  |  | p < 0.001 |  |  | p. 23 ✓ “an average AI-led interview covers 45% of all possible topics, while the average human-led interview covers 38%, a significant difference ( p < 0.001, two-sample t-test).” |  |

*Why est_17_1 is the main estimate:* The only numeric estimate is reported in the text.

### est_18 — In Recruitment Process, AI Interviewer versus Human Interviewer on Correlation actual with guideline topic order, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_1 | main | text | Two-sample t-test |  | 0.33 |  |  | 0.53 |  |  |  |  | mean_difference |  |  |  |  | p < 0.001 |  |  | p. 23 ✓ “While the correlation between actual and guideline order is τ = 0.53 in AI Interviewer, it is τ = 0.33 in Human Interviewer (p < 0.001, two-sample t-test).” |  |

*Why est_18_1 is the main estimate:* The only numeric estimate is reported in the text.

### est_19 — In Recruitment Process, AI Interviewer versus Human Interviewer on Similarity actual with guideline questions, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19_1 | main | text | Two-sample t-test |  | 0.43 |  |  | 0.59 |  |  |  |  | mean_difference |  |  |  |  | p < 0.001 |  |  | p. 23 ✓ “The average similarity per interview is 0.59 in AI Interviewer and 0.43 in Human Interviewer, again a significant difference (p < 0.001, two-sample t-test).” |  |

*Why est_19_1 is the main estimate:* The only numeric estimate is reported in the text.

### est_20 — In Recruitment Process, AI Interviewer versus Human Interviewer on Distance between average and actual recruiter question, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20_1 | main | Table B.8, row Introduction | Pairwise t-tests, Topic: Introduction |  | 0.217 |  |  | 0.103 |  |  |  |  | mean_difference |  |  |  |  | p <0.001 |  |  | p. 61 ✓ “Introduction 99.5% 0.103 0.217 p <0.001” |  |

*Why est_20_1 is the main estimate:* The first row in the table reporting distance for each topic.

### est_21 — In Recruitment Process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for no specificity deficit

*No estimate mapped.*

### est_22 — In Recruitment Process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for specificity deficit

*No estimate mapped.*

### est_23 — In Recruitment Process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for no substantive deficit

*No estimate mapped.*

### est_24 — In Recruitment Process, AI Interviewer versus Human Interviewer on Likelihood that interviewer next move is follow-up question, for substantive deficit

*No estimate mapped.*

### est_25 — In Recruitment Process, AI Interviewer versus Human Interviewer on Unique information elements elicited, for topic-opening questions only

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25_1 | main | text | Mean comparison |  | 8.26 |  |  | 13.02 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 27 ✓ “In Human Interviewer, Topic-opening questions elicit an average of 8.26 unique information elements per interview... In AI Interviewer, the corresponding numbers are 13.02” |  |

*Why est_25_1 is the main estimate:* The only numeric estimate is reported in the text.

### est_26 — In Recruitment Process, AI Interviewer versus Human Interviewer on Unique information elements elicited, for topic-opening and follow-up questions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26_1 | main | text | Mean comparison |  | 10.06 |  |  | 14.67 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 27 ✓ “including Adaptive follow-up questions increases this number to 10.06. In AI Interviewer, the corresponding numbers are 13.02 and 14.67.” |  |

*Why est_26_1 is the main estimate:* The only numeric estimate is reported in the text.

### est_27 — In Recruitment Process, AI Interviewer versus Human Interviewer on Number of exchanges interviewer-applicant, for full sample

*No estimate mapped.*

### est_28 — In Recruitment Process, AI Interviewer versus Human Interviewer on Vocabulary richness score, for full sample

*No estimate mapped.*

### est_29 — In Recruitment Process, AI Interviewer versus Human Interviewer on Syntactic complexity score, for full sample

*No estimate mapped.*

### est_30 — In Recruitment Process, AI Interviewer versus Human Interviewer on Discourse marker frequency, for full sample

*No estimate mapped.*

### est_31 — In Recruitment Process, AI Interviewer versus Human Interviewer on Linguistic style match index, for full sample

*No estimate mapped.*

### est_32 — In Recruitment Process, AI Interviewer versus Human Interviewer on Filler word frequency, for full sample

*No estimate mapped.*

### est_33 — In Recruitment Process, AI Interviewer versus Human Interviewer on Number of questions by applicant, for full sample

*No estimate mapped.*

### est_34 — In Recruitment Process, AI Interviewer versus Human Interviewer on Backchannel cue frequency, for full sample

*No estimate mapped.*

### est_35 — In Recruitment Process, AI Interviewer versus Human Interviewer on Interview score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35_1 | main | text | Two-sample t-test |  | 1.9 |  |  | 2.01 |  |  |  |  | mean_difference |  |  |  |  | p < 0.001 |  |  | p. 30 ✓ “On average, applicants receive a score of 1.90 in the Human Interviewer condition and a score of 2.01 in AI Interviewer, a significant difference ( p < 0.001, two-sample t-test).” |  |

*Why est_35_1 is the main estimate:* The only numeric estimate is reported in the text.

### est_36 — In Recruitment Process, AI Interviewer versus Human Interviewer on Sentiment of interview justification, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36_1 | main | text | Two-sample test of proportions |  | 24.0 |  |  | 31.0 |  |  |  |  | other |  |  |  |  | p < 0.001 |  |  | p. 30 ✓ “We find that 31% of the justifications in the AI Interviewer condition are categorized as positive sentiment, while only 24% are so in the Human Interviewer condition. This difference is statistically significant ( p < 0.001, two-sample test of proportions).” |  |

*Why est_36_1 is the main estimate:* The only estimate is reported in the text.

### est_37 — In Recruitment Process, AI Interviewer versus Human Interviewer on Applicant acceptance of job offer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37_1 | main | text | Two-sample test of proportions |  | 93.64 |  |  | 92.14 |  |  |  |  | other |  |  |  |  | p = 0.086 |  |  | p. 34 ✓ “In Human Interviewer, the acceptance rate is 93.64%. The rate is slightly lower in AI Interviewer, at 92.14%. However, we cannot reject the equality of acceptance rates between the two treatments at the 5% level (p = 0.086, two-sample proportion test).” |  |

*Why est_37_1 is the main estimate:* The only estimate is reported in the text.

### est_38 — In Recruitment Process, AI Interviewer versus Human Interviewer on Net promoter score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38_1 | main | text | Two-sample t-test |  | 8.84 |  |  | 8.97 |  |  |  |  | mean_difference |  |  |  |  | p = 0.25 |  |  | p. 36 ✓ “We find that the average rating for applicants in theAI Interviewer condition is 8.97 on a 1-10 scale, whereas it is 8.84 in the” |  |

*Why est_38_1 is the main estimate:* The only estimate is reported in the text.

### est_39 — In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived recruiter quality (knowledgeable), for full sample

*No estimate mapped.*

### est_40 — In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived recruiter quality (relevant questions), for full sample

*No estimate mapped.*

### est_41 — In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived recruiter quality (time valued), for full sample

*No estimate mapped.*

### est_42 — In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived interview quality (stressful), for full sample

*No estimate mapped.*

### est_43 — In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived interview quality (comfortable), for full sample

*No estimate mapped.*

### est_44 — In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived interview quality (natural), for full sample

*No estimate mapped.*

### est_45 — In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived interview quality (fair), for full sample

*No estimate mapped.*

### est_46 — In Recruitment Process, AI Interviewer versus Human Interviewer on Perceived interview quality (follow-up flow and feedback), for full sample

*No estimate mapped.*

### est_47 — In Recruitment Process, AI Interviewer versus Human Interviewer on Open-ended feedback positive sentiment, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47_1 | main | text | Two-sample test of proportions |  | 52.0 |  |  | 71.0 |  |  |  |  | other |  |  |  |  | p = 0.005 |  |  | p. 35 ✓ “in AI Interviewer 71% of the responses have a positive ... in the Human Interviewer condition, 52% ... (p = 0.005, two-sample test of proportion).” |  |

*Why est_47_1 is the main estimate:* The only estimate is reported in the text.

### est_48 — In Recruitment Process, AI Interviewer versus Human Interviewer on Received job offer, for by interview score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48_1 | main | Table 2, col (2), row Interview score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 9864 | -0.029** | -0.029 | interaction |  | 0.012 |  |  |  |  | applicant | p. 34 ✓ “Interview score (std.) × AI Interviewer −0.047∗∗∗ −0.029∗∗ (0.012” |  |

*Why est_48_1 is the main estimate:* The column with preferred controls and fixed effects as highlighted in the text.

### est_49 — In Recruitment Process, AI Interviewer versus Human Interviewer on Received job offer, for by language test score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49_1 | main | Table 2, col (2), row Language test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 9864 | 0.022* | 0.022 | interaction |  | 0.011 |  |  |  |  | applicant | p. 34 ✓ “Language test score (std.) × AI Interviewer 0.028∗∗ 0.022∗ (0.012” |  |

*Why est_49_1 is the main estimate:* The column with preferred controls and fixed effects.

### est_50 — In Recruitment Process, AI Interviewer versus Human Interviewer on Received job offer, for by analytical test score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50_1 | main | Table 2, col (2), row Analytical test score (std.) × AI Interviewer | OLS with controls and fixed effects |  |  |  |  |  |  | 9864 | 0.001 | 0.001 | interaction |  | 0.012 |  |  |  |  | applicant | p. 34 ✓ “Analytical test score (std.) × AI Interviewer −0.003 0.001 (0.012” |  |

*Why est_50_1 is the main estimate:* The column with preferred controls and fixed effects.

### est_51 — In Recruitment Process, Choice of Interviewer versus AI Interviewer on Language test score, for choosing versus assigned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51_1 | main | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col Language test score (1-6) (1), row Has chosen AI | OLS without controls |  | 3.18 |  |  |  |  | 13857 | -0.040* | -0.04 | regression_coefficient |  | 0.022 |  |  |  |  | applicant | p. 68 ✓ “Has chosen AI -0.040* (0.022)” |  |

*Why est_51_1 is the main estimate:* First column in the table with this dependent variable without controls.

### est_52 — In Recruitment Process, Choice of Interviewer versus AI Interviewer on Analytical test score, for choosing versus assigned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52_1 | main | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col Analytical test score (0-100) (3), row Has chosen AI | OLS without controls |  | 48.72 |  |  |  |  | 14120 | -1.179*** | -1.179 | regression_coefficient |  | 0.374 |  |  |  |  | applicant | p. 68 ✓ “Has chosen AI -1.179*** (0.374)” |  |

*Why est_52_1 is the main estimate:* First column in the table with this dependent variable without controls.

### est_53 — In Recruitment Process, Choice of Interviewer versus Human Interviewer on Language test score, for choosing versus assigned human

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53_1 | main | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col Language test score (1-6) (1), row Has chosen human | OLS without controls |  | 3.27 |  |  |  |  | 3672 | 0.099 ** | 0.099 | regression_coefficient |  | 0.039 |  |  |  |  | applicant | p. 68 ✓ “Has chosen human 0.099 ∗∗ 0.036 0.598” |  |

*Why est_53_1 is the main estimate:* First column in the table with this dependent variable without controls.

### est_54 — In Recruitment Process, Choice of Interviewer versus Human Interviewer on Analytical test score, for choosing versus assigned human

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54_1 | main | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col Analytical test score (0-100) (3), row Has chosen human | OLS without controls |  | 49.17 |  |  |  |  | 3740 | 0.598 | 0.598 | regression_coefficient |  | 0.683 |  |  |  |  | applicant | p. 68 ✓ “Has chosen human 0.598 (0.683)” |  |

*Why est_54_1 is the main estimate:* First column in the table with this dependent variable without controls.

### est_55 — In Recruitment Process, AI Interviewer versus Human Interviewer on Average job offer rate, for by number of applications assigned

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55_1 | main | Table E.1, col (2), row Number of applications assigned to recruiter × AI Interviewer | OLS interaction with number of assigned applications |  |  |  |  |  |  | 224 | 0.00007** | 7e-05 | interaction |  | 3e-05 |  |  |  |  | recruiter | p. 90 ✓ “Number of applications assigned to recruiter × AI Interviewer 0.00007** (0.00003)” |  |

*Why est_55_1 is the main estimate:* The column with the treatment interaction estimate.

### Estimands without a number

- est_21: The text reports a p-value for this subgroup comparison without printing a mean or an effect size, and the corresponding figure only displays bars.
- est_22: The text reports a p-value for this subgroup comparison without printing a mean or an effect size, and the corresponding figure only displays bars.
- est_23: The text reports a p-value for this subgroup comparison without printing a mean or an effect size, and the corresponding figure only displays bars.
- est_24: The text reports a p-value for this subgroup comparison without printing a mean or an effect size, and the corresponding figure only displays bars.
- est_27: Figure 4 shows box plots with significance stars but no means or effect values are provided in the text or exhibit.
- est_28: Figure 4 shows box plots with significance stars but no means or effect values are provided in the text or exhibit.
- est_29: Figure 4 shows box plots with significance stars but no means or effect values are provided in the text or exhibit.
- est_30: Figure 4 shows box plots with significance stars but no means or effect values are provided in the text or exhibit.
- est_31: Figure 4 shows box plots with significance stars but no means or effect values are provided in the text or exhibit.
- est_32: Figure 4 shows box plots with significance stars but no means or effect values are provided in the text or exhibit.
- est_33: Figure 4 shows box plots with significance stars but no means or effect values are provided in the text or exhibit.
- est_34: Figure 4 shows box plots with significance stars but no means or effect values are provided in the text or exhibit.
- est_39: The text reports only a p-value for this comparison without printing a mean or an effect size.
- est_40: The text reports only a p-value for this comparison without printing a mean or an effect size.
- est_41: The text reports only a p-value for this comparison without printing a mean or an effect size.
- est_42: The text reports only a p-value for this comparison without printing a mean or an effect size.
- est_43: The text reports only a p-value for this comparison without printing a mean or an effect size.
- est_44: The text reports only a p-value for this comparison without printing a mean or an effect size.
- est_45: The text reports only a p-value for this comparison without printing a mean or an effect size.
- est_46: The text reports only a p-value for this comparison without printing a mean or an effect size.

### Effect estimates in the exhibits that belong to no estimand

- Table B.8, Rows 2 through 20: Treatment differences in distance scores for specific interview topics.
- Table B.7, All rows: Predicting job offer decisions with interview variables within the Human Interviewer condition.
- Table B.9, All rows: Association between information elicited during interviews and applicant outcomes without estimating a treatment effect.
- Table B.14, All rows: Predicting applicants' interviewer choices.
- Table B.15, All rows: Differences in test scores comparing those who chose AI vs those who chose the Human Interviewer within the choice arm.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 14 ✓) |
| unit_of_analysis | "individual" (p. 59 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 5 ✓) |
| period_start_year | 2025 (p. 16 ✓) |
| period_start_month | 3 |
| period_end_year | 2025 (p. 16 ✓) |
| period_end_month | 6 |
| sample_size | 67056 (p. 16 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "not_stated" (p. 12 ✓) |
| focus_topic | "substitute_complement" (p. 8 ✓) |
| focus_topic_secondary | ["productivity"] (p. 6 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study investigates the use of AI to automate the information collection portion (the job interview) of the hiring process while preserving human decision-making for evaluations." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Recruitment Process" |
| task_label | "evaluation_selection" (p. 13 ✓) |
| soc_major_group | "13" (p. 8 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | "The AI is completely automating the interview conversation part of the recruitment process, while human recruiters evaluate the resulting transcripts and recordings." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human Interviewer" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "applicants for customer service jobs" (p. 4 ✓) |
| sample_population_type | "general_population" (p. 11 ✓) |
| sample_expertise | "novice" (p. 71 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Philippines"] (p. 11 ✓) |
| n_arm | 13557 (p. 14 ✓) |
| arm_description | "Applicants are interviewed by a human recruiter." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Interviewer" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "applicants for customer service jobs" (p. 4 ✓) |
| sample_population_type | "general_population" (p. 11 ✓) |
| sample_expertise | "novice" (p. 71 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Philippines"] (p. 11 ✓) |
| n_arm | 40103 (p. 14 ✓) |
| arm_description | "Applicants are interviewed by an AI voice agent." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "human_review" (p. 15 ✓) |
| is_agentic | true (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Choice of Interviewer" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "applicants for customer service jobs" (p. 4 ✓) |
| sample_population_type | "general_population" (p. 11 ✓) |
| sample_expertise | "novice" (p. 71 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Philippines"] (p. 11 ✓) |
| n_arm | 13396 (p. 14 ✓) |
| arm_description | "Applicants choose whether to be interviewed by a human or an AI voice agent." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "human_review" (p. 15 ✓) |
| is_agentic | true (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 67 result row(s) (33 reference-arm rows, 66 marked main). Quotes found: 153/153.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Received job offer | full sample |  | reference | ✓ |  | 0.087 |  |  |  |  | Table B.5, panel Panel A, col Received job offer (1), row AI Interviewer |
| T1 | T1 | C | Received job offer | full sample |  | main | ✓ |  |  |  | 0.0104*** | 0.0028 |  | Table B.5, panel Panel A, col Received job offer (1), row AI Interviewer |
| T1 | T1 | C | Received job offer | full sample |  | robustness |  |  |  |  | 0.0101*** | 0.0026 |  | Table B.5, panel Panel A, col Received job offer (2), row AI Interviewer |
| T1 | C |  | Started job | full sample |  | reference | ✓ |  | 0.0565 |  |  |  |  | Table B.5, panel Panel A, col Started job (4), row AI Interviewer |
| T1 | T1 | C | Started job | full sample |  | main | ✓ |  |  |  | 0.0106*** | 0.0023 |  | Table B.5, panel Panel A, col Started job (4), row AI Interviewer |
| T1 | C |  | Employed after period | full sample | 1 month | reference | ✓ |  | 0.0498 |  |  |  |  | Table B.5, panel Panel A, col Employed after one month (7), row AI Interviewer |
| T1 | T1 | C | Employed after period | full sample | 1 month | main | ✓ |  |  |  | 0.0091*** | 0.0022 |  | Table B.5, panel Panel A, col Employed after one month (7), row AI Interviewer |
| T1 | C |  | Employed after period | full sample | 2 months | reference | ✓ |  | 0.0463 |  |  |  |  | Table B.5, panel Panel B, col Employed after two months (1), row AI Interviewer |
| T1 | T1 | C | Employed after period | full sample | 2 months | main | ✓ |  |  |  | 0.0087*** | 0.0021 |  | Table B.5, panel Panel B, col Employed after two months (1), row AI Interviewer |
| T1 | C |  | Employed after period | full sample | 3 months | reference | ✓ |  | 0.0442 |  |  |  |  | Table B.5, panel Panel B, col Employed after three months (4), row AI Interviewer |
| T1 | T1 | C | Employed after period | full sample | 3 months | main | ✓ |  |  |  | 0.0081*** | 0.0021 |  | Table B.5, panel Panel B, col Employed after three months (4), row AI Interviewer |
| T1 | C |  | Employed after period | full sample | 4 months | reference | ✓ |  | 0.0438 |  |  |  |  | Table B.5, panel Panel B, col Employed after four months (7), row AI Interviewer |
| T1 | T1 | C | Employed after period | full sample | 4 months | main | ✓ |  |  |  | 0.0082*** | 0.0021 |  | Table B.5, panel Panel B, col Employed after four months (7), row AI Interviewer |
| T1 | C |  | Started job | accepted offer |  | reference | ✓ |  | 0.6884 |  |  |  |  | Table B.6, panel Panel A, col Started job (4), row AI Interviewer |
| T1 | T1 | C | Started job | accepted offer |  | main | ✓ |  |  |  | 0.0452*** | 0.0158 |  | Table B.6, panel Panel A, col Started job (4), row AI Interviewer |
| T1 | C |  | Employed after period | accepted offer | 1 month | reference | ✓ |  | 0.606 |  |  |  |  | Table B.6, panel Panel A, col Employed after one month (7), row AI Interviewer |
| T1 | T1 | C | Employed after period | accepted offer | 1 month | main | ✓ |  |  |  | 0.0372** | 0.0167 |  | Table B.6, panel Panel A, col Employed after one month (7), row AI Interviewer |
| T1 | C |  | Employed after period | accepted offer | 2 months | reference | ✓ |  | 0.5634 |  |  |  |  | Table B.6, panel Panel B, col Employed after two months (1), row AI Interviewer |
| T1 | T1 | C | Employed after period | accepted offer | 2 months | main | ✓ |  |  |  | 0.0359** | 0.017 |  | Table B.6, panel Panel B, col Employed after two months (1), row AI Interviewer |
| T1 | C |  | Average handle time | full sample |  | reference | ✓ |  | 23.992 |  |  |  |  | Table 1, col Average handle time (minutes) (1), row AI Interviewer |
| T1 | T1 | C | Average handle time | full sample |  | main | ✓ |  |  |  | 1.519 | 1.027 |  | Table 1, col Average handle time (minutes) (1), row AI Interviewer |
| T1 | C |  | Quality assurance score | full sample |  | reference | ✓ |  | 86.265 |  |  |  |  | Table 1, col Quality assurance (0-100) (3), row AI Interviewer |
| T1 | T1 | C | Quality assurance score | full sample |  | main | ✓ |  |  |  | -0.293 | 0.535 |  | Table 1, col Quality assurance (0-100) (3), row AI Interviewer |
| T1 | C |  | Customer satisfaction score | full sample |  | reference | ✓ |  | 66.946 |  |  |  |  | Table 1, col Customer satisfaction (0-100) (5), row AI Interviewer |
| T1 | T1 | C | Customer satisfaction score | full sample |  | main | ✓ |  |  |  | 1.618 | 0.99 |  | Table 1, col Customer satisfaction (0-100) (5), row AI Interviewer |
| T1 | C |  | Voluntary separation rate | full sample |  | reference | ✓ |  | 58.25 |  |  |  |  | text |
| T1 | T1 | C | Voluntary separation rate | full sample |  | main | ✓ |  | 58.81 |  |  |  | p = 0.95 | text |
| T1 | C |  | Interview is comprehensive | full sample |  | reference | ✓ |  | 0.3879 |  |  |  |  | Table B.17, col Interview is comprehensive (1), row Direct AI Interview |
| T1 | T1 | C | Interview is comprehensive | full sample |  | main | ✓ |  |  |  | 0.0299*** | 0.0116 |  | Table B.17, col Interview is comprehensive (1), row Direct AI Interview |
| T1 | C |  | Percentage of topics covered | full sample |  | reference | ✓ |  | 38 |  |  |  |  | text |
| T1 | T1 | C | Percentage of topics covered | full sample |  | main | ✓ |  | 45 |  |  |  | p < 0.001 | text |
| T1 | C |  | Correlation actual with guideline topic order | full sample |  | reference | ✓ |  | 0.33 |  |  |  |  | text |
| T1 | T1 | C | Correlation actual with guideline topic order | full sample |  | main | ✓ |  | 0.53 |  |  |  | p < 0.001 | text |
| T1 | C |  | Similarity actual with guideline questions | full sample |  | reference | ✓ |  | 0.43 |  |  |  |  | text |
| T1 | T1 | C | Similarity actual with guideline questions | full sample |  | main | ✓ |  | 0.59 |  |  |  | p < 0.001 | text |
| T1 | C |  | Distance between average and actual recruiter question | full sample |  | reference | ✓ |  | 0.217 |  |  |  |  | Table B.8, row Introduction |
| T1 | T1 | C | Distance between average and actual recruiter question | full sample |  | main | ✓ |  | 0.103 |  |  |  | p <0.001 | Table B.8, row Introduction |
| T1 | C |  | Unique information elements elicited | topic-opening questions only |  | reference | ✓ |  | 8.26 |  |  |  |  | text |
| T1 | T1 | C | Unique information elements elicited | topic-opening questions only |  | main | ✓ |  | 13.02 |  |  |  |  | text |
| T1 | C |  | Unique information elements elicited | topic-opening and follow-up questions |  | reference | ✓ |  | 10.06 |  |  |  |  | text |
| T1 | T1 | C | Unique information elements elicited | topic-opening and follow-up questions |  | main | ✓ |  | 14.67 |  |  |  |  | text |
| T1 | C |  | Interview score | full sample |  | reference | ✓ |  | 1.9 |  |  |  |  | text |
| T1 | T1 | C | Interview score | full sample |  | main | ✓ |  | 2.01 |  |  |  | p < 0.001 | text |
| T1 | C |  | Sentiment of interview justification | full sample |  | reference | ✓ |  | 24.0 |  |  |  |  | text |
| T1 | T1 | C | Sentiment of interview justification | full sample |  | main | ✓ |  | 31.0 |  |  |  | p < 0.001 | text |
| T1 | C |  | Applicant acceptance of job offer | full sample |  | reference | ✓ |  | 93.64 |  |  |  |  | text |
| T1 | T1 | C | Applicant acceptance of job offer | full sample |  | main | ✓ |  | 92.14 |  |  |  | p = 0.086 | text |
| T1 | C |  | Net promoter score | full sample |  | reference | ✓ |  | 8.84 |  |  |  |  | text |
| T1 | T1 | C | Net promoter score | full sample |  | main | ✓ |  | 8.97 |  |  |  | p = 0.25 | text |
| T1 | C |  | Open-ended feedback positive sentiment | full sample |  | reference | ✓ |  | 52.0 |  |  |  |  | text |
| T1 | T1 | C | Open-ended feedback positive sentiment | full sample |  | main | ✓ |  | 71.0 |  |  |  | p = 0.005 | text |
| T1 | C |  | Received job offer | by interview score |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2), row Interview score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | by interview score |  | main | ✓ |  |  |  | -0.029** | 0.012 |  | Table 2, col (2), row Interview score (std.) × AI Interviewer |
| T1 | C |  | Received job offer | by language test score |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2), row Language test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | by language test score |  | main | ✓ |  |  |  | 0.022* | 0.011 |  | Table 2, col (2), row Language test score (std.) × AI Interviewer |
| T1 | C |  | Received job offer | by analytical test score |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 | C | Received job offer | by analytical test score |  | main | ✓ |  |  |  | 0.001 | 0.012 |  | Table 2, col (2), row Analytical test score (std.) × AI Interviewer |
| T1 | T1 |  | Language test score | choosing versus assigned AI |  | reference | ✓ |  | 3.18 |  |  |  |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col Language test score (1-6) (1), row Has chosen AI |
| T1 | T2 | T1 | Language test score | choosing versus assigned AI |  | main | ✓ |  |  |  | -0.040* | 0.022 |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col Language test score (1-6) (1), row Has chosen AI |
| T1 | T1 |  | Analytical test score | choosing versus assigned AI |  | reference | ✓ |  | 48.72 |  |  |  |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col Analytical test score (0-100) (3), row Has chosen AI |
| T1 | T2 | T1 | Analytical test score | choosing versus assigned AI |  | main | ✓ |  |  |  | -1.179*** | 0.374 |  | Table B.16, panel Panel A: Choice of AI versus assigned AI interviewer, col Analytical test score (0-100) (3), row Has chosen AI |
| T1 | C |  | Language test score | choosing versus assigned human |  | reference | ✓ |  | 3.27 |  |  |  |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col Language test score (1-6) (1), row Has chosen human |
| T1 | T2 | C | Language test score | choosing versus assigned human |  | main | ✓ |  |  |  | 0.099 ** | 0.039 |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col Language test score (1-6) (1), row Has chosen human |
| T1 | C |  | Analytical test score | choosing versus assigned human |  | reference | ✓ |  | 49.17 |  |  |  |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col Analytical test score (0-100) (3), row Has chosen human |
| T1 | T2 | C | Analytical test score | choosing versus assigned human |  | main | ✓ |  |  |  | 0.598 | 0.683 |  | Table B.16, panel Panel B: Choice of human versus assigned human interviewer, col Analytical test score (0-100) (3), row Has chosen human |
| T1 | C |  | Average job offer rate | by number of applications assigned |  | reference | ✓ |  |  |  |  |  |  | Table E.1, col (2), row Number of applications assigned to recruiter × AI Interviewer |
| T1 | T1 | C | Average job offer rate | by number of applications assigned |  | main | ✓ |  |  |  | 0.00007** | 3e-05 |  | Table E.1, col (2), row Number of applications assigned to recruiter × AI Interviewer |

### Checks: 25 failing, 158 warnings

- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 0.0565 does not appear in its quote
- **fail** `tasks[0].results[4].effect:effect_value` number_not_in_quote: effect_value = 0.0106 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[6].effect:effect_value` number_not_in_quote: effect_value = 0.0091 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 0.0463 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 0.0442 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 0.0438 does not appear in its quote
- **fail** `tasks[0].results[12].effect:effect_value` number_not_in_quote: effect_value = 0.0082 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 0.6884 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 0.606 does not appear in its quote
- **fail** `tasks[0].results[16].effect:effect_value` number_not_in_quote: effect_value = 0.0372 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 0.5634 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 23.992 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 86.265 does not appear in its quote
- **fail** `tasks[0].results[22].effect:effect_value` number_not_in_quote: effect_value = -0.293 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 66.946 does not appear in its quote
- **fail** `tasks[0].results[24].effect:effect_value` number_not_in_quote: effect_value = 1.618 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 0.3879 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 3.18 does not appear in its quote
- **fail** `tasks[0].results[59].stats:mean` number_not_in_quote: mean = 48.72 does not appear in its quote
- **fail** `tasks[0].results[61].stats:mean` number_not_in_quote: mean = 3.27 does not appear in its quote
- **fail** `tasks[0].results[63].stats:mean` number_not_in_quote: mean = 49.17 does not appear in its quote
- **fail** `tasks[0].results[66].effect:effect_value` number_not_in_quote: effect_value = 7e-05 does not appear in its quote
- **fail** `estimates[est_55_1]` source_cell_mismatch: effect 7e-05 is not printed in the cited cell “0.00007**” (Table E.1, row “Number of applications assigned to recruiter × AI Interviewer”, column “(2)”)
- **fail** `estimates[est_55_1]` effect_reported_mismatch: effect_value 7e-05 is not in effect_reported “0.00007**”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0028 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 52367 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0026 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 53660 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.0023 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.0022 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 53660 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.0021 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.0158 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.0167 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 4708 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 7560 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 1.027 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` n_not_in_quote: n_obs = 4512 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.535 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` n_not_in_quote: n_obs = 3877 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.99 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 29221 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 9864 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 9864 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:n_obs` number_on_page_not_in_quote: n_obs = 9864 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:n_obs` number_on_page_not_in_quote: n_obs = 13857 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:n_obs` number_on_page_not_in_quote: n_obs = 14120 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:n_obs` number_on_page_not_in_quote: n_obs = 3672 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:n_obs` number_on_page_not_in_quote: n_obs = 3740 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:n_obs` number_on_page_not_in_quote: n_obs = 224 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:se` number_on_page_not_in_quote: se = 3e-05 is on the cited page but not in the quote
- **warn** `estimates[est_1_1]` number_not_in_source_row: mean_ref = 0.087 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_1_2]` number_not_in_source_row: mean_ref = 0.087 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_2_1]` number_not_in_source_row: mean_ref = 0.0565 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_3_1]` number_not_in_source_row: mean_ref = 0.0498 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_4_1]` number_not_in_source_row: mean_ref = 0.0463 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_5_1]` number_not_in_source_row: mean_ref = 0.0442 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_6_1]` number_not_in_source_row: mean_ref = 0.0438 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_7_1]` number_not_in_source_row: mean_ref = 0.6884 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_8_1]` number_not_in_source_row: mean_ref = 0.606 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_9_1]` number_not_in_source_row: mean_ref = 0.5634 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_12_1]` number_not_in_source_row: mean_ref = 23.992 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_13_1]` number_not_in_source_row: mean_ref = 86.265 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_14_1]` number_not_in_source_row: mean_ref = 66.946 is not in the cited row “AI Interviewer” nor its SE row
- **warn** `estimates[est_16_1]` number_not_in_source_row: mean_ref = 0.3879 is not in the cited row “Direct AI Interview” nor its SE row
- **warn** `estimates[est_51_1]` number_not_in_source_row: mean_ref = 3.18 is not in the cited row “Has chosen AI” nor its SE row
- **warn** `estimates[est_52_1]` number_not_in_source_row: mean_ref = 48.72 is not in the cited row “Has chosen AI” nor its SE row
- **warn** `estimates[est_53_1]` number_not_in_source_row: mean_ref = 3.27 is not in the cited row “Has chosen human” nor its SE row
- **warn** `estimates[est_54_1]` number_not_in_source_row: mean_ref = 49.17 is not in the cited row “Has chosen human” nor its SE row
- **warn** `estimates[est_55_1]` number_not_in_source_row: se = 3e-05 is not in the cited row “Number of applications assigned to recruiter × AI Interviewer” nor its SE row
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Average handle time (minutes) (2)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “Quality assurance (0-100) (4)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[6]` exhibit_column_unreferenced: column “Customer satisfaction (0-100) (6)” of Table 1 is never cited although the panel is in use
- …
