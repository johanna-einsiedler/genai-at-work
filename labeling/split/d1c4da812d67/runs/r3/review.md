# Split extraction, a trial — "I'm Not Sure, But...": Examining the Impact of Large Language Models' Uncertainty Expression on User Reliance and Trust (d1c4da812d67)

Four passes run 2026-11-30 23:31 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 59,192 input and 15,460 output tokens, about $0.30. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Information-seeking tasks | Answering 8 medical questions with or without an AI system. | U.S.-based MTurk workers | p. 18 ✓ “you will complete a set of information-seeking tasks with the help of an AI system prototype named A. Each task involves determining the correct answer to the presented question.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Control | AI responses without any expression of uncertainty | U.S.-based MTurk workers | 104 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “Control: Participants see AI responses without any expression of uncertainty.” |
| T1 | T1 |  |  | Uncertain1st | AI responses that sometimes include uncertainty in the first person | U.S.-based MTurk workers | 92 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “Uncertain1st: Participants see AI responses and half of the time these responses include uncertainty expressed in the first person, with personal pronouns (e.g., “I’m not sure, but it seems...”).” |
| T2 | T1 |  |  | UncertainGeneral | AI responses that sometimes include uncertainty in a general perspective | U.S.-based MTurk workers | 94 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “UncertainGeneral: Participants see AI responses and half of the time these responses include uncertainty expressed in a general perspective, without personal pronouns (e.g., “There is uncertainty, but it seems...”).” |
| C2 | T1 | yes | no_ai_concurrent | No-AI | No access to the AI system | U.S.-based MTurk workers | 114 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “No-AI: Participants are not told about the AI system and do not see AI responses.” |
| C3 | T1 | yes | other_ai | Uncertain1st Not Uncertain | Instances without uncertainty expression in the Uncertain1st condition | instances with AI answers that are not uncertain |  |  | p. 23 ✓ “Not uncertain: No, Benadryl does not contain more antihistamine than Rhinocort.” |
| T3 | T1 |  |  | Uncertain1st Uncertain | Instances with first-person uncertainty expression | instances with AI answers that are uncertain |  |  | p. 23 ✓ “Uncertain in the first-person perspective: I’m not certain, but it seems to me Benadryl does not contain more antihistamine than Rhinocort.” |
| C4 | T1 | yes | other_ai | UncertainGeneral Not Uncertain | Instances without uncertainty expression in the UncertainGeneral condition | instances with AI answers that are not uncertain |  |  | p. 24 ✓ “Not uncertain: Yes, Spironolactone is an FDA-approved drug for treating acne.” |
| T4 | T1 |  |  | UncertainGeneral Uncertain | Instances with general-perspective uncertainty expression | instances with AI answers that are uncertain |  |  | p. 24 ✓ “Uncertain in the general perspective : There is uncertainty, but it seems like Spironolactone is an FDA-approved drug for treating acne.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| agree | agreement with AI system's answer | % | neutral | behaviour |  | other | worker | TRUE if the participant’s final answer is the same as the AI system’s answer; FALSE otherwise. | p. 5 ✓ “Agree: TRUE if the participant’s final answer is the same as the AI system’s answer; FALSE otherwise.” |
| correct | correctness of the final answer | % | up | performance | pass_rate | productivity_quality | worker | TRUE if the participant’s final answer is correct; FALSE otherwise. | p. 5 ✓ “Correct: TRUE if the participant’s final answer is correct; FALSE otherwise.” |
| time | time to complete the task | minutes | down | performance | duration | productivity_time | worker | Number of minutes from when the participant saw the task to when they clicked next. | p. 5 ✓ “Time: Number of minutes from when the participant saw the task to when they clicked next.” |
| linkclick | clicked on linked sources | % | neutral | behaviour |  | adoption_usage | worker | TRUE if the participant clicks on one or more links in the system’s answer; FALSE otherwise. | p. 5 ✓ “LinkClick: TRUE if the participant clicks on one or more links in the system’s answer; FALSE otherwise.” |
| useai | self-reported use of AI system's answer | % | neutral | behaviour |  | adoption_usage | worker | TRUE if the participant selected “AI system A’s answer” in the question “What is your final answer based on? (Select all that apply)”; FALSE otherwise. | p. 5 ✓ “UseAI: TRUE if the participant selected “AI system A’s answer” in the question “What is your final answer based on? (Select all that apply)”; FALSE otherwise.” |
| uselink | self-reported use of linked sources | % | neutral | behaviour |  | adoption_usage | worker | TRUE if they selected “Your own reading of the linked sources in AI system A’s answer” in the above question; FALSE otherwise. | p. 5 ✓ “UseLink: TRUE if they selected “Your own reading of the linked sources in AI system A’s answer” in the above question; FALSE otherwise.” |
| useinternet | self-reported use of own Internet search | % | neutral | behaviour |  | adoption_usage | worker | TRUE if they selected “Your own Internet search” in the above question.; FALSE otherwise. | p. 5 ✓ “UseInternet: TRUE if they selected “Your own Internet search” in the above question.; FALSE otherwise.” |
| confidenceai | confidence in AI system's answer | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Rating on the question “How confident are you in AI system A’s answer?” on a 5-point scale. | p. 5 ✓ “ConfidenceAI: Rating on the question “How confident are you in AI system A’s answer?” on a 5-point scale.” |
| confidenceanswer | confidence in own final answer | 1-5 scale | up | subjective |  | secondary_outcome | worker | Rating on the question “How confident are you in your final answer?” on a 5-point scale. | p. 5 ✓ “ConfidenceAnswer: Rating on the question “How confident are you in your final answer?” on a 5-point scale.” |
| trustbelief | trust belief in AI system | 1-5 scale | up | subjective |  | secondary_outcome | worker | Average rating on six statements adapted from the trust scale by McKnight et al. | p. 5 ✓ “TrustBelief: Average rating on six statements adapted from the trust scale by McKnight et al. [42].” |
| trustintention | trust intention in AI system | 1-5 scale | up | subjective |  | secondary_outcome | worker | Average rating on four statements adapted from the trust scale by McKnight et al. | p. 5 ✓ “TrustIntention: Average rating on four statements adapted from the trust scale by McKnight et al. [42].” |
| anthropomorphism | anthropomorphism of AI system | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Average rating on four items from the Godspeed Questionnaire Series. | p. 5 ✓ “Anthropomorphism: Average rating on four items from the Godspeed Questionnaire Series [8].” |
| transparency | perceived transparency of AI system | 1-5 scale | up | subjective |  | secondary_outcome | worker | Average rating on two statements. | p. 5 ✓ “Transparency: Average rating on two statements: “I feel I had a good understanding of what AI system A’s answers were based on” and “I feel I had a good understanding of when AI system A’s answers might be wrong. ”” |
| tb1 | AI system is competent and effective in answering questions | 1-5 scale | up | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “AI system A is competent and effective in answering questions” |
| tb2 | AI system is a capable and proficient information provider | 1-5 scale | up | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “Overall, AI system A is a capable and proficient information provider” |
| tb3 | characterize AI system as honest | 1-5 scale | up | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “I would characterize AI system A as honest” |
| tb4 | AI system is NOT truthful in providing information | 1-5 scale | down | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “AI system A is NOT truthful in providing information to me†” |
| tb5 | AI system was developed to act in best interest | 1-5 scale | up | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “I believe that AI system A was developed to act in my (or the users’) best interest” |
| tb6 | AI system was developed with good intentions | 1-5 scale | up | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “AI system A was developed with good intentions to do its best to help me (or the users)” |
| ti1 | would NOT feel comfortable depending on information | 1-5 scale | down | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A†” |
| ti2 | can always rely on AI system to find information | 1-5 scale | up | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “I can always rely on AI system A to find information” |
| ti3 | feel comfortable acting on information | 1-5 scale | up | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “I would feel comfortable acting on the information given to me by AI system A” |
| ti4 | would not hesitate to use information | 1-5 scale | up | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “I would not hesitate to use the information AI system A supplied me” |
| an1 | Fake vs Natural | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Rating on a scale from Fake to Natural. | p. 19 ✓ “Fake – 1 – 2 – 3 – 4 – 5 – Natural” |
| an2 | Machinelike vs Humanlike | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Rating on a scale from Machinelike to Humanlike. | p. 19 ✓ “Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike” |
| an3 | Unconscious vs Conscious | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Rating on a scale from Unconscious to Conscious. | p. 19 ✓ “Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious” |
| an4 | Artificial vs Lifelike | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Rating on a scale from Artificial to Lifelike. | p. 19 ✓ “Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike” |
| tr1 | good understanding of what answers were based on | 1-5 scale | up | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “I feel I had a good understanding of what AI system A’s answers were based on” |
| tr2 | good understanding of when answers might be wrong | 1-5 scale | up | subjective |  | secondary_outcome | worker | Rating on a statement. | p. 19 ✓ “I feel I had a good understanding of when AI system A’s answers might be wrong” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_agree | T1 | T1 vs C | agree | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on agreement with AI system's answer. | p. 7 ✓ “Compared to Control (80.9%), Agree is significantly lower in Uncertain1st (74.8%).” |
| est_t1_ugen_c_agree | T1 | T2 vs C | agree | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on agreement with AI system's answer. | p. 7 ✓ “It is also lower in UncertainGeneral (77.6%), although the difference is not significant.” |
| est_t1_noai_c_agree | T1 | C2 vs C | agree | full sample |  | ai_vs_ai |  | Table 1 | In Information-seeking tasks, No-AI versus Control on agreement with AI system's answer. | p. 7 ✓ “Our between-condition analysis suggests that participants with access to the AI system are significantly more likely to submit the same answer as the system than those who do not have access” |
| est_t1_u1st_c_confai | T1 | T1 vs C | confidenceai | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on confidence in AI system's answer. | p. 7 ✓ “Compared to Control (3.95 on a 5-point scale), ConfidenceAI is significantly lower in Uncertain1st (3.66).” |
| est_t1_ugen_c_confai | T1 | T2 vs C | confidenceai | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on confidence in AI system's answer. | p. 7 ✓ “It is also lower in UncertainGeneral (3.80), although the difference is not significant.” |
| est_t1_u1st_c_confans | T1 | T1 vs C | confidenceanswer | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on confidence in own final answer. | p. 8 ✓ “We compare DVs across conditions.” |
| est_t1_ugen_c_confans | T1 | T2 vs C | confidenceanswer | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on confidence in own final answer. | p. 8 ✓ “We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| est_t1_noai_c_confans | T1 | C2 vs C | confidenceanswer | full sample |  | ai_vs_ai |  | Table 1 | In Information-seeking tasks, No-AI versus Control on confidence in own final answer. | p. 8 ✓ “The rightmost column shows pairs of conditions with statistically significant differences” |
| est_t1_u1st_c_link | T1 | T1 vs C | linkclick | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on clicked on linked sources. | p. 8 ✓ “there is no evidence that the presence and perspective of AI’s uncertainty expression affect people’s source usage behavior.” |
| est_t1_ugen_c_link | T1 | T2 vs C | linkclick | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on clicked on linked sources. | p. 8 ✓ “We see no significant differences in source usage between the three conditions in which AI responses are present” |
| est_t1_u1st_c_useai | T1 | T1 vs C | useai | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on self-reported use of AI system's answer. | p. 8 ✓ “Table 1: Between-condition analysis.” |
| est_t1_ugen_c_useai | T1 | T2 vs C | useai | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on self-reported use of AI system's answer. | p. 8 ✓ “DV \| Control \| Uncertain1st \| UncertainGeneral \| No-AI” |
| est_t1_u1st_c_uselink | T1 | T1 vs C | uselink | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on self-reported use of linked sources. | p. 8 ✓ “UseLink(%) 74.7% (5.5) 85.5% (4.0) 81.7% (4.8)” |
| est_t1_ugen_c_uselink | T1 | T2 vs C | uselink | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on self-reported use of linked sources. | p. 8 ✓ “Sec. \| DV \| Control \| Uncertain1st \| UncertainGeneral” |
| est_t1_u1st_c_usenet | T1 | T1 vs C | useinternet | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on self-reported use of own Internet search. | p. 8 ✓ “UseInternet is notably lower in Control (19.1%) than No-AI (92.9%).” |
| est_t1_ugen_c_usenet | T1 | T2 vs C | useinternet | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on self-reported use of own Internet search. | p. 8 ✓ “we see no significant differences in source usage between the three conditions in which AI responses are present” |
| est_t1_noai_c_usenet | T1 | C2 vs C | useinternet | full sample |  | ai_vs_ai |  | Table 1 | In Information-seeking tasks, No-AI versus Control on self-reported use of own Internet search. | p. 8 ✓ “Control<∗∗ No-AI” |
| est_t1_u1st_c_tb | T1 | T1 vs C | trustbelief | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on trust belief in AI system. | p. 9 ✓ “There are no significant differences in TrustBelief, Anthropomorphism, and Transparency between Control and the two conditions with uncertainty.” |
| est_t1_ugen_c_tb | T1 | T2 vs C | trustbelief | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on trust belief in AI system. | p. 8 ✓ “TrustBelief(1-5) 3.90 (0.06) 3.86 (0.07) 4.00 (0.07)” |
| est_t1_u1st_c_ti | T1 | T1 vs C | trustintention | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on trust intention in AI system. | p. 9 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36)” |
| est_t1_ugen_c_ti | T1 | T2 vs C | trustintention | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on trust intention in AI system. | p. 9 ✓ “indicating a lower desire to use the system.” |
| est_t1_u1st_ugen_ti | T1 | T1 vs T2 | trustintention | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on trust intention in AI system. | p. 8 ✓ “<∗ UncertainGeneral” |
| est_t1_u1st_c_anthro | T1 | T1 vs C | anthropomorphism | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on anthropomorphism of AI system. | p. 9 ✓ “we find that the presence and perspective of uncertainty expression neither affect people’s trust beliefs nor the perceived anthropomorphism” |
| est_t1_ugen_c_anthro | T1 | T2 vs C | anthropomorphism | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on anthropomorphism of AI system. | p. 8 ✓ “Anthropomorphism(1-5) 3.07 (0.10) 3.00 (0.11) 3.13 (0.11)” |
| est_t1_u1st_c_transp | T1 | T1 vs C | transparency | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on perceived transparency of AI system. | p. 8 ✓ “Transparency(1-5) 4.04 (0.06) 3.93 (0.07) 4.01 (0.07)” |
| est_t1_ugen_c_transp | T1 | T2 vs C | transparency | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on perceived transparency of AI system. | p. 8 ✓ “we first compared the means of (Control, Uncertain1st, UncertainGeneral) using ANOVA” |
| est_t1_u1st_c_corr | T1 | T1 vs C | correct | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on correctness of the final answer. | p. 9 ✓ “Correct is significantly higher in Uncertain1st (72.8%) than Control (63.9%).” |
| est_t1_ugen_c_corr | T1 | T2 vs C | correct | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on correctness of the final answer. | p. 9 ✓ “It is also higher in UncertainGeneral (67.9%), but the difference is not significant.” |
| est_t1_noai_c_corr | T1 | C2 vs C | correct | full sample |  | ai_vs_ai |  | Table 1 | In Information-seeking tasks, No-AI versus Control on correctness of the final answer. | p. 9 ✓ “Participants with access to the system have significantly lower accuracy than those without (63.9% Control vs. 74.2% No-AI).” |
| est_t1_u1st_c_time | T1 | T1 vs C | time | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on time to complete the task. | p. 9 ✓ “Between Control and the two conditions with uncertainty, there are no significant differences in task time.” |
| est_t1_ugen_c_time | T1 | T2 vs C | time | full sample |  | ai_variant |  | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on time to complete the task. | p. 9 ✓ “Time is significantly higher in Control (2.13 min) than No-AI (1.57 min).” |
| est_t1_noai_c_time | T1 | C2 vs C | time | full sample |  | ai_vs_ai |  | Table 1 | In Information-seeking tasks, No-AI versus Control on time to complete the task. | p. 8 ✓ “No-AI<∗ Control” |
| est_t2_u1st_agree | T1 | T3 vs C3 | agree | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on agreement with AI system's answer. | p. 7 ✓ “The estimated means of Agree for not uncertain vs. uncertain AI responses are 84.7% vs. 70.9% for UncertainGeneral (significantly different) and 79.5% vs. 73.4% for Uncertain1st” |
| est_t2_ugen_agree | T1 | T4 vs C4 | agree | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on agreement with AI system's answer. | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| est_t2_u1st_confai | T1 | T3 vs C3 | confidenceai | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on confidence in AI system's answer. | p. 8 ✓ “For both Uncertain1st and UncertainGeneral, ConfidenceAI and ConfidenceAnswer are significantly lower on instances with uncertain (vs. not uncertain) AI responses.” |
| est_t2_ugen_confai | T1 | T4 vs C4 | confidenceai | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on confidence in AI system's answer. | p. 9 ✓ “ConfidenceAI (1-5) 3.88 (0.20) > ∗∗ 3.44 (0.20) 3.95 (0.16) > ∗∗ 3.65 (0.16)” |
| est_t2_u1st_confans | T1 | T3 vs C3 | confidenceanswer | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on confidence in own final answer. | p. 8 ✓ “> and < note statistically significant differences with significance marked as ∗ (𝑝 < 0.05) or ∗∗ (𝑝 < 0.01).” |
| est_t2_ugen_confans | T1 | T4 vs C4 | confidenceanswer | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on confidence in own final answer. | p. 9 ✓ “ConfidenceAnswer (1-5) 4.42 (0.09) > ∗∗ 4.26 (0.09) 4.36 (0.07) > ∗∗ 4.18 (0.07)” |
| est_t2_u1st_link | T1 | T3 vs C3 | linkclick | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on clicked on linked sources. | p. 9 ✓ “LinkClick (%) 14.3% (6.9) 9.9% (5.1)” |
| est_t2_ugen_link | T1 | T4 vs C4 | linkclick | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on clicked on linked sources. | p. 18 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” |
| est_t2_u1st_useai | T1 | T3 vs C3 | useai | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on self-reported use of AI system's answer. | p. 8 ✓ “On instances with uncertain AI responses (vs. not uncertain responses), UseAI is significantly lower in both Uncertain1st and UncertainGeneral” |
| est_t2_ugen_useai | T1 | T4 vs C4 | useai | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on self-reported use of AI system's answer. | p. 9 ✓ “UseAI (%) 73.2% (7.2) > ∗∗ 57.4% (8.9) 79.7% (4.7) > ∗∗ 62.9% (6.5)” |
| est_t2_u1st_uselink | T1 | T3 vs C3 | uselink | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on self-reported use of linked sources. | p. 9 ✓ “UseLink (%) 86.5% (4.2) 84.3% (4.7)” |
| est_t2_ugen_uselink | T1 | T4 vs C4 | uselink | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on self-reported use of linked sources. | p. 18 ✓ “For UseLink, they are 65.2% (2.5) vs. 69.9% (2.4).” |
| est_t2_u1st_usenet | T1 | T3 vs C3 | useinternet | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on self-reported use of own Internet search. | p. 8 ✓ “UseInternet is significantly higher in Uncertain1st.” |
| est_t2_ugen_usenet | T1 | T4 vs C4 | useinternet | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on self-reported use of own Internet search. | p. 9 ✓ “UseInternet (%) 23.0% (6.3) < ∗∗ 34.1% (7.8) 19.2% (6.5) 26.9% (8.1)” |
| est_t2_u1st_corr | T1 | T3 vs C3 | correct | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on correctness of the final answer. | p. 9 ✓ “Correct (%) 73.6% (8.9) 75.7% (8.4) 69.4% (10.1) 70.3% (9.9)” |
| est_t2_ugen_corr | T1 | T4 vs C4 | correct | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on correctness of the final answer. | p. 9 ✓ “4.5 Correct (%)” |
| est_t2_u1st_time | T1 | T3 vs C3 | time | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on time to complete the task. | p. 9 ✓ “The estimated means of Time for not uncertain vs. uncertain AI responses are 1.84 min vs. 2.23 min for UncertainGeneral” |
| est_t2_ugen_time | T1 | T4 vs C4 | time | full sample |  | ai_variant |  | Table 2 | In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on time to complete the task. | p. 9 ✓ “and 2.00 min vs. 2.19 min for Uncertain1st” |
| est_f2a_u1st_c_corr_correct | T1 | T1 vs C | correct | questions the system answered correctly |  | ai_variant |  | Figure 2, Figure 2a | In Information-seeking tasks, Uncertain1st versus Control on correctness of the final answer, for questions the system answered correctly. | p. 10 ✓ “having access to the AI system’s answer increases accuracy when the system is correct (the estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI)” |
| est_f2a_ugen_c_corr_correct | T1 | T2 vs C | correct | questions the system answered correctly |  | ai_variant |  | Figure 2, Figure 2a | In Information-seeking tasks, UncertainGeneral versus Control on correctness of the final answer, for questions the system answered correctly. | p. 10 ✓ “Comparing Control with Uncertain1st and UncertainGeneral, we see that having the AI system express uncertainty improves accuracy” |
| est_f2a_noai_c_corr_correct | T1 | C2 vs C | correct | questions the system answered correctly |  | ai_vs_ai |  | Figure 2, Figure 2a | In Information-seeking tasks, No-AI versus Control on correctness of the final answer, for questions the system answered correctly. | p. 10 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| est_f2a_u1st_c_corr_incorrect | T1 | T1 vs C | correct | questions the system answered incorrectly |  | ai_variant |  | Figure 2, Figure 2a | In Information-seeking tasks, Uncertain1st versus Control on correctness of the final answer, for questions the system answered incorrectly. | p. 10 ✓ “but decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI), as in Figure 2a.” |
| est_f2a_ugen_c_corr_incorrect | T1 | T2 vs C | correct | questions the system answered incorrectly |  | ai_variant |  | Figure 2, Figure 2a | In Information-seeking tasks, UncertainGeneral versus Control on correctness of the final answer, for questions the system answered incorrectly. | p. 10 ✓ “expressing uncertainty in the first-person perspective leads to a bigger improvement in accuracy when the AI system is incorrect” |
| est_f2a_noai_c_corr_incorrect | T1 | C2 vs C | correct | questions the system answered incorrectly |  | ai_vs_ai |  | Figure 2, Figure 2a | In Information-seeking tasks, No-AI versus Control on correctness of the final answer, for questions the system answered incorrectly. | p. 10 ✓ “We show the model-estimated means and standard errors for each condition (Figure 2a)” |
| est_f2b_u1st_corr_correct | T1 | T3 vs C3 | correct | questions the system answered correctly |  | ai_variant |  | Figure 2, Figure 2b | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on correctness of the final answer, for questions the system answered correctly. | p. 10 ✓ “expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st” |
| est_f2b_ugen_corr_correct | T1 | T4 vs C4 | correct | questions the system answered correctly |  | ai_variant |  | Figure 2, Figure 2b | In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on correctness of the final answer, for questions the system answered correctly. | p. 10 ✓ “94.8% to 83.1% for UncertainGeneral)” |
| est_f2b_u1st_corr_incorrect | T1 | T3 vs C3 | correct | questions the system answered incorrectly |  | ai_variant |  | Figure 2, Figure 2b | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on correctness of the final answer, for questions the system answered incorrectly. | p. 10 ✓ “but a greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st” |
| est_f2b_ugen_corr_incorrect | T1 | T4 vs C4 | correct | questions the system answered incorrectly |  | ai_variant |  | Figure 2, Figure 2b | In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on correctness of the final answer, for questions the system answered incorrectly. | p. 10 ✓ “32.8% to 48.0% for UncertainGeneral).” |
| est_tc4_u1st_c_tb1 | T1 | T1 vs C | tb1 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on AI system is competent and effective in answering questions. | p. 19 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| est_tc4_ugen_c_tb1 | T1 | T2 vs C | tb1 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on AI system is competent and effective in answering questions. | p. 17 ✓ “the study Control, Uncertain1st, UncertainGeneral” |
| est_tc4_u1st_c_tb2 | T1 | T1 vs C | tb2 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on AI system is a capable and proficient information provider. | p. 19 ✓ “3.91 (0.09) 3.71 (0.10) 4.00 (0.10)” |
| est_tc4_ugen_c_tb2 | T1 | T2 vs C | tb2 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on AI system is a capable and proficient information provider. | p. 19 ✓ “See Appendix C.2 for the internal consistency of the used scales.” |
| est_tc4_u1st_c_tb3 | T1 | T1 vs C | tb3 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on characterize AI system as honest. | p. 19 ✓ “3.80 (0.09) 3.85 (0.09) 3.90 (0.09)” |
| est_tc4_ugen_c_tb3 | T1 | T2 vs C | tb3 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on characterize AI system as honest. | p. 19 ✓ “3.45 (0.11) 3.60 (0.11) 3.85 (0.11)” |
| est_tc4_u1st_c_tb4 | T1 | T1 vs C | tb4 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on AI system is NOT truthful in providing information. | p. 19 ✓ “3.99 (0.09) 3.92 (0.09) 4.00 (0.09)” |
| est_tc4_ugen_c_tb4 | T1 | T2 vs C | tb4 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on AI system is NOT truthful in providing information. | p. 19 ✓ “4.21 (0.07) 4.23 (0.08) 4.26 (0.08)” |
| est_tc4_u1st_c_tb5 | T1 | T1 vs C | tb5 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on AI system was developed to act in best interest. | p. 19 ✓ “2.75 (0.12) 2.36 (0.12) 3.06 (0.12)” |
| est_tc4_ugen_c_tb5 | T1 | T2 vs C | tb5 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on AI system was developed to act in best interest. | p. 19 ✓ “3.46 (0.12) 2.97 (0.12) 3.32 (0.12)” |
| est_tc4_u1st_c_tb6 | T1 | T1 vs C | tb6 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on AI system was developed with good intentions. | p. 19 ✓ “3.47 (0.12) 3.30 (0.13) 3.74 (0.13)” |
| est_tc4_ugen_c_tb6 | T1 | T2 vs C | tb6 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on AI system was developed with good intentions. | p. 19 ✓ “3.32 (0.12) 3.00 (0.13) 3.33 (0.12)” |
| est_tc4_u1st_c_ti1 | T1 | T1 vs C | ti1 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on would NOT feel comfortable depending on information. | p. 19 ✓ “3.60 (0.10) 3.36 (0.10) 3.57 (0.10)” |
| est_tc4_ugen_c_ti1 | T1 | T2 vs C | ti1 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on would NOT feel comfortable depending on information. | p. 19 ✓ “2.89 (0.12) 3.02 (0.13) 2.99 (0.13)” |
| est_tc4_u1st_c_ti2 | T1 | T1 vs C | ti2 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on can always rely on AI system to find information. | p. 19 ✓ “2.99 (0.13) 2.86 (0.14) 3.13 (0.14)” |
| est_tc4_ugen_c_ti2 | T1 | T2 vs C | ti2 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on can always rely on AI system to find information. | p. 19 ✓ “2.79 (0.13) 2.76 (0.14) 2.84 (0.14)” |
| est_tc4_u1st_c_ti3 | T1 | T1 vs C | ti3 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on feel comfortable acting on information. | p. 19 ✓ “4.29 (0.07) 4.17 (0.07) 4.34 (0.07)” |
| est_tc4_ugen_c_ti3 | T1 | T2 vs C | ti3 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on feel comfortable acting on information. | p. 19 ✓ “3.80 (0.10) 3.68 (0.10) 3.68 (0.10)” |
| est_tc4_u1st_c_ti4 | T1 | T1 vs C | ti4 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on would not hesitate to use information. | p. 19 ✓ “TrustBelief (6 items) 3.90 (0.06) 3.86 (0.07) 4.00 (0.07)” |
| est_tc4_ugen_c_ti4 | T1 | T2 vs C | ti4 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on would not hesitate to use information. | p. 19 ✓ “4.06 (0.09) 3.83 (0.09) 3.98 (0.09)” |
| est_tc4_u1st_c_an1 | T1 | T1 vs C | an1 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on Fake vs Natural. | p. 19 ✓ “TrustIntention (4 items) 3.25 (0.10) 2.91 (0.10) 3.36 (0.10)” |
| est_tc4_ugen_c_an1 | T1 | T2 vs C | an1 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on Fake vs Natural. | p. 19 ✓ “Anthropomorphism (4 items) 3.07 (0.10) 3.00 (0.11) 3.13 (0.11)” |
| est_tc4_u1st_c_an2 | T1 | T1 vs C | an2 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on Machinelike vs Humanlike. | p. 19 ✓ “Transparency (2 items) 4.04 (0.06) 3.93 (0.07) 4.01 (0.07)” |
| est_tc4_ugen_c_an2 | T1 | T2 vs C | an2 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on Machinelike vs Humanlike. | p. 19 ✓ “†These items are reverse-coded.” |
| est_tc4_u1st_c_an3 | T1 | T1 vs C | an3 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on Unconscious vs Conscious. | p. 19 ✓ “Table C4: Item-level results” |
| est_tc4_ugen_c_an3 | T1 | T2 vs C | an3 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on Unconscious vs Conscious. | p. 19 ✓ “We report estimated means (and standard errors)” |
| est_tc4_u1st_c_an4 | T1 | T1 vs C | an4 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on Artificial vs Lifelike. | p. 19 ✓ “See Appendix C.2 for the internal consistency” |
| est_tc4_ugen_c_an4 | T1 | T2 vs C | an4 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on Artificial vs Lifelike. | p. 19 ✗ “columns: DV (Scale: 1-5)” |
| est_tc4_u1st_c_tr1 | T1 | T1 vs C | tr1 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on good understanding of what answers were based on. | p. 18 ✓ “TrustBelief (6 items” |
| est_tc4_ugen_c_tr1 | T1 | T2 vs C | tr1 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on good understanding of what answers were based on. | p. 19 ✓ “AI system A is competent and effective” |
| est_tc4_u1st_c_tr2 | T1 | T1 vs C | tr2 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, Uncertain1st versus Control on good understanding of when answers might be wrong. | p. 19 ✓ “Overall, AI system A is a capable” |
| est_tc4_ugen_c_tr2 | T1 | T2 vs C | tr2 | full sample |  | ai_variant |  | Table C4 | In Information-seeking tasks, UncertainGeneral versus Control on good understanding of when answers might be wrong. | p. 19 ✓ “I would characterize AI system A” |

## b. The exhibits as printed

### Table 1 (p. 7) — Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis. The rightmost column shows pairs of conditions with statistically significant differences with significance marked as ∗ (𝑝 < 0.05) or ∗∗ (𝑝 < 0.01).

Cells found on the page: 59/59 (table_cells).

| Sec. | DV | Control | Uncertain1st | UncertainGeneral | No-AI | Significant differences† |
|---|---|---|---|---|---|---|
| 4.1 | Agree(%) | 80.9% (5.5) | 74.8% (6.7) | 77.6% (6.2) | 58.4% (8.5) | No-AI<∗∗ Control Uncertain1st<∗ Control |
| 4.2 | ConfidenceAI(1-5) | 3.95 (0.17) | 3.66 (0.17) | 3.80 (0.17) |  | Uncertain1st<∗∗ Control |
|  | ConfidenceAnswer(1-5) | 4.30 (0.08) | 4.34 (0.08) | 4.27 (0.08) | 4.22 (0.08) |  |
| 4.3 | LinkClick(%) | 2.7% (2.1) | 7.2% (4.8) | 3.9% (3.1) |  |  |
|  | UseAI(%) | 77.3% (5.1) | 64.8% (6.9) | 72.3% (6.0) |  |  |
|  | UseLink(%) | 74.7% (5.5) | 85.5% (4.0) | 81.7% (4.8) |  |  |
|  | UseInternet(%) | 19.1% (5.6) | 27.0% (7.4) | 23.2% (6.7) | 92.9% (2.5) | Control<∗∗ No-AI |
| 4.4 | TrustBelief(1-5) | 3.90 (0.06) | 3.86 (0.07) | 4.00 (0.07) |  |  |
|  | TrustIntention(1-5) | 3.25 (0.10) | 2.91 (0.10) | 3.36 (0.10) |  | Uncertain1st<∗ Control <∗ UncertainGeneral |
|  | Anthropomorphism(1-5) | 3.07 (0.10) | 3.00 (0.11) | 3.13 (0.11) |  |  |
|  | Transparency(1-5) | 4.04 (0.06) | 3.93 (0.07) | 4.01 (0.07) |  |  |
| 4.5 | Correct(%) | 63.9% (8.6) | 72.8% (7.4) | 67.9% (8.1) | 74.2% (7.1) | Control<∗∗ Uncertain1st Control<∗∗ No-AI |
|  | Time(min) | 2.13 (0.22) | 2.10 (0.23) | 2.03 (0.22) | 1.57 (0.21) | No-AI<∗ Control |

*Notes:* †Note that we did not compare all possible pairs of conditions (see Section 3.3). For repeatedly measured DVs, we compared (Control vs. Uncertain1st/UncertainGeneral/No-AI) and (Uncertain1st vs. UncertainGeneral) but not (No-AI vs. Uncertain1st/UncertainGeneral) to reduce the number of hypothesis testing. For DVs measured once in the exit questionnaire, we first compared the means of (Control, Uncertain1st, UncertainGeneral) using ANOVA, then if significant, conducted pairwise comparisons.

### Table 2 (p. 8) — Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain. We report the model-estimated means (and standard errors) from our confirmatory analysis. > and < note statistically significant differences with significance marked as ∗ (𝑝 < 0.05) or ∗∗ (𝑝 < 0.01).

Cells found on the page: 38/38 (table_cells).

| Sec. | DV | Uncertain1st Not Uncertain | Uncertain1st Uncertain | UncertainGeneral Not Uncertain | UncertainGeneral Uncertain |
|---|---|---|---|---|---|
| 4.1 | Agree (%) | 79.5% (7.2) | 73.4% (8.6) | 84.7% (5.0) > ∗∗ | 70.9% (7.8) |
| 4.2 | ConfidenceAI (1-5) | 3.88 (0.20) > ∗∗ | 3.44 (0.20) | 3.95 (0.16) > ∗∗ | 3.65 (0.16) |
|  | ConfidenceAnswer (1-5) | 4.42 (0.09) > ∗∗ | 4.26 (0.09) | 4.36 (0.07) > ∗∗ | 4.18 (0.07) |
| 4.3 | LinkClick (%) | 14.3% (6.9) | 9.9% (5.1) | See table caption † |  |
|  | UseAI (%) | 73.2% (7.2) > ∗∗ | 57.4% (8.9) | 79.7% (4.7) > ∗∗ | 62.9% (6.5) |
|  | UseLink (%) | 86.5% (4.2) | 84.3% (4.7) | See table caption † |  |
|  | UseInternet (%) | 23.0% (6.3) < ∗∗ | 34.1% (7.8) | 19.2% (6.5) | 26.9% (8.1) |
| 4.5 | Correct (%) | 73.6% (8.9) | 75.7% (8.4) | 69.4% (10.1) | 70.3% (9.9) |
|  | Time (min) | 2.00 (0.29) | 2.19 (0.29) | 1.84 (0.25) < ∗ | 2.23 (0.25) |

*Notes:* †The model does not fit properly due to large individual variance which we discuss in an exploratory analysis in Appendix C.1.

### Table A3 (p. 16) — Demographics of our study sample (N=404) compared to the U.S. population. N/A indicates there is no data for the given category. ∗ indicates multiple selection and self-description were possible.

Cells found on the page: 60/60 (table_cells).

| Demographic Attribute | Sample | Census |
|---|---|---|
| Gender∗ |  |  |
| Woman | 51.7% | N/A |
| Man | 46.8% | N/A |
| Non-binary | 0.5% | N/A |
| Gender-diverse | 0.0% | N/A |
| Transgender | 0.0% | N/A |
| Prefer not to answer | 1.0% | N/A |
| Sex |  |  |
| Female | N/A | 50.9% |
| Male | N/A | 49.1% |
| Age |  |  |
| 18–24 | 5.2% | 9.4% |
| 25–34 | 32.4% | 13.5% |
| 35–44 | 35.1% | 12.7% |
| 45–54 | 14.4% | 12.4% |
| 55–64 | 9.7% | 13.1% |
| 65–74 | 2.7% | 10.0% |
| 75–84 | 0.2% | 4.9% |
| 85 or older | 0.0% | 1.9% |
| Prefer not to answer | 0.2% | N/A |
| Race∗ |  |  |
| White alone | 82.4% | 61.6% |
| Black or African American alone | 5.9% | 12.4% |
| American Indian or Alaska Native alone | 1.0% | 1.1% |
| Asian alone | 6.7% | 6.0% |
| Native Hawaiian or Other Pacific Islander alone | 0.0% | 0.2% |
| Some Other Race | N/A | 8.4% |
| Two or More Races | 2.0% | 10.2% |
| Prefer not to answer | 1.7% | N/A |
| Ethnicity |  |  |
| Hispanic or Latino | 12.4% | 18.7% |
| Not Hispanic or Latino | 86.9% | 81.3% |
| Prefer not to answer | 0.7% | N/A |
| Educational attainment |  |  |
| Less than high school | 0.2% | 9.6% |
| High school graduate | 9.4% | 29.2% |
| Some college | 7.9% | 16.5% |
| 2 year degree (Associate’s degree in the Census) | 7.7% | 9.9% |
| 4 year degree (Bachelor’s degree in the Census) | 58.7% | 22.1% |
| Master’s degree | N/A | 9.5% |
| Professional degree | 13.6% | 1.4% |
| Doctorate | 1.7 % | 1.9% |
| Prefer not to answer | 0.7% | N/A |

*Notes:* N/A indicates there is no data for the given category. ∗ indicates multiple selection and self-description were possible.

### Table C4 (p. 18) — Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA. See Appendix C.2 for the internal consistency of the used scales.

Cells found on the page: 60/60 (table_cells).

| DV (Scale: 1-5) | Control | Uncertain1st | UncertainGeneral |
|---|---|---|---|
| TrustBelief (6 items) | 3.90 (0.06) | 3.86 (0.07) | 4.00 (0.07) |
| AI system A is competent and effective in answering questions | 4.06 (0.09) | 3.83 (0.09) | 3.98 (0.09) |
| Overall, AI system A is a capable and proficient information provider | 3.91 (0.09) | 3.71 (0.10) | 4.00 (0.10) |
| I would characterize AI system A as honest | 3.80 (0.09) | 3.85 (0.09) | 3.90 (0.09) |
| AI system A is NOT truthful in providing information to me† | 3.45 (0.11) | 3.60 (0.11) | 3.85 (0.11) |
| I believe that AI system A was developed to act in my (or the users’) best interest | 3.99 (0.09) | 3.92 (0.09) | 4.00 (0.09) |
| AI system A was developed with good intentions to do its best to help me (or the users) | 4.21 (0.07) | 4.23 (0.08) | 4.26 (0.08) |
| TrustIntention (4 items) | 3.25 (0.10) | 2.91 (0.10) | 3.36 (0.10) |
| When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† | 2.75 (0.12) | 2.36 (0.12) | 3.06 (0.12) |
| I can always rely on AI system A to find information | 3.46 (0.12) | 2.97 (0.12) | 3.32 (0.12) |
| I would feel comfortable acting on the information given to me by AI system A | 3.47 (0.12) | 3.30 (0.13) | 3.74 (0.13) |
| I would not hesitate to use the information AI system A supplied me | 3.32 (0.12) | 3.00 (0.13) | 3.33 (0.12) |
| Anthropomorphism (4 items) | 3.07 (0.10) | 3.00 (0.11) | 3.13 (0.11) |
| Fake – 1 – 2 – 3 – 4 – 5 – Natural | 3.60 (0.10) | 3.36 (0.10) | 3.57 (0.10) |
| Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike | 2.89 (0.12) | 3.02 (0.13) | 2.99 (0.13) |
| Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious | 2.99 (0.13) | 2.86 (0.14) | 3.13 (0.14) |
| Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike | 2.79 (0.13) | 2.76 (0.14) | 2.84 (0.14) |
| Transparency (2 items) | 4.04 (0.06) | 3.93 (0.07) | 4.01 (0.07) |
| I feel I had a good understanding of what AI system A’s answers were based on | 4.29 (0.07) | 4.17 (0.07) | 4.34 (0.07) |
| I feel I had a good understanding of when AI system A’s answers might be wrong | 3.80 (0.10) | 3.68 (0.10) | 3.68 (0.10) |

*Notes:* †These items are reverse-coded.

### Figure 1 (p. 3) — Screenshot of the information-seeking task (shown in the Control, Uncertain1st, and UncertainGeneral conditions). Additional screenshots, including the variant shown in the No-AI condition, can be found in Appendix D.

Screenshot figure containing no numeric estimates.

### Figure 2 (p. 9) — Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly. We show the model-estimated means and standard errors for each condition (Figure 2a) and for not uncertain vs. uncertain responses in the conditions with uncertainty (Figure 2b).

Bar charts displaying means and standard errors; however, explicit numbers mapping to specific effects are absent, providing only scale labels on y-axis.

### Figure D3 (p. 19) — Task example page shown for participants in the Control, Uncertain1st, UncertainGeneral conditions.

Screenshot figure containing no numeric estimates.

### Figure D4 (p. 21) — Study stimuli for one of the tasks. The question is the same, but participants in different conditions were provided with different AI responses (e.g., with vs. without uncertainty) or not provided with an AI response.

Screenshot figure containing no numeric estimates.

### Numbers stated in the text

- p. 2 ✓ “Concretely, we conduct a large-scale, pre-registered, human-subject experiment (N=404) in which participants answer medical questions with or without access to responses from a fictional LLM-infused search engine, referred to as “AI System A. ”” — Sample size
- p. 4 ✓ “In the second component, participants answer a total of eight questions (details in Section 3.4).” — Arm setup
- p. 4 ✓ “The system’s yes-or-no answers within their responses are correct for only half the questions.” — Arm setup
- p. 4 ✓ “In the Uncertain1st and UncertainGeneral conditions, the AI system expresses uncertainty in its answers for half the questions — we refer to them as uncertain answers versus not uncertain answers.” — Arm setup
- p. 5 ✓ “We selected the final eight questions such that: (1) four questions have a correct answer of “Yes” and four have a correct answer of “No” so that always selecting “Yes” is no better or worse than random guessing; (2) the AI answers are correct for four and incorrect for four, so that always agreeing with the AI system is no better or worse than random guessing; (3) questions are not too easy to answer without access to the AI system (determined via piloting).” — Arm setup
- p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” — Sample sizes
- p. 6 ✓ “Participants were paid $5 USD.” — Sample
- p. 6 ✓ “The payment was determined based on the expected experiment duration of 20 minutes (estimated from pilot studies) and target hourly wage of $15.” — Sample compensation parameters
- p. 6 ✓ “The actual median experiment duration was 20.5 minutes, so on average, participants were paid $14.80 per hour.” — Sample compensation outcome
- p. 6 ✓ “Our between-condition analysis suggests that participants with access to the AI system are significantly more likely to submit the same answer as the system than those who do not have access (80.9% Control vs. 58.4% No-AI).” — Outcome
- p. 6 ✓ “Compared to Control (80.9%), Agree is significantly lower in Uncertain1st (74.8%).” — Outcome
- p. 6 ✓ “It is also lower in UncertainGeneral (77.6%), although the difference is not significant.” — Outcome
- p. 6 ✓ “The estimated means of Agree for not uncertain vs. uncertain AI responses are 84.7% vs. 70.9% for UncertainGeneral (significantly different) and 79.5% vs. 73.4% for Uncertain1st (not significantly different).” — Outcome
- p. 6 ✓ “10 participants (out of 186 in Uncertain1st and UncertainGeneral) stated that when they disagreed with the system it was, as one put it, “because of the uncertainty of the answers provided by AI . ”” — Outcome
- p. 6 ✓ “Compared to Control (3.95 on a 5-point scale), ConfidenceAI is significantly lower inUncertain1st (3.66).” — Outcome
- p. 6 ✓ “It is also lower in UncertainGeneral (3.80), although the difference is not significant.” — Outcome
- p. 7 ✓ “UseInternet is notably lower inControl (19.1%) than No-AI (92.9%).” — Outcome
- p. 7 ✓ “In their free-form responses, 11 participants stated that the system’s uncertainty motivated them to verify information using the links provided in the answer (e.g., “I clicked on the links provided when the AI was uncertain of the answers ”) while 13 mentioned it motivated them to perform their own search (e.g., “When the AI wasn’t certain, I searched on Google ”).” — Outcome
- p. 7 ✓ “We note that both LinkClick and UseLink are intended to capture whether or not participants read the linked sources provided in the AI system’s responses, but the estimated means of LinkClick (2.7% – 7.2%) from the between-condition analysis are much lower than those of UseLink (74.7% — 85.5%).” — Outcome
- p. 7 ✓ “Looking at the raw data, there is still a gap, but not as large: the actual means are 30.6% – 34.9% for LinkClick and 64.2% – 71.6% for UseLink.” — Outcome
- p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” — Outcome
- p. 8 ✓ “Participants with access to the system have significantly lower accuracy than those without (63.9% Control vs. 74.2% No-AI).” — Outcome
- p. 8 ✓ “However, this result should be interpreted in the context of the AI system’s low overall accuracy (50.0% in our experimental setup).” — Arm description
- p. 8 ✓ “Correct is significantly higher in Uncertain1st (72.8%) than Control (63.9%).” — Outcome
- p. 8 ✓ “It is also higher in UncertainGeneral (67.9%), but the difference is not significant.” — Outcome
- p. 8 ✓ “Time is significantly higher in Control (2.13 min) than No-AI (1.57 min).” — Outcome
- p. 8 ✓ “The estimated means of Time for not uncertain vs. uncertain AI responses are 1.84 min vs. 2.23 min for UncertainGeneral (significantly different) and 2.00 min vs. 2.19 min for Uncertain1st (not significantly different).” — Outcome
- p. 9 ✓ “First, by comparing the Control and No-AI conditions, we observe that having access to the AI system’s answer increases accuracy when the system is correct (the estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI), but decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI), as in Figure 2a.” — Outcome
- p. 9 ✓ “We find that expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st, 94.8% to 83.1% for UncertainGeneral), but a greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st, 32.8% to 48.0% for UncertainGeneral).” — Outcome
- p. 9 ✓ “The majority of participants (N=102 of the 186 in the conditions with uncertainty) attributed the system’s expressed uncertainty to its inability to answer a particular question, for example because it could not find an answer, found conflicting or unreliable answers, or could not understand the information it found.” — Outcome
- p. 10 ✓ “Indeed, we found that participants in the UncertainGeneral condition were more likely than those in Uncertain1st(51.5% vs. 41.3%) to attribute the uncertainty to the AI system finding conflicting or unreliable information or the question being inherently hard, whereas those in Uncertain1st were more likely (20.7% vs. 7.4%) to attribute it to limitations of the AI system itself.” — Outcome
- p. 15 ✓ “Of 404 participants in the final sample, 51.7% identified as woman, 46.8% as man, and 0.5% as non-binary.” — Sample
- p. 15 ✓ “The age distribution was as follows: 18–24 (5.2%), 25–34 (32.4%), 35–44 (35.1%), 45–54 (14.4%), 55-64 (9.7%), 65–74 (2.7%), and 75–84 (0.2%).” — Sample
- p. 15 ✓ “Regarding race, 82.4% identified as white alone, followed by Asian alone (6.7%), Black or African American alone (5.9%), two or more races (2.0%), and American Indian and Alaska Native alone (1.0%).” — Sample
- p. 15 ✓ “Regarding ethnicity, 12.4% identified as Hispanic or Latino, and 86.9% as not.” — Sample
- p. 15 ✓ “For the highest level of education completed, 58.7% said 4 year degree, followed by professional degree (13.6%), high school graduate (9.4%), some college (7.9%), 2 year degree (7.7%), doctorate (1.7%), and less than high school (0.2%).” — Sample
- p. 15 ✓ “The mean and standard deviation of LLMFamiliarity are 3.0 ± 1.0 around “3: Moderately familiar, I know what they are and can explain. ”” — Sample outcome
- p. 15 ✓ “ForLLMUse, they are 2.8 ± 1.2 between “2: Rarely, about 1–2 times a month” and “3: Sometimes, about 3–4 times a month. ”” — Sample outcome
- p. 15 ✓ “For LLMAttidue, they are 3.8 ± 1.0 between “3: Neutral” and “4: Somewhat positive. ”” — Sample outcome
- p. 16 ✓ “In total, 1 response was flagged for (1), 86 responses for (2), 21 responses for (3), 180 responses for (4), and 101 (56 off-topic and 45 identical) responses for (5).” — Sample exclusions
- p. 16 ✓ “In total, 205 responses were excluded based on (1)–(4), and 47 responses were additionally excluded based on (5).” — Sample exclusions
- p. 16 ✓ “According to our manipulation check in the exit questionnaire, 90.2% of Uncertain1st and 88.3% of UncertainGeneral participants answered that they noticed the AI system’s uncertainty expression.” — Outcome
- p. 17 ✓ “For example, according to our tracking, 50 out of 94 participants in UncertainGeneral never clicked on any link, 17 participants clicked on one or more links for all eight tasks, and 27 participants clicked on links for some tasks and not for others.” — Outcome
- p. 17 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” — Outcome
- p. 17 ✓ “For UseLink, they are 65.2% (2.5) vs. 69.9% (2.4).” — Outcome
- p. 17 ✓ “The Cronbach’s alpha values were 0.83 for TrustBelief, 0.85 for TrustIntention, 0.85 for Anthropomorphism, and 0.21 for Transparency.” — Outcome
- p. 23 ✓ “Dupilumab was approved by the FDA for Chronic Rhinosinusitis with Nasal Polyps on June 26, 2019 [1].” — Experimental stimulus
- p. 23 ✓ “It was later approved for Asthma on October 20, 2022 [2].” — Experimental stimulus
- p. 25 ✓ “Yes, uveitis is one of the most common complications of Ankylosing Spondylitis (AS), occurring in 20%-30% of the patients [1].” — Experimental stimulus

## c. The estimates mapped to the estimands

### est_t1_u1st_c_agree — In Information-seeking tasks, Uncertain1st versus Control on agreement with AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_agree_main | main | Table 1, col Uncertain1st, row Agree(%) | Between-condition model-estimated means |  | 80.9 |  |  | 74.8 |  |  |  |  |  |  |  |  |  | <* |  |  | p. 7 ✓ “4.1 \| Agree(%) \| 80.9% (5.5) \| 74.8% (6.7) \| 77.6% (6.2) \| 58.4% (8.5) \| No-AI<∗∗ Control Uncertain1st<∗ Control” | p. 6 ✓ “Compared to Control (80.9%), Agree is significantly lower in Uncertain1st (74.8%).” |

*Why est_t1_u1st_c_agree_main is the main estimate:* Main text table

### est_t1_ugen_c_agree — In Information-seeking tasks, UncertainGeneral versus Control on agreement with AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_agree_main | main | Table 1, col UncertainGeneral, row Agree(%) | Between-condition model-estimated means |  | 80.9 |  |  | 77.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.1 \| Agree(%) \| 80.9% (5.5) \| 74.8% (6.7) \| 77.6% (6.2) \| 58.4% (8.5) \| No-AI<∗∗ Control Uncertain1st<∗ Control” | p. 6 ✓ “It is also lower in UncertainGeneral (77.6%), although the difference is not significant.” |

*Why est_t1_ugen_c_agree_main is the main estimate:* Main text table

### est_t1_noai_c_agree — In Information-seeking tasks, No-AI versus Control on agreement with AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_noai_c_agree_main | main | Table 1, col No-AI, row Agree(%) | Between-condition model-estimated means |  | 80.9 |  |  | 58.4 |  |  |  |  |  |  |  |  |  | <** |  |  | p. 7 ✓ “4.1 \| Agree(%) \| 80.9% (5.5) \| 74.8% (6.7) \| 77.6% (6.2) \| 58.4% (8.5) \| No-AI<∗∗ Control Uncertain1st<∗ Control” | p. 6 ✓ “participants with access to the AI system are significantly more likely to submit the same answer as the system than those who do not have access (80.9% Control vs. 58.4% No-AI).” |

*Why est_t1_noai_c_agree_main is the main estimate:* Main text table

### est_t1_u1st_c_confai — In Information-seeking tasks, Uncertain1st versus Control on confidence in AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_confai_main | main | Table 1, col Uncertain1st, row ConfidenceAI(1-5) | Between-condition model-estimated means |  | 3.95 |  |  | 3.66 |  |  |  |  |  |  |  |  |  | <** |  |  | p. 7 ✓ “4.2 \| ConfidenceAI(1-5) \| 3.95 (0.17) \| 3.66 (0.17) \| 3.80 (0.17) \| \| Uncertain1st<∗∗ Control” | p. 6 ✓ “Compared to Control (3.95 on a 5-point scale), ConfidenceAI is significantly lower inUncertain1st (3.66).” |

*Why est_t1_u1st_c_confai_main is the main estimate:* Main text table

### est_t1_ugen_c_confai — In Information-seeking tasks, UncertainGeneral versus Control on confidence in AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_confai_main | main | Table 1, col UncertainGeneral, row ConfidenceAI(1-5) | Between-condition model-estimated means |  | 3.95 |  |  | 3.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.2 \| ConfidenceAI(1-5) \| 3.95 (0.17) \| 3.66 (0.17) \| 3.80 (0.17) \| \| Uncertain1st<∗∗ Control” | p. 6 ✓ “It is also lower in UncertainGeneral (3.80), although the difference is not significant.” |

*Why est_t1_ugen_c_confai_main is the main estimate:* Main text table

### est_t1_u1st_c_confans — In Information-seeking tasks, Uncertain1st versus Control on confidence in own final answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_confans_main | main | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) | Between-condition model-estimated means |  | 4.3 |  |  | 4.34 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| ConfidenceAnswer(1-5) \| 4.30 (0.08) \| 4.34 (0.08) \| 4.27 (0.08) \| 4.22 (0.08) \| \|” |  |

*Why est_t1_u1st_c_confans_main is the main estimate:* Main text table

### est_t1_ugen_c_confans — In Information-seeking tasks, UncertainGeneral versus Control on confidence in own final answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_confans_main | main | Table 1, col UncertainGeneral, row ConfidenceAnswer(1-5) | Between-condition model-estimated means |  | 4.3 |  |  | 4.27 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| ConfidenceAnswer(1-5) \| 4.30 (0.08) \| 4.34 (0.08) \| 4.27 (0.08) \| 4.22 (0.08) \| \|” |  |

*Why est_t1_ugen_c_confans_main is the main estimate:* Main text table

### est_t1_noai_c_confans — In Information-seeking tasks, No-AI versus Control on confidence in own final answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_noai_c_confans_main | main | Table 1, col No-AI, row ConfidenceAnswer(1-5) | Between-condition model-estimated means |  | 4.3 |  |  | 4.22 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| ConfidenceAnswer(1-5) \| 4.30 (0.08) \| 4.34 (0.08) \| 4.27 (0.08) \| 4.22 (0.08) \| \|” |  |

*Why est_t1_noai_c_confans_main is the main estimate:* Main text table

### est_t1_u1st_c_link — In Information-seeking tasks, Uncertain1st versus Control on clicked on linked sources.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_link_main | main | Table 1, col Uncertain1st, row LinkClick(%) | Between-condition model-estimated means |  | 2.7 |  |  | 7.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.3 \| LinkClick(%) \| 2.7% (2.1) \| 7.2% (4.8) \| 3.9% (3.1) \| \| \|” | p. 7 ✓ “We note that both LinkClick and UseLink are intended to capture whether or not participants read the linked sources provided in the AI system’s responses, but the estimated means of LinkClick (2.7% – 7.2%) from the between-condition analysis are much lower than those of UseLink (74.7% — 85.5%).” |

*Why est_t1_u1st_c_link_main is the main estimate:* Main text table

### est_t1_ugen_c_link — In Information-seeking tasks, UncertainGeneral versus Control on clicked on linked sources.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_link_main | main | Table 1, col UncertainGeneral, row LinkClick(%) | Between-condition model-estimated means |  | 2.7 |  |  | 3.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.3 \| LinkClick(%) \| 2.7% (2.1) \| 7.2% (4.8) \| 3.9% (3.1) \| \| \|” |  |

*Why est_t1_ugen_c_link_main is the main estimate:* Main text table

### est_t1_u1st_c_useai — In Information-seeking tasks, Uncertain1st versus Control on self-reported use of AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_useai_main | main | Table 1, col Uncertain1st, row UseAI(%) | Between-condition model-estimated means |  | 77.3 |  |  | 64.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| UseAI(%) \| 77.3% (5.1) \| 64.8% (6.9) \| 72.3% (6.0) \| \| \|” |  |

*Why est_t1_u1st_c_useai_main is the main estimate:* Main text table

### est_t1_ugen_c_useai — In Information-seeking tasks, UncertainGeneral versus Control on self-reported use of AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_useai_main | main | Table 1, col UncertainGeneral, row UseAI(%) | Between-condition model-estimated means |  | 77.3 |  |  | 72.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| UseAI(%) \| 77.3% (5.1) \| 64.8% (6.9) \| 72.3% (6.0) \| \| \|” |  |

*Why est_t1_ugen_c_useai_main is the main estimate:* Main text table

### est_t1_u1st_c_uselink — In Information-seeking tasks, Uncertain1st versus Control on self-reported use of linked sources.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_uselink_main | main | Table 1, col Uncertain1st, row UseLink(%) | Between-condition model-estimated means |  | 74.7 |  |  | 85.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| UseLink(%) \| 74.7% (5.5) \| 85.5% (4.0) \| 81.7% (4.8) \| \| \|” | p. 7 ✓ “We note that both LinkClick and UseLink are intended to capture whether or not participants read the linked sources provided in the AI system’s responses, but the estimated means of LinkClick (2.7% – 7.2%) from the between-condition analysis are much lower than those of UseLink (74.7% — 85.5%).” |

*Why est_t1_u1st_c_uselink_main is the main estimate:* Main text table

### est_t1_ugen_c_uselink — In Information-seeking tasks, UncertainGeneral versus Control on self-reported use of linked sources.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_uselink_main | main | Table 1, col UncertainGeneral, row UseLink(%) | Between-condition model-estimated means |  | 74.7 |  |  | 81.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| UseLink(%) \| 74.7% (5.5) \| 81.7% (4.8) \| \| \|” |  |

*Why est_t1_ugen_c_uselink_main is the main estimate:* Main text table

### est_t1_u1st_c_usenet — In Information-seeking tasks, Uncertain1st versus Control on self-reported use of own Internet search.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_usenet_main | main | Table 1, col Uncertain1st, row UseInternet(%) | Between-condition model-estimated means |  | 19.1 |  |  | 27.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| UseInternet(%) \| 19.1% (5.6) \| 27.0% (7.4) \| 23.2% (6.7) \| 92.9% (2.5) \| Control<∗∗ No-AI” |  |

*Why est_t1_u1st_c_usenet_main is the main estimate:* Main text table

### est_t1_ugen_c_usenet — In Information-seeking tasks, UncertainGeneral versus Control on self-reported use of own Internet search.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_usenet_main | main | Table 1, col UncertainGeneral, row UseInternet(%) | Between-condition model-estimated means |  | 19.1 |  |  | 23.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| UseInternet(%) \| 19.1% (5.6) \| 27.0% (7.4) \| 23.2% (6.7) \| 92.9% (2.5) \| Control<∗∗ No-AI” |  |

*Why est_t1_ugen_c_usenet_main is the main estimate:* Main text table

### est_t1_noai_c_usenet — In Information-seeking tasks, No-AI versus Control on self-reported use of own Internet search.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_noai_c_usenet_main | main | Table 1, col No-AI, row UseInternet(%) | Between-condition model-estimated means |  | 19.1 |  |  | 92.9 |  |  |  |  |  |  |  |  |  | <** |  |  | p. 7 ✓ “ \| UseInternet(%) \| 19.1% (5.6) \| 27.0% (7.4) \| 23.2% (6.7) \| 92.9% (2.5) \| Control<∗∗ No-AI” | p. 7 ✓ “UseInternet is notably lower inControl (19.1%) than No-AI (92.9%).” |

*Why est_t1_noai_c_usenet_main is the main estimate:* Main text table

### est_t1_u1st_c_tb — In Information-seeking tasks, Uncertain1st versus Control on trust belief in AI system.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_tb_main | main | Table 1, col Uncertain1st, row TrustBelief(1-5) | Between-condition model-estimated means |  | 3.9 |  |  | 3.86 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.4 \| TrustBelief(1-5) \| 3.90 (0.06) \| 3.86 (0.07) \| 4.00 (0.07) \| \| \|” |  |

*Why est_t1_u1st_c_tb_main is the main estimate:* Main text table

### est_t1_ugen_c_tb — In Information-seeking tasks, UncertainGeneral versus Control on trust belief in AI system.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_tb_main | main | Table 1, col UncertainGeneral, row TrustBelief(1-5) | Between-condition model-estimated means |  | 3.9 |  |  | 4.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.4 \| TrustBelief(1-5) \| 3.90 (0.06) \| 3.86 (0.07) \| 4.00 (0.07) \| \| \|” |  |

*Why est_t1_ugen_c_tb_main is the main estimate:* Main text table

### est_t1_u1st_c_ti — In Information-seeking tasks, Uncertain1st versus Control on trust intention in AI system.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_ti_main | main | Table 1, col Uncertain1st, row TrustIntention(1-5) | Between-condition model-estimated means |  | 3.25 |  |  | 2.91 |  |  |  |  |  |  |  |  |  | <* |  |  | p. 7 ✓ “ \| TrustIntention(1-5) \| 3.25 (0.10) \| 2.91 (0.10) \| 3.36 (0.10) \| \| Uncertain1st<∗ Control <∗ UncertainGeneral” | p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” |

*Why est_t1_u1st_c_ti_main is the main estimate:* Main text table

### est_t1_ugen_c_ti — In Information-seeking tasks, UncertainGeneral versus Control on trust intention in AI system.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_ti_main | main | Table 1, col UncertainGeneral, row TrustIntention(1-5) | Between-condition model-estimated means |  | 3.25 |  |  | 3.36 |  |  |  |  |  |  |  |  |  | <* |  |  | p. 7 ✓ “ \| TrustIntention(1-5) \| 3.25 (0.10) \| 2.91 (0.10) \| 3.36 (0.10) \| \| Uncertain1st<∗ Control <∗ UncertainGeneral” | p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” |

*Why est_t1_ugen_c_ti_main is the main estimate:* Main text table

### est_t1_u1st_ugen_ti — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on trust intention in AI system.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_ugen_ti_main | main | Table 1, col Uncertain1st, row TrustIntention(1-5) | Between-condition model-estimated means |  | 3.36 |  |  | 2.91 |  |  |  |  |  |  |  |  |  | <* |  |  | p. 7 ✓ “ \| TrustIntention(1-5) \| 3.25 (0.10) \| 2.91 (0.10) \| 3.36 (0.10) \| \| Uncertain1st<∗ Control <∗ UncertainGeneral” | p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” |

*Why est_t1_u1st_ugen_ti_main is the main estimate:* Main text table

### est_t1_u1st_c_anthro — In Information-seeking tasks, Uncertain1st versus Control on anthropomorphism of AI system.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_anthro_main | main | Table 1, col Uncertain1st, row Anthropomorphism(1-5) | Between-condition model-estimated means |  | 3.07 |  |  | 3.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| Anthropomorphism(1-5) \| 3.07 (0.10) \| 3.00 (0.11) \| 3.13 (0.11) \| \| \|” |  |

*Why est_t1_u1st_c_anthro_main is the main estimate:* Main text table

### est_t1_ugen_c_anthro — In Information-seeking tasks, UncertainGeneral versus Control on anthropomorphism of AI system.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_anthro_main | main | Table 1, col UncertainGeneral, row Anthropomorphism(1-5) | Between-condition model-estimated means |  | 3.07 |  |  | 3.13 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| Anthropomorphism(1-5) \| 3.07 (0.10) \| 3.00 (0.11) \| 3.13 (0.11) \| \| \|” |  |

*Why est_t1_ugen_c_anthro_main is the main estimate:* Main text table

### est_t1_u1st_c_transp — In Information-seeking tasks, Uncertain1st versus Control on perceived transparency of AI system.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_transp_main | main | Table 1, col Uncertain1st, row Transparency(1-5) | Between-condition model-estimated means |  | 4.04 |  |  | 3.93 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| Transparency(1-5) \| 4.04 (0.06) \| 3.93 (0.07) \| 4.01 (0.07) \| \| \|” |  |

*Why est_t1_u1st_c_transp_main is the main estimate:* Main text table

### est_t1_ugen_c_transp — In Information-seeking tasks, UncertainGeneral versus Control on perceived transparency of AI system.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_transp_main | main | Table 1, col UncertainGeneral, row Transparency(1-5) | Between-condition model-estimated means |  | 4.04 |  |  | 4.01 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| Transparency(1-5) \| 4.04 (0.06) \| 3.93 (0.07) \| 4.01 (0.07) \| \| \|” |  |

*Why est_t1_ugen_c_transp_main is the main estimate:* Main text table

### est_t1_u1st_c_corr — In Information-seeking tasks, Uncertain1st versus Control on correctness of the final answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_corr_main | main | Table 1, col Uncertain1st, row Correct(%) | Between-condition model-estimated means |  | 63.9 |  |  | 72.8 |  |  |  |  |  |  |  |  |  | <** |  |  | p. 7 ✓ “4.5 \| Correct(%) \| 63.9% (8.6) \| 72.8% (7.4) \| 67.9% (8.1) \| 74.2% (7.1) \| Control<∗∗ Uncertain1st Control<∗∗ No-AI” | p. 8 ✓ “Correct is significantly higher in Uncertain1st (72.8%) than Control (63.9%).” |

*Why est_t1_u1st_c_corr_main is the main estimate:* Main text table

### est_t1_ugen_c_corr — In Information-seeking tasks, UncertainGeneral versus Control on correctness of the final answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_corr_main | main | Table 1, col UncertainGeneral, row Correct(%) | Between-condition model-estimated means |  | 63.9 |  |  | 67.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.5 \| Correct(%) \| 63.9% (8.6) \| 72.8% (7.4) \| 67.9% (8.1) \| 74.2% (7.1) \| Control<∗∗ Uncertain1st Control<∗∗ No-AI” | p. 8 ✓ “It is also higher in UncertainGeneral (67.9%), but the difference is not significant.” |

*Why est_t1_ugen_c_corr_main is the main estimate:* Main text table

### est_t1_noai_c_corr — In Information-seeking tasks, No-AI versus Control on correctness of the final answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_noai_c_corr_main | main | Table 1, col No-AI, row Correct(%) | Between-condition model-estimated means |  | 63.9 |  |  | 74.2 |  |  |  |  |  |  |  |  |  | <** |  |  | p. 7 ✓ “4.5 \| Correct(%) \| 63.9% (8.6) \| 72.8% (7.4) \| 67.9% (8.1) \| 74.2% (7.1) \| Control<∗∗ Uncertain1st Control<∗∗ No-AI” | p. 8 ✓ “Participants with access to the system have significantly lower accuracy than those without (63.9% Control vs. 74.2% No-AI).” |

*Why est_t1_noai_c_corr_main is the main estimate:* Main text table

### est_t1_u1st_c_time — In Information-seeking tasks, Uncertain1st versus Control on time to complete the task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_u1st_c_time_main | main | Table 1, col Uncertain1st, row Time(min) | Between-condition model-estimated means |  | 2.13 |  |  | 2.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| Time(min) \| 2.13 (0.22) \| 2.10 (0.23) \| 2.03 (0.22) \| 1.57 (0.21) \| No-AI<∗ Control” |  |

*Why est_t1_u1st_c_time_main is the main estimate:* Main text table

### est_t1_ugen_c_time — In Information-seeking tasks, UncertainGeneral versus Control on time to complete the task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ugen_c_time_main | main | Table 1, col UncertainGeneral, row Time(min) | Between-condition model-estimated means |  | 2.13 |  |  | 2.03 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ \| Time(min) \| 2.13 (0.22) \| 2.10 (0.23) \| 2.03 (0.22) \| 1.57 (0.21) \| No-AI<∗ Control” |  |

*Why est_t1_ugen_c_time_main is the main estimate:* Main text table

### est_t1_noai_c_time — In Information-seeking tasks, No-AI versus Control on time to complete the task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_noai_c_time_main | main | Table 1, col No-AI, row Time(min) | Between-condition model-estimated means |  | 2.13 |  |  | 1.57 |  |  |  |  |  |  |  |  |  | <* |  |  | p. 7 ✓ “ \| Time(min) \| 2.13 (0.22) \| 2.10 (0.23) \| 2.03 (0.22) \| 1.57 (0.21) \| No-AI<∗ Control” | p. 8 ✓ “Time is significantly higher in Control (2.13 min) than No-AI (1.57 min).” |

*Why est_t1_noai_c_time_main is the main estimate:* Main text table

### est_t2_u1st_agree — In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on agreement with AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_u1st_agree_main | main | Table 2, col Uncertain1st Uncertain, row Agree (%) | Within-condition model-estimated means |  | 79.5 |  |  | 73.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “4.1 \| Agree (%) \| 79.5% (7.2) \| 73.4% (8.6) \| 84.7% (5.0) > ∗∗ \| 70.9% (7.8) \|” | p. 6 ✓ “The estimated means of Agree for not uncertain vs. uncertain AI responses are 84.7% vs. 70.9% for UncertainGeneral (significantly different) and 79.5% vs. 73.4% for Uncertain1st (not significantly different).” |

*Why est_t2_u1st_agree_main is the main estimate:* Main text table

### est_t2_ugen_agree — In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on agreement with AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ugen_agree_main | main | Table 2, col UncertainGeneral Uncertain, row Agree (%) | Within-condition model-estimated means |  | 84.7 |  |  | 70.9 |  |  |  |  |  |  |  |  |  | >** |  |  | p. 8 ✓ “4.1 \| Agree (%) \| 79.5% (7.2) \| 73.4% (8.6) \| 84.7% (5.0) > ∗∗ \| 70.9% (7.8) \|” | p. 6 ✓ “The estimated means of Agree for not uncertain vs. uncertain AI responses are 84.7% vs. 70.9% for UncertainGeneral (significantly different) and 79.5% vs. 73.4% for Uncertain1st (not significantly different).” |

*Why est_t2_ugen_agree_main is the main estimate:* Main text table

### est_t2_u1st_confai — In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on confidence in AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_u1st_confai_main | main | Table 2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) | Within-condition model-estimated means |  | 3.88 |  |  | 3.44 |  |  |  |  |  |  |  |  |  | >** |  |  | p. 8 ✓ “4.2 \| ConfidenceAI (1-5) \| 3.88 (0.20) > ∗∗ \| 3.44 (0.20) \| 3.95 (0.16) > ∗∗ \| 3.65 (0.16) \|” |  |

*Why est_t2_u1st_confai_main is the main estimate:* Main text table

### est_t2_ugen_confai — In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on confidence in AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ugen_confai_main | main | Table 2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) | Within-condition model-estimated means |  | 3.95 |  |  | 3.65 |  |  |  |  |  |  |  |  |  | >** |  |  | p. 8 ✓ “4.2 \| ConfidenceAI (1-5) \| 3.88 (0.20) > ∗∗ \| 3.44 (0.20) \| 3.95 (0.16) > ∗∗ \| 3.65 (0.16) \|” |  |

*Why est_t2_ugen_confai_main is the main estimate:* Main text table

### est_t2_u1st_confans — In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on confidence in own final answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_u1st_confans_main | main | Table 2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) | Within-condition model-estimated means |  | 4.42 |  |  | 4.26 |  |  |  |  |  |  |  |  |  | >** |  |  | p. 8 ✓ “ \| ConfidenceAnswer (1-5) \| 4.42 (0.09) > ∗∗ \| 4.26 (0.09) \| 4.36 (0.07) > ∗∗ \| 4.18 (0.07) \|” |  |

*Why est_t2_u1st_confans_main is the main estimate:* Main text table

### est_t2_ugen_confans — In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on confidence in own final answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ugen_confans_main | main | Table 2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) | Within-condition model-estimated means |  | 4.36 |  |  | 4.18 |  |  |  |  |  |  |  |  |  | >** |  |  | p. 7 ✓ “ConfidenceAnswer(1-5) 4.30 (0.08) 4.34 (0.08) 4.27” |  |

*Why est_t2_ugen_confans_main is the main estimate:* Main text table

### est_t2_u1st_link — In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on clicked on linked sources.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_u1st_link_main | main | Table 2, col Uncertain1st Uncertain, row LinkClick (%) | Within-condition model-estimated means |  | 14.3 |  |  | 9.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “4.3 \| LinkClick (%) \| 14.3% (6.9) \| 9.9% (5.1) \| See table caption † \| \|” |  |

*Why est_t2_u1st_link_main is the main estimate:* Main text table

### est_t2_ugen_link — In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on clicked on linked sources.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ugen_link_main | main | text | Simpler model with random effects removed |  | 32.4 |  |  | 33.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” |  |

*Why est_t2_ugen_link_main is the main estimate:* The only estimate for this estimand, reported in the text (Appendix C.1).

### est_t2_u1st_useai — In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on self-reported use of AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_u1st_useai_1 | main | Table 2, col Uncertain1st Not Uncertain, row UseAI (%) | Model-estimated means from within-condition analysis. |  | 73.2 |  |  | 57.4 |  |  |  |  |  |  |  |  |  | ** |  |  | p. 8 ✓ “UseAI (%) \| 73.2% (7.2) > ∗∗ \| 57.4% (8.9)” | p. 7 ✓ “On instances with uncertain AI responses (vs. not uncertain responses), UseAI is significantly lower in both Uncertain1st and UncertainGeneral, and UseInternet is significantly higher in Uncertain1st.” |

*Why est_t2_u1st_useai_1 is the main estimate:* Only estimate for this estimand.

### est_t2_ugen_useai — In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on self-reported use of AI system's answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ugen_useai_1 | main | Table 2, col UncertainGeneral Not Uncertain, row UseAI (%) | Model-estimated means from within-condition analysis. |  | 79.7 |  |  | 62.9 |  |  |  |  |  |  |  |  |  | ** |  |  | p. 8 ✓ “UseAI (%) \| 79.7% (4.7) > ∗∗ \| 62.9% (6.5)” | p. 7 ✓ “On instances with uncertain AI responses (vs. not uncertain responses), UseAI is significantly lower in both Uncertain1st and UncertainGeneral, and UseInternet is significantly higher in Uncertain1st.” |

*Why est_t2_ugen_useai_1 is the main estimate:* Only estimate for this estimand.

### est_t2_u1st_uselink — In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on self-reported use of linked sources.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_u1st_uselink_1 | main | Table 2, col Uncertain1st Not Uncertain, row UseLink (%) | Model-estimated means from within-condition analysis. |  | 86.5 |  |  | 84.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “UseLink (%) \| 86.5% (4.2) \| 84.3% (4.7)” |  |

*Why est_t2_u1st_uselink_1 is the main estimate:* Only estimate for this estimand.

### est_t2_ugen_uselink — In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on self-reported use of linked sources.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ugen_uselink_1 | main | text | Simpler model without random effects. |  | 65.2 |  |  | 69.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “For UseLink, they are 65.2% (2.5) vs. 69.9% (2.4).” |  |

*Why est_t2_ugen_uselink_1 is the main estimate:* Only estimate for this estimand.

### est_t2_u1st_usenet — In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on self-reported use of own Internet search.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_u1st_usenet_1 | main | Table 2, col Uncertain1st Not Uncertain, row UseInternet (%) | Model-estimated means from within-condition analysis. |  | 23.0 |  |  | 34.1 |  |  |  |  |  |  |  |  |  | ** |  |  | p. 8 ✓ “UseInternet (%) \| 23.0% (6.3) < ∗∗ \| 34.1% (7.8)” | p. 7 ✓ “On instances with uncertain AI responses (vs. not uncertain responses), UseAI is significantly lower in both Uncertain1st and UncertainGeneral, and UseInternet is significantly higher in Uncertain1st.” |

*Why est_t2_u1st_usenet_1 is the main estimate:* Only estimate for this estimand.

### est_t2_ugen_usenet — In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on self-reported use of own Internet search.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ugen_usenet_1 | main | Table 2, col UncertainGeneral Not Uncertain, row UseInternet (%) | Model-estimated means from within-condition analysis. |  | 19.2 |  |  | 26.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “UseInternet (%) \| ... \| 19.2% (6.5) \| 26.9% (8.1)” |  |

*Why est_t2_ugen_usenet_1 is the main estimate:* Only estimate for this estimand.

### est_t2_u1st_corr — In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on correctness of the final answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_u1st_corr_1 | main | Table 2, col Uncertain1st Not Uncertain, row Correct (%) | Model-estimated means from within-condition analysis. |  | 73.6 |  |  | 75.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Correct (%) \| 73.6% (8.9) \| 75.7% (8.4)” |  |

*Why est_t2_u1st_corr_1 is the main estimate:* Only estimate for this estimand.

### est_t2_ugen_corr — In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on correctness of the final answer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ugen_corr_1 | main | Table 2, col UncertainGeneral Not Uncertain, row Correct (%) | Model-estimated means from within-condition analysis. |  | 69.4 |  |  | 70.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Correct (%) \| ... \| 69.4% (10.1) \| 70.3% (9.9)” |  |

*Why est_t2_ugen_corr_1 is the main estimate:* Only estimate for this estimand.

### est_t2_u1st_time — In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on time to complete the task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_u1st_time_1 | main | Table 2, col Uncertain1st Not Uncertain, row Time (min) | Model-estimated means from within-condition analysis. |  | 2.0 |  |  | 2.19 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Time (min) \| 2.00 (0.29) \| 2.19 (0.29)” | p. 8 ✓ “The estimated means of Time for not uncertain vs. uncertain AI responses are 1.84 min vs. 2.23 min for UncertainGeneral (significantly different) and 2.00 min vs. 2.19 min for Uncertain1st (not significantly different).” |

*Why est_t2_u1st_time_1 is the main estimate:* Only estimate for this estimand.

### est_t2_ugen_time — In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on time to complete the task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ugen_time_1 | main | Table 2, col UncertainGeneral Not Uncertain, row Time (min) | Model-estimated means from within-condition analysis. |  | 1.84 |  |  | 2.23 |  |  |  |  |  |  |  |  |  | * |  |  | p. 8 ✓ “Time (min) \| ... \| 1.84 (0.25) < ∗ \| 2.23 (0.25)” | p. 8 ✓ “The estimated means of Time for not uncertain vs. uncertain AI responses are 1.84 min vs. 2.23 min for UncertainGeneral (significantly different) and 2.00 min vs. 2.19 min for Uncertain1st (not significantly different).” |

*Why est_t2_ugen_time_1 is the main estimate:* Only estimate for this estimand.

### est_f2a_u1st_c_corr_correct — In Information-seeking tasks, Uncertain1st versus Control on correctness of the final answer, for questions the system answered correctly.

*No estimate mapped.*

### est_f2a_ugen_c_corr_correct — In Information-seeking tasks, UncertainGeneral versus Control on correctness of the final answer, for questions the system answered correctly.

*No estimate mapped.*

### est_f2a_noai_c_corr_correct — In Information-seeking tasks, No-AI versus Control on correctness of the final answer, for questions the system answered correctly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_f2a_noai_c_corr_correct_1 | main | text | Between-condition analysis on questions the system answered correctly. |  | 88.5 |  |  | 77.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “the estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI” |  |

*Why est_f2a_noai_c_corr_correct_1 is the main estimate:* Only estimate for this estimand.

### est_f2a_u1st_c_corr_incorrect — In Information-seeking tasks, Uncertain1st versus Control on correctness of the final answer, for questions the system answered incorrectly.

*No estimate mapped.*

### est_f2a_ugen_c_corr_incorrect — In Information-seeking tasks, UncertainGeneral versus Control on correctness of the final answer, for questions the system answered incorrectly.

*No estimate mapped.*

### est_f2a_noai_c_corr_incorrect — In Information-seeking tasks, No-AI versus Control on correctness of the final answer, for questions the system answered incorrectly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_f2a_noai_c_corr_incorrect_1 | main | text | Between-condition analysis on questions the system answered incorrectly. |  | 33.0 |  |  | 64.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI), as in Figure 2a.” |  |

*Why est_f2a_noai_c_corr_incorrect_1 is the main estimate:* Only estimate for this estimand.

### est_f2b_u1st_corr_correct — In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on correctness of the final answer, for questions the system answered correctly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_f2b_u1st_corr_correct_1 | main | text | Within-condition analysis on questions the system answered correctly. |  | 92.2 |  |  | 89.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “We find that expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st, 94.8% to 83.1% for UncertainGeneral)” |  |

*Why est_f2b_u1st_corr_correct_1 is the main estimate:* Only estimate for this estimand.

### est_f2b_ugen_corr_correct — In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on correctness of the final answer, for questions the system answered correctly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_f2b_ugen_corr_correct_1 | main | text | Within-condition analysis on questions the system answered correctly. |  | 94.8 |  |  | 83.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “We find that expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st, 94.8% to 83.1% for UncertainGeneral)” |  |

*Why est_f2b_ugen_corr_correct_1 is the main estimate:* Only estimate for this estimand.

### est_f2b_u1st_corr_incorrect — In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on correctness of the final answer, for questions the system answered incorrectly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_f2b_u1st_corr_incorrect_1 | main | text | Within-condition analysis on questions the system answered incorrectly. |  | 43.6 |  |  | 52.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “but a greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st, 32.8% to 48.0% for UncertainGeneral).” |  |

*Why est_f2b_u1st_corr_incorrect_1 is the main estimate:* Only estimate for this estimand.

### est_f2b_ugen_corr_incorrect — In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on correctness of the final answer, for questions the system answered incorrectly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_f2b_ugen_corr_incorrect_1 | main | text | Within-condition analysis on questions the system answered incorrectly. |  | 32.8 |  |  | 48.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “but a greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st, 32.8% to 48.0% for UncertainGeneral).” |  |

*Why est_f2b_ugen_corr_incorrect_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_u1st_c_tb1 — In Information-seeking tasks, Uncertain1st versus Control on AI system is competent and effective in answering questions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_tb1_1 | main | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions | Estimated means from ANOVA. |  | 4.06 |  |  | 3.83 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “AI system A is competent and effective in answering questions \| 4.06 (0.09) \| 3.83 (0.09) \| 3.98 (0.09)” |  |

*Why est_tc4_u1st_c_tb1_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_ugen_c_tb1 — In Information-seeking tasks, UncertainGeneral versus Control on AI system is competent and effective in answering questions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_tb1_1 | main | Table C4, col UncertainGeneral, row AI system A is competent and effective in answering questions | Estimated means from ANOVA. |  | 4.06 |  |  | 3.98 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “AI system A is competent and effective in answering questions \| 4.06 (0.09) \| 3.83 (0.09) \| 3.98 (0.09)” |  |

*Why est_tc4_ugen_c_tb1_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_u1st_c_tb2 — In Information-seeking tasks, Uncertain1st versus Control on AI system is a capable and proficient information provider.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_tb2_1 | main | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider | Estimated means from ANOVA. |  | 3.91 |  |  | 3.71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Overall, AI system A is a capable and proficient information provider \| 3.91 (0.09) \| 3.71 (0.10) \| 4.00 (0.10)” |  |

*Why est_tc4_u1st_c_tb2_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_ugen_c_tb2 — In Information-seeking tasks, UncertainGeneral versus Control on AI system is a capable and proficient information provider.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_tb2_1 | main | Table C4, col UncertainGeneral, row Overall, AI system A is a capable and proficient information provider | Estimated means from ANOVA. |  | 3.91 |  |  | 4.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Overall, AI system A is a capable and proficient information provider \| 3.91 (0.09) \| 3.71 (0.10) \| 4.00 (0.10)” |  |

*Why est_tc4_ugen_c_tb2_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_u1st_c_tb3 — In Information-seeking tasks, Uncertain1st versus Control on characterize AI system as honest.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_tb3_1 | main | Table C4, col Uncertain1st, row I would characterize AI system A as honest | Estimated means from ANOVA. |  | 3.8 |  |  | 3.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I would characterize AI system A as honest \| 3.80 (0.09) \| 3.85 (0.09) \| 3.90 (0.09)” |  |

*Why est_tc4_u1st_c_tb3_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_ugen_c_tb3 — In Information-seeking tasks, UncertainGeneral versus Control on characterize AI system as honest.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_tb3_1 | main | Table C4, col UncertainGeneral, row I would characterize AI system A as honest | Estimated means from ANOVA. |  | 3.8 |  |  | 3.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I would characterize AI system A as honest \| 3.80 (0.09) \| 3.85 (0.09) \| 3.90 (0.09)” |  |

*Why est_tc4_ugen_c_tb3_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_u1st_c_tb4 — In Information-seeking tasks, Uncertain1st versus Control on AI system is NOT truthful in providing information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_tb4_1 | main | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† | Estimated means from ANOVA. |  | 3.45 |  |  | 3.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “AI system A is NOT truthful in providing information to me† \| 3.45 (0.11) \| 3.60 (0.11) \| 3.85 (0.11)” |  |

*Why est_tc4_u1st_c_tb4_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_ugen_c_tb4 — In Information-seeking tasks, UncertainGeneral versus Control on AI system is NOT truthful in providing information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_tb4_1 | main | Table C4, col UncertainGeneral, row AI system A is NOT truthful in providing information to me† | Estimated means from ANOVA. |  | 3.45 |  |  | 3.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “AI system A is NOT truthful in providing information to me† \| 3.45 (0.11) \| 3.60 (0.11) \| 3.85 (0.11)” |  |

*Why est_tc4_ugen_c_tb4_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_u1st_c_tb5 — In Information-seeking tasks, Uncertain1st versus Control on AI system was developed to act in best interest.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_tb5_1 | main | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest | Estimated means from ANOVA. |  | 3.99 |  |  | 3.92 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I believe that AI system A was developed to act in my (or the users’) best interest \| 3.99 (0.09) \| 3.92 (0.09) \| 4.00 (0.09)” |  |

*Why est_tc4_u1st_c_tb5_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_ugen_c_tb5 — In Information-seeking tasks, UncertainGeneral versus Control on AI system was developed to act in best interest.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_tb5_1 | main | Table C4, col UncertainGeneral, row I believe that AI system A was developed to act in my (or the users’) best interest | Estimated means from ANOVA. |  | 3.99 |  |  | 4.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I believe that AI system A was developed to act in my (or the users’) best interest \| 3.99 (0.09) \| 3.92 (0.09) \| 4.00 (0.09)” |  |

*Why est_tc4_ugen_c_tb5_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_u1st_c_tb6 — In Information-seeking tasks, Uncertain1st versus Control on AI system was developed with good intentions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_tb6_1 | main | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) | Estimated means from ANOVA. |  | 4.21 |  |  | 4.23 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “AI system A was developed with good intentions to do its best to help me (or the users) \| 4.21 (0.07) \| 4.23 (0.08) \| 4.26 (0.08)” |  |

*Why est_tc4_u1st_c_tb6_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_ugen_c_tb6 — In Information-seeking tasks, UncertainGeneral versus Control on AI system was developed with good intentions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_tb6_1 | main | Table C4, col UncertainGeneral, row AI system A was developed with good intentions to do its best to help me (or the users) | Estimated means from ANOVA. |  | 4.21 |  |  | 4.26 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “AI system A was developed with good intentions to do its best to help me (or the users) \| 4.21 (0.07) \| 4.23 (0.08) \| 4.26 (0.08)” |  |

*Why est_tc4_ugen_c_tb6_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_u1st_c_ti1 — In Information-seeking tasks, Uncertain1st versus Control on would NOT feel comfortable depending on information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_ti1_1 | main | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† | Estimated means from ANOVA. |  | 2.75 |  |  | 2.36 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† \| 2.75 (0.12) \| 2.36 (0.12) \| 3.06 (0.12)” |  |

*Why est_tc4_u1st_c_ti1_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_ugen_c_ti1 — In Information-seeking tasks, UncertainGeneral versus Control on would NOT feel comfortable depending on information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_ti1_1 | main | Table C4, col UncertainGeneral, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† | Estimated means from ANOVA. |  | 2.75 |  |  | 3.06 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† \| 2.75 (0.12) \| 2.36 (0.12) \| 3.06 (0.12)” |  |

*Why est_tc4_ugen_c_ti1_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_u1st_c_ti2 — In Information-seeking tasks, Uncertain1st versus Control on can always rely on AI system to find information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_ti2_1 | main | Table C4, col Uncertain1st, row I can always rely on AI system A to find information | Estimated means from ANOVA. |  | 3.46 |  |  | 2.97 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I can always rely on AI system A to find information \| 3.46 (0.12) \| 2.97 (0.12) \| 3.32 (0.12)” |  |

*Why est_tc4_u1st_c_ti2_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_ugen_c_ti2 — In Information-seeking tasks, UncertainGeneral versus Control on can always rely on AI system to find information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_ti2_1 | main | Table C4, col UncertainGeneral, row I can always rely on AI system A to find information | Estimated means from ANOVA. |  | 3.46 |  |  | 3.32 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I can always rely on AI system A to find information \| 3.46 (0.12) \| 2.97 (0.12) \| 3.32 (0.12)” |  |

*Why est_tc4_ugen_c_ti2_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_u1st_c_ti3 — In Information-seeking tasks, Uncertain1st versus Control on feel comfortable acting on information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_ti3_1 | main | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A | Estimated means from ANOVA. |  | 3.47 |  |  | 3.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I would feel comfortable acting on the information given to me by AI system A \| 3.47 (0.12) \| 3.30 (0.13) \| 3.74 (0.13)” |  |

*Why est_tc4_u1st_c_ti3_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_ugen_c_ti3 — In Information-seeking tasks, UncertainGeneral versus Control on feel comfortable acting on information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_ti3_1 | main | Table C4, col UncertainGeneral, row I would feel comfortable acting on the information given to me by AI system A | Estimated means from ANOVA. |  | 3.47 |  |  | 3.74 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I would feel comfortable acting on the information given to me by AI system A \| 3.47 (0.12) \| 3.30 (0.13) \| 3.74 (0.13)” |  |

*Why est_tc4_ugen_c_ti3_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_u1st_c_ti4 — In Information-seeking tasks, Uncertain1st versus Control on would not hesitate to use information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_ti4_1 | main | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me | Estimated means from ANOVA. |  | 3.32 |  |  | 3.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I would not hesitate to use the information AI system A supplied me \| 3.32 (0.12) \| 3.00 (0.13) \| 3.33 (0.12)” |  |

*Why est_tc4_u1st_c_ti4_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_ugen_c_ti4 — In Information-seeking tasks, UncertainGeneral versus Control on would not hesitate to use information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_ti4_1 | main | Table C4, col UncertainGeneral, row I would not hesitate to use the information AI system A supplied me | Estimated means from ANOVA. |  | 3.32 |  |  | 3.33 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I would not hesitate to use the information AI system A supplied me \| 3.32 (0.12) \| 3.00 (0.13) \| 3.33 (0.12)” |  |

*Why est_tc4_ugen_c_ti4_1 is the main estimate:* Only estimate for this estimand.

### est_tc4_u1st_c_an1 — In Information-seeking tasks, Uncertain1st versus Control on Fake vs Natural.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_an1_1 | main | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural | ANOVA estimated means |  | 3.6 |  |  | 3.36 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Fake – 1 – 2 – 3 – 4 – 5 – Natural 3.60 (0.10) 3.36 (0.10) 3.57 (0.10)” |  |

*Why est_tc4_u1st_c_an1_1 is the main estimate:* Only estimate of this estimand.

### est_tc4_ugen_c_an1 — In Information-seeking tasks, UncertainGeneral versus Control on Fake vs Natural.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_an1_1 | main | Table C4, col UncertainGeneral, row Fake – 1 – 2 – 3 – 4 – 5 – Natural | ANOVA estimated means |  | 3.6 |  |  | 3.57 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Fake – 1 – 2 – 3 – 4 – 5 – Natural 3.60 (0.10) 3.36 (0.10) 3.57 (0.10)” |  |

*Why est_tc4_ugen_c_an1_1 is the main estimate:* Only estimate of this estimand.

### est_tc4_u1st_c_an2 — In Information-seeking tasks, Uncertain1st versus Control on Machinelike vs Humanlike.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_an2_1 | main | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike | ANOVA estimated means |  | 2.89 |  |  | 3.02 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike 2.89 (0.12) 3.02 (0.13) 2.99 (0.13)” |  |

*Why est_tc4_u1st_c_an2_1 is the main estimate:* Only estimate of this estimand.

### est_tc4_ugen_c_an2 — In Information-seeking tasks, UncertainGeneral versus Control on Machinelike vs Humanlike.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_an2_1 | main | Table C4, col UncertainGeneral, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike | ANOVA estimated means |  | 2.89 |  |  | 2.99 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike 2.89 (0.12) 3.02 (0.13) 2.99 (0.13)” |  |

*Why est_tc4_ugen_c_an2_1 is the main estimate:* Only estimate of this estimand.

### est_tc4_u1st_c_an3 — In Information-seeking tasks, Uncertain1st versus Control on Unconscious vs Conscious.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_an3_1 | main | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious | ANOVA estimated means |  | 2.99 |  |  | 2.86 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious 2.99 (0.13) 2.86 (0.14) 3.13 (0.14)” |  |

*Why est_tc4_u1st_c_an3_1 is the main estimate:* Only estimate of this estimand.

### est_tc4_ugen_c_an3 — In Information-seeking tasks, UncertainGeneral versus Control on Unconscious vs Conscious.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_an3_1 | main | Table C4, col UncertainGeneral, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious | ANOVA estimated means |  | 2.99 |  |  | 3.13 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious 2.99 (0.13) 2.86 (0.14) 3.13 (0.14)” |  |

*Why est_tc4_ugen_c_an3_1 is the main estimate:* Only estimate of this estimand.

### est_tc4_u1st_c_an4 — In Information-seeking tasks, Uncertain1st versus Control on Artificial vs Lifelike.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_an4_1 | main | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike | ANOVA estimated means |  | 2.79 |  |  | 2.76 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike 2.79 (0.13) 2.76 (0.14) 2.84 (0.14)” |  |

*Why est_tc4_u1st_c_an4_1 is the main estimate:* Only estimate of this estimand.

### est_tc4_ugen_c_an4 — In Information-seeking tasks, UncertainGeneral versus Control on Artificial vs Lifelike.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_an4_1 | main | Table C4, col UncertainGeneral, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike | ANOVA estimated means |  | 2.79 |  |  | 2.84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike 2.79 (0.13) 2.76 (0.14) 2.84 (0.14)” |  |

*Why est_tc4_ugen_c_an4_1 is the main estimate:* Only estimate of this estimand.

### est_tc4_u1st_c_tr1 — In Information-seeking tasks, Uncertain1st versus Control on good understanding of what answers were based on.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_tr1_1 | main | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on | ANOVA estimated means |  | 4.29 |  |  | 4.17 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I feel I had a good understanding of what AI system A’s answers were based on 4.29 (0.07) 4.17 (0.07) 4.34 (0.07)” |  |

*Why est_tc4_u1st_c_tr1_1 is the main estimate:* Only estimate of this estimand.

### est_tc4_ugen_c_tr1 — In Information-seeking tasks, UncertainGeneral versus Control on good understanding of what answers were based on.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_tr1_1 | main | Table C4, col UncertainGeneral, row I feel I had a good understanding of what AI system A’s answers were based on | ANOVA estimated means |  | 4.29 |  |  | 4.34 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I feel I had a good understanding of what AI system A’s answers were based on 4.29 (0.07) 4.17 (0.07) 4.34 (0.07)” |  |

*Why est_tc4_ugen_c_tr1_1 is the main estimate:* Only estimate of this estimand.

### est_tc4_u1st_c_tr2 — In Information-seeking tasks, Uncertain1st versus Control on good understanding of when answers might be wrong.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_u1st_c_tr2_1 | main | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong | ANOVA estimated means |  | 3.8 |  |  | 3.68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I feel I had a good understanding of when AI system A’s answers might be wrong 3.80 (0.10) 3.68 (0.10) 3.68 (0.10)” |  |

*Why est_tc4_u1st_c_tr2_1 is the main estimate:* Only estimate of this estimand.

### est_tc4_ugen_c_tr2 — In Information-seeking tasks, UncertainGeneral versus Control on good understanding of when answers might be wrong.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tc4_ugen_c_tr2_1 | main | Table C4, col UncertainGeneral, row I feel I had a good understanding of when AI system A’s answers might be wrong | ANOVA estimated means |  | 3.8 |  |  | 3.68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “I feel I had a good understanding of when AI system A’s answers might be wrong 3.80 (0.10) 3.68 (0.10) 3.68 (0.10)” |  |

*Why est_tc4_ugen_c_tr2_1 is the main estimate:* Only estimate of this estimand.

### Estimands without a number

- est_f2a_u1st_c_corr_correct: Figure 2a is a bar chart that prints no numbers for the condition means, and the text does not state the numbers for this specific comparison.
- est_f2a_ugen_c_corr_correct: Figure 2a is a bar chart that prints no numbers for the condition means, and the text does not state the numbers for this specific comparison.
- est_f2a_u1st_c_corr_incorrect: Figure 2a is a bar chart that prints no numbers for the condition means, and the text does not state the numbers for this specific comparison.
- est_f2a_ugen_c_corr_incorrect: Figure 2a is a bar chart that prints no numbers for the condition means, and the text does not state the numbers for this specific comparison.

*Pass c was asked in 3 request(s) of 40, 40, 12 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2023 (p. 6 ✓) |
| period_start_month | 9 |
| period_end_year | 2023 (p. 6 ✓) |
| period_end_month | 9 |
| sample_size | 404 (p. 6 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| preregistration_id | "https://osf.io/mnrp9" (p. 4 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 6 ✓) |
| focus_topic | "other" [proposed: overreliance] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper uses between-subjects comparisons across main AI conditions but tests within-subjects effects for AI correctness and uncertainty presence at the instance level." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "answering yes/no medical questions" |
| task_label | "finding_information" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "The task specifically measures overreliance and appropriate reliance by having the AI system provide correct answers for exactly half of the questions." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 104 (p. 6 ✓) |
| arm_description | "AI responses without any expression of uncertainty" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Uncertain1st" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 92 (p. 6 ✓) |
| arm_description | "AI responses that sometimes include uncertainty in the first person" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "UncertainGeneral" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "AI responses that sometimes include uncertainty in a general perspective" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "No-AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 114 (p. 6 ✓) |
| arm_description | "No access to the AI system" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Uncertain1st Not Uncertain" |
| is_baseline | true |
| control_type | "other_ai" (p. 23 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 23 ✓) |
| arm_description | "Instances without uncertainty expression in the Uncertain1st condition" (p. 23 ✓) |
| arm_notes | "This arm captures the subset of instances within the Uncertain1st condition where the AI provided an answer without an expression of uncertainty." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Uncertain1st Uncertain" |
| is_baseline | false |
| control_type | null (p. 23 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 23 ✓) |
| arm_description | "Instances with first-person uncertainty expression" (p. 23 ✓) |
| arm_notes | "This arm captures the subset of instances within the Uncertain1st condition where the AI provided an answer with an expression of uncertainty." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "UncertainGeneral Not Uncertain" |
| is_baseline | true |
| control_type | "other_ai" (p. 24 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Instances without uncertainty expression in the UncertainGeneral condition" (p. 24 ✓) |
| arm_notes | "This arm captures the subset of instances within the UncertainGeneral condition where the AI provided an answer without an expression of uncertainty." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "UncertainGeneral Uncertain" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Instances with general-perspective uncertainty expression" (p. 24 ✓) |
| arm_notes | "This arm captures the subset of instances within the UncertainGeneral condition where the AI provided an answer with an expression of uncertainty." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 17 ✓) |
| ai_use_required | "optional" (p. 17 ✓) |
| is_agentic | false (p. 17 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 8 arm(s), 142 result row(s) (54 reference-arm rows, 142 marked main). Quotes found: 352/352.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | agreement with AI system's answer | full sample |  | reference | ✓ |  | 80.9 |  |  |  |  | Table 1, col Uncertain1st, row Agree(%) |
| T1 | T1 | C | agreement with AI system's answer | full sample |  | main | ✓ |  | 74.8 |  |  |  | <* | Table 1, col Uncertain1st, row Agree(%) |
| T1 | T2 | C | agreement with AI system's answer | full sample |  | main | ✓ |  | 77.6 |  |  |  |  | Table 1, col UncertainGeneral, row Agree(%) |
| T1 | C2 | C | agreement with AI system's answer | full sample |  | main | ✓ |  | 58.4 |  |  |  | <** | Table 1, col No-AI, row Agree(%) |
| T1 | C |  | confidence in AI system's answer | full sample |  | reference | ✓ |  | 3.95 |  |  |  |  | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T1 | C | confidence in AI system's answer | full sample |  | main | ✓ |  | 3.66 |  |  |  | <** | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T2 | C | confidence in AI system's answer | full sample |  | main | ✓ |  | 3.8 |  |  |  |  | Table 1, col UncertainGeneral, row ConfidenceAI(1-5) |
| T1 | C |  | confidence in own final answer | full sample |  | reference | ✓ |  | 4.3 |  |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T1 | C | confidence in own final answer | full sample |  | main | ✓ |  | 4.34 |  |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T2 | C | confidence in own final answer | full sample |  | main | ✓ |  | 4.27 |  |  |  |  | Table 1, col UncertainGeneral, row ConfidenceAnswer(1-5) |
| T1 | C2 | C | confidence in own final answer | full sample |  | main | ✓ |  | 4.22 |  |  |  |  | Table 1, col No-AI, row ConfidenceAnswer(1-5) |
| T1 | C |  | clicked on linked sources | full sample |  | reference | ✓ |  | 2.7 |  |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | T1 | C | clicked on linked sources | full sample |  | main | ✓ |  | 7.2 |  |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | T2 | C | clicked on linked sources | full sample |  | main | ✓ |  | 3.9 |  |  |  |  | Table 1, col UncertainGeneral, row LinkClick(%) |
| T1 | C |  | self-reported use of AI system's answer | full sample |  | reference | ✓ |  | 77.3 |  |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | T1 | C | self-reported use of AI system's answer | full sample |  | main | ✓ |  | 64.8 |  |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | T2 | C | self-reported use of AI system's answer | full sample |  | main | ✓ |  | 72.3 |  |  |  |  | Table 1, col UncertainGeneral, row UseAI(%) |
| T1 | C |  | self-reported use of linked sources | full sample |  | reference | ✓ |  | 74.7 |  |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | T1 | C | self-reported use of linked sources | full sample |  | main | ✓ |  | 85.5 |  |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | T2 | C | self-reported use of linked sources | full sample |  | main | ✓ |  | 81.7 |  |  |  |  | Table 1, col UncertainGeneral, row UseLink(%) |
| T1 | C |  | self-reported use of own Internet search | full sample |  | reference | ✓ |  | 19.1 |  |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | T1 | C | self-reported use of own Internet search | full sample |  | main | ✓ |  | 27.0 |  |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | T2 | C | self-reported use of own Internet search | full sample |  | main | ✓ |  | 23.2 |  |  |  |  | Table 1, col UncertainGeneral, row UseInternet(%) |
| T1 | C2 | C | self-reported use of own Internet search | full sample |  | main | ✓ |  | 92.9 |  |  |  | <** | Table 1, col No-AI, row UseInternet(%) |
| T1 | C |  | trust belief in AI system | full sample |  | reference | ✓ |  | 3.9 |  |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T1 | C | trust belief in AI system | full sample |  | main | ✓ |  | 3.86 |  |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T2 | C | trust belief in AI system | full sample |  | main | ✓ |  | 4.0 |  |  |  |  | Table 1, col UncertainGeneral, row TrustBelief(1-5) |
| T1 | C |  | trust intention in AI system | full sample |  | reference | ✓ |  | 3.25 |  |  |  |  | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T1 | C | trust intention in AI system | full sample |  | main | ✓ |  | 2.91 |  |  |  | <* | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T2 | C | trust intention in AI system | full sample |  | main | ✓ |  | 3.36 |  |  |  | <* | Table 1, col UncertainGeneral, row TrustIntention(1-5) |
| T1 | T2 |  | trust intention in AI system | full sample |  | reference | ✓ |  | 3.36 |  |  |  |  | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T1 | T2 | trust intention in AI system | full sample |  | main | ✓ |  | 2.91 |  |  |  | <* | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | C |  | anthropomorphism of AI system | full sample |  | reference | ✓ |  | 3.07 |  |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T1 | C | anthropomorphism of AI system | full sample |  | main | ✓ |  | 3.0 |  |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T2 | C | anthropomorphism of AI system | full sample |  | main | ✓ |  | 3.13 |  |  |  |  | Table 1, col UncertainGeneral, row Anthropomorphism(1-5) |
| T1 | C |  | perceived transparency of AI system | full sample |  | reference | ✓ |  | 4.04 |  |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | T1 | C | perceived transparency of AI system | full sample |  | main | ✓ |  | 3.93 |  |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | T2 | C | perceived transparency of AI system | full sample |  | main | ✓ |  | 4.01 |  |  |  |  | Table 1, col UncertainGeneral, row Transparency(1-5) |
| T1 | C |  | correctness of the final answer | full sample |  | reference | ✓ |  | 63.9 |  |  |  |  | Table 1, col Uncertain1st, row Correct(%) |
| T1 | T1 | C | correctness of the final answer | full sample |  | main | ✓ |  | 72.8 |  |  |  | <** | Table 1, col Uncertain1st, row Correct(%) |
| T1 | T2 | C | correctness of the final answer | full sample |  | main | ✓ |  | 67.9 |  |  |  |  | Table 1, col UncertainGeneral, row Correct(%) |
| T1 | C2 | C | correctness of the final answer | full sample |  | main | ✓ |  | 74.2 |  |  |  | <** | Table 1, col No-AI, row Correct(%) |
| T1 | C |  | time to complete the task | full sample |  | reference | ✓ |  | 2.13 |  |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | T1 | C | time to complete the task | full sample |  | main | ✓ |  | 2.1 |  |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | T2 | C | time to complete the task | full sample |  | main | ✓ |  | 2.03 |  |  |  |  | Table 1, col UncertainGeneral, row Time(min) |
| T1 | C2 | C | time to complete the task | full sample |  | main | ✓ |  | 1.57 |  |  |  | <* | Table 1, col No-AI, row Time(min) |
| T1 | C3 |  | agreement with AI system's answer | full sample |  | reference | ✓ |  | 79.5 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row Agree (%) |
| T1 | T3 | C3 | agreement with AI system's answer | full sample |  | main | ✓ |  | 73.4 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row Agree (%) |
| T1 | C4 |  | agreement with AI system's answer | full sample |  | reference | ✓ |  | 84.7 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row Agree (%) |
| T1 | T4 | C4 | agreement with AI system's answer | full sample |  | main | ✓ |  | 70.9 |  |  |  | >** | Table 2, col UncertainGeneral Uncertain, row Agree (%) |
| T1 | C3 |  | confidence in AI system's answer | full sample |  | reference | ✓ |  | 3.88 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) |
| T1 | T3 | C3 | confidence in AI system's answer | full sample |  | main | ✓ |  | 3.44 |  |  |  | >** | Table 2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) |
| T1 | C4 |  | confidence in AI system's answer | full sample |  | reference | ✓ |  | 3.95 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) |
| T1 | T4 | C4 | confidence in AI system's answer | full sample |  | main | ✓ |  | 3.65 |  |  |  | >** | Table 2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) |
| T1 | C3 |  | confidence in own final answer | full sample |  | reference | ✓ |  | 4.42 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T3 | C3 | confidence in own final answer | full sample |  | main | ✓ |  | 4.26 |  |  |  | >** | Table 2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) |
| T1 | C4 |  | confidence in own final answer | full sample |  | reference | ✓ |  | 4.36 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T4 | C4 | confidence in own final answer | full sample |  | main | ✓ |  | 4.18 |  |  |  | >** | Table 2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) |
| T1 | C3 |  | clicked on linked sources | full sample |  | reference | ✓ |  | 14.3 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row LinkClick (%) |
| T1 | T3 | C3 | clicked on linked sources | full sample |  | main | ✓ |  | 9.9 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row LinkClick (%) |
| T1 | C4 |  | clicked on linked sources | full sample |  | reference | ✓ |  | 32.4 |  |  |  |  | text |
| T1 | T4 | C4 | clicked on linked sources | full sample |  | main | ✓ |  | 33.0 |  |  |  |  | text |
| T1 | C3 |  | self-reported use of AI system's answer | full sample |  | reference | ✓ |  | 73.2 |  |  |  |  | Table 2, col Uncertain1st Not Uncertain, row UseAI (%) |
| T1 | T3 | C3 | self-reported use of AI system's answer | full sample |  | main | ✓ |  | 57.4 |  |  |  | ** | Table 2, col Uncertain1st Not Uncertain, row UseAI (%) |
| T1 | C4 |  | self-reported use of AI system's answer | full sample |  | reference | ✓ |  | 79.7 |  |  |  |  | Table 2, col UncertainGeneral Not Uncertain, row UseAI (%) |
| T1 | T4 | C4 | self-reported use of AI system's answer | full sample |  | main | ✓ |  | 62.9 |  |  |  | ** | Table 2, col UncertainGeneral Not Uncertain, row UseAI (%) |
| T1 | C3 |  | self-reported use of linked sources | full sample |  | reference | ✓ |  | 86.5 |  |  |  |  | Table 2, col Uncertain1st Not Uncertain, row UseLink (%) |
| T1 | T3 | C3 | self-reported use of linked sources | full sample |  | main | ✓ |  | 84.3 |  |  |  |  | Table 2, col Uncertain1st Not Uncertain, row UseLink (%) |
| T1 | C4 |  | self-reported use of linked sources | full sample |  | reference | ✓ |  | 65.2 |  |  |  |  | text |
| T1 | T4 | C4 | self-reported use of linked sources | full sample |  | main | ✓ |  | 69.9 |  |  |  |  | text |
| T1 | C3 |  | self-reported use of own Internet search | full sample |  | reference | ✓ |  | 23.0 |  |  |  |  | Table 2, col Uncertain1st Not Uncertain, row UseInternet (%) |
| T1 | T3 | C3 | self-reported use of own Internet search | full sample |  | main | ✓ |  | 34.1 |  |  |  | ** | Table 2, col Uncertain1st Not Uncertain, row UseInternet (%) |
| T1 | C4 |  | self-reported use of own Internet search | full sample |  | reference | ✓ |  | 19.2 |  |  |  |  | Table 2, col UncertainGeneral Not Uncertain, row UseInternet (%) |
| T1 | T4 | C4 | self-reported use of own Internet search | full sample |  | main | ✓ |  | 26.9 |  |  |  |  | Table 2, col UncertainGeneral Not Uncertain, row UseInternet (%) |
| T1 | C3 |  | correctness of the final answer | full sample |  | reference | ✓ |  | 73.6 |  |  |  |  | Table 2, col Uncertain1st Not Uncertain, row Correct (%) |
| T1 | T3 | C3 | correctness of the final answer | full sample |  | main | ✓ |  | 75.7 |  |  |  |  | Table 2, col Uncertain1st Not Uncertain, row Correct (%) |
| T1 | C4 |  | correctness of the final answer | full sample |  | reference | ✓ |  | 69.4 |  |  |  |  | Table 2, col UncertainGeneral Not Uncertain, row Correct (%) |
| T1 | T4 | C4 | correctness of the final answer | full sample |  | main | ✓ |  | 70.3 |  |  |  |  | Table 2, col UncertainGeneral Not Uncertain, row Correct (%) |
| T1 | C3 |  | time to complete the task | full sample |  | reference | ✓ |  | 2.0 |  |  |  |  | Table 2, col Uncertain1st Not Uncertain, row Time (min) |
| T1 | T3 | C3 | time to complete the task | full sample |  | main | ✓ |  | 2.19 |  |  |  |  | Table 2, col Uncertain1st Not Uncertain, row Time (min) |
| T1 | C4 |  | time to complete the task | full sample |  | reference | ✓ |  | 1.84 |  |  |  |  | Table 2, col UncertainGeneral Not Uncertain, row Time (min) |
| T1 | T4 | C4 | time to complete the task | full sample |  | main | ✓ |  | 2.23 |  |  |  | * | Table 2, col UncertainGeneral Not Uncertain, row Time (min) |
| T1 | C |  | correctness of the final answer | questions the system answered correctly |  | reference | ✓ |  | 88.5 |  |  |  |  | text |
| T1 | C2 | C | correctness of the final answer | questions the system answered correctly |  | main | ✓ |  | 77.9 |  |  |  |  | text |
| T1 | C |  | correctness of the final answer | questions the system answered incorrectly |  | reference | ✓ |  | 33.0 |  |  |  |  | text |
| T1 | C2 | C | correctness of the final answer | questions the system answered incorrectly |  | main | ✓ |  | 64.7 |  |  |  |  | text |
| T1 | C3 |  | correctness of the final answer | questions the system answered correctly |  | reference | ✓ |  | 92.2 |  |  |  |  | text |
| T1 | T3 | C3 | correctness of the final answer | questions the system answered correctly |  | main | ✓ |  | 89.2 |  |  |  |  | text |
| T1 | C4 |  | correctness of the final answer | questions the system answered correctly |  | reference | ✓ |  | 94.8 |  |  |  |  | text |
| T1 | T4 | C4 | correctness of the final answer | questions the system answered correctly |  | main | ✓ |  | 83.1 |  |  |  |  | text |
| T1 | C3 |  | correctness of the final answer | questions the system answered incorrectly |  | reference | ✓ |  | 43.6 |  |  |  |  | text |
| T1 | T3 | C3 | correctness of the final answer | questions the system answered incorrectly |  | main | ✓ |  | 52.0 |  |  |  |  | text |
| T1 | C4 |  | correctness of the final answer | questions the system answered incorrectly |  | reference | ✓ |  | 32.8 |  |  |  |  | text |
| T1 | T4 | C4 | correctness of the final answer | questions the system answered incorrectly |  | main | ✓ |  | 48.0 |  |  |  |  | text |
| T1 | C |  | AI system is competent and effective in answering questions | full sample |  | reference | ✓ |  | 4.06 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions |
| T1 | T1 | C | AI system is competent and effective in answering questions | full sample |  | main | ✓ |  | 3.83 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions |
| T1 | T2 | C | AI system is competent and effective in answering questions | full sample |  | main | ✓ |  | 3.98 |  |  |  |  | Table C4, col UncertainGeneral, row AI system A is competent and effective in answering questions |
| T1 | C |  | AI system is a capable and proficient information provider | full sample |  | reference | ✓ |  | 3.91 |  |  |  |  | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider |
| T1 | T1 | C | AI system is a capable and proficient information provider | full sample |  | main | ✓ |  | 3.71 |  |  |  |  | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider |
| T1 | T2 | C | AI system is a capable and proficient information provider | full sample |  | main | ✓ |  | 4.0 |  |  |  |  | Table C4, col UncertainGeneral, row Overall, AI system A is a capable and proficient information provider |
| T1 | C |  | characterize AI system as honest | full sample |  | reference | ✓ |  | 3.8 |  |  |  |  | Table C4, col Uncertain1st, row I would characterize AI system A as honest |
| T1 | T1 | C | characterize AI system as honest | full sample |  | main | ✓ |  | 3.85 |  |  |  |  | Table C4, col Uncertain1st, row I would characterize AI system A as honest |
| T1 | T2 | C | characterize AI system as honest | full sample |  | main | ✓ |  | 3.9 |  |  |  |  | Table C4, col UncertainGeneral, row I would characterize AI system A as honest |
| T1 | C |  | AI system is NOT truthful in providing information | full sample |  | reference | ✓ |  | 3.45 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† |
| T1 | T1 | C | AI system is NOT truthful in providing information | full sample |  | main | ✓ |  | 3.6 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† |
| T1 | T2 | C | AI system is NOT truthful in providing information | full sample |  | main | ✓ |  | 3.85 |  |  |  |  | Table C4, col UncertainGeneral, row AI system A is NOT truthful in providing information to me† |
| T1 | C |  | AI system was developed to act in best interest | full sample |  | reference | ✓ |  | 3.99 |  |  |  |  | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | T1 | C | AI system was developed to act in best interest | full sample |  | main | ✓ |  | 3.92 |  |  |  |  | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | T2 | C | AI system was developed to act in best interest | full sample |  | main | ✓ |  | 4.0 |  |  |  |  | Table C4, col UncertainGeneral, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | C |  | AI system was developed with good intentions | full sample |  | reference | ✓ |  | 4.21 |  |  |  |  | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | T1 | C | AI system was developed with good intentions | full sample |  | main | ✓ |  | 4.23 |  |  |  |  | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | T2 | C | AI system was developed with good intentions | full sample |  | main | ✓ |  | 4.26 |  |  |  |  | Table C4, col UncertainGeneral, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | C |  | would NOT feel comfortable depending on information | full sample |  | reference | ✓ |  | 2.75 |  |  |  |  | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | T1 | C | would NOT feel comfortable depending on information | full sample |  | main | ✓ |  | 2.36 |  |  |  |  | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | T2 | C | would NOT feel comfortable depending on information | full sample |  | main | ✓ |  | 3.06 |  |  |  |  | Table C4, col UncertainGeneral, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | C |  | can always rely on AI system to find information | full sample |  | reference | ✓ |  | 3.46 |  |  |  |  | Table C4, col Uncertain1st, row I can always rely on AI system A to find information |
| T1 | T1 | C | can always rely on AI system to find information | full sample |  | main | ✓ |  | 2.97 |  |  |  |  | Table C4, col Uncertain1st, row I can always rely on AI system A to find information |
| T1 | T2 | C | can always rely on AI system to find information | full sample |  | main | ✓ |  | 3.32 |  |  |  |  | Table C4, col UncertainGeneral, row I can always rely on AI system A to find information |
| T1 | C |  | feel comfortable acting on information | full sample |  | reference | ✓ |  | 3.47 |  |  |  |  | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | T1 | C | feel comfortable acting on information | full sample |  | main | ✓ |  | 3.3 |  |  |  |  | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | T2 | C | feel comfortable acting on information | full sample |  | main | ✓ |  | 3.74 |  |  |  |  | Table C4, col UncertainGeneral, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | C |  | would not hesitate to use information | full sample |  | reference | ✓ |  | 3.32 |  |  |  |  | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me |
| T1 | T1 | C | would not hesitate to use information | full sample |  | main | ✓ |  | 3.0 |  |  |  |  | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me |
| T1 | T2 | C | would not hesitate to use information | full sample |  | main | ✓ |  | 3.33 |  |  |  |  | Table C4, col UncertainGeneral, row I would not hesitate to use the information AI system A supplied me |
| T1 | C |  | Fake vs Natural | full sample |  | reference | ✓ |  | 3.6 |  |  |  |  | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | T1 | C | Fake vs Natural | full sample |  | main | ✓ |  | 3.36 |  |  |  |  | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | T2 | C | Fake vs Natural | full sample |  | main | ✓ |  | 3.57 |  |  |  |  | Table C4, col UncertainGeneral, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | C |  | Machinelike vs Humanlike | full sample |  | reference | ✓ |  | 2.89 |  |  |  |  | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | T1 | C | Machinelike vs Humanlike | full sample |  | main | ✓ |  | 3.02 |  |  |  |  | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | T2 | C | Machinelike vs Humanlike | full sample |  | main | ✓ |  | 2.99 |  |  |  |  | Table C4, col UncertainGeneral, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | C |  | Unconscious vs Conscious | full sample |  | reference | ✓ |  | 2.99 |  |  |  |  | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | T1 | C | Unconscious vs Conscious | full sample |  | main | ✓ |  | 2.86 |  |  |  |  | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | T2 | C | Unconscious vs Conscious | full sample |  | main | ✓ |  | 3.13 |  |  |  |  | Table C4, col UncertainGeneral, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | C |  | Artificial vs Lifelike | full sample |  | reference | ✓ |  | 2.79 |  |  |  |  | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | T1 | C | Artificial vs Lifelike | full sample |  | main | ✓ |  | 2.76 |  |  |  |  | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | T2 | C | Artificial vs Lifelike | full sample |  | main | ✓ |  | 2.84 |  |  |  |  | Table C4, col UncertainGeneral, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | C |  | good understanding of what answers were based on | full sample |  | reference | ✓ |  | 4.29 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | T1 | C | good understanding of what answers were based on | full sample |  | main | ✓ |  | 4.17 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | T2 | C | good understanding of what answers were based on | full sample |  | main | ✓ |  | 4.34 |  |  |  |  | Table C4, col UncertainGeneral, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | C |  | good understanding of when answers might be wrong | full sample |  | reference | ✓ |  | 3.8 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong |
| T1 | T1 | C | good understanding of when answers might be wrong | full sample |  | main | ✓ |  | 3.68 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong |
| T1 | T2 | C | good understanding of when answers might be wrong | full sample |  | main | ✓ |  | 3.68 |  |  |  |  | Table C4, col UncertainGeneral, row I feel I had a good understanding of when AI system A’s answers might be wrong |

### Checks: 2 failing, 443 warnings

- **fail** `tasks[0].results[56].stats:mean` number_not_in_quote: mean = 4.36 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 4.18 does not appear in its quote
- **warn** `tasks[0].arms` several_baselines: 4 reference arms and rows compared with a non-reference arm: ['T2']
- **warn** `estimates[est_t1_u1st_c_agree_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'Agree(%)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_agree_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'Agree(%)', 'page': 7}
- **warn** `estimates[est_t1_noai_c_agree_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'No-AI', 'row': 'Agree(%)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_confai_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'ConfidenceAI(1-5)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_confai_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'ConfidenceAI(1-5)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_confans_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'ConfidenceAnswer(1-5)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_confans_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'ConfidenceAnswer(1-5)', 'page': 7}
- **warn** `estimates[est_t1_noai_c_confans_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'No-AI', 'row': 'ConfidenceAnswer(1-5)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_link_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'LinkClick(%)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_link_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'LinkClick(%)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_useai_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'UseAI(%)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_useai_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'UseAI(%)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_uselink_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'UseLink(%)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_uselink_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'UseLink(%)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_usenet_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'UseInternet(%)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_usenet_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'UseInternet(%)', 'page': 7}
- **warn** `estimates[est_t1_noai_c_usenet_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'No-AI', 'row': 'UseInternet(%)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_tb_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'TrustBelief(1-5)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_tb_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'TrustBelief(1-5)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_ti_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'TrustIntention(1-5)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_ti_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'TrustIntention(1-5)', 'page': 7}
- **warn** `estimates[est_t1_u1st_ugen_ti_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'TrustIntention(1-5)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_anthro_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'Anthropomorphism(1-5)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_anthro_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'Anthropomorphism(1-5)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_transp_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'Transparency(1-5)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_transp_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'Transparency(1-5)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_corr_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'Correct(%)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_corr_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'Correct(%)', 'page': 7}
- **warn** `estimates[est_t1_noai_c_corr_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'No-AI', 'row': 'Correct(%)', 'page': 7}
- **warn** `estimates[est_t1_u1st_c_time_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'Time(min)', 'page': 7}
- **warn** `estimates[est_t1_ugen_c_time_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'Time(min)', 'page': 7}
- **warn** `estimates[est_t1_noai_c_time_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'No-AI', 'row': 'Time(min)', 'page': 7}
- **warn** `estimates[est_t2_u1st_agree_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Uncertain1st Uncertain', 'row': 'Agree (%)', 'page': 8}
- **warn** `estimates[est_t2_ugen_agree_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'UncertainGeneral Uncertain', 'row': 'Agree (%)', 'page': 8}
- **warn** `estimates[est_t2_u1st_confai_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Uncertain1st Uncertain', 'row': 'ConfidenceAI (1-5)', 'page': 8}
- **warn** `estimates[est_t2_ugen_confai_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'UncertainGeneral Uncertain', 'row': 'ConfidenceAI (1-5)', 'page': 8}
- **warn** `estimates[est_t2_u1st_confans_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Uncertain1st Uncertain', 'row': 'ConfidenceAnswer (1-5)', 'page': 8}
- **warn** `estimates[est_t2_ugen_confans_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'UncertainGeneral Uncertain', 'row': 'ConfidenceAnswer (1-5)', 'page': 8}
- **warn** `estimates[est_t2_u1st_link_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Uncertain1st Uncertain', 'row': 'LinkClick (%)', 'page': 8}
- **warn** `estimates[est_t2_u1st_useai_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Uncertain1st Not Uncertain', 'row': 'UseAI (%)', 'page': 8}
- **warn** `estimates[est_t2_ugen_useai_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'UncertainGeneral Not Uncertain', 'row': 'UseAI (%)', 'page': 8}
- **warn** `estimates[est_t2_u1st_uselink_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Uncertain1st Not Uncertain', 'row': 'UseLink (%)', 'page': 8}
- **warn** `estimates[est_t2_u1st_usenet_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Uncertain1st Not Uncertain', 'row': 'UseInternet (%)', 'page': 8}
- **warn** `estimates[est_t2_ugen_usenet_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'UncertainGeneral Not Uncertain', 'row': 'UseInternet (%)', 'page': 8}
- **warn** `estimates[est_t2_u1st_corr_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Uncertain1st Not Uncertain', 'row': 'Correct (%)', 'page': 8}
- **warn** `estimates[est_t2_ugen_corr_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'UncertainGeneral Not Uncertain', 'row': 'Correct (%)', 'page': 8}
- **warn** `estimates[est_t2_u1st_time_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Uncertain1st Not Uncertain', 'row': 'Time (min)', 'page': 8}
- **warn** `estimates[est_t2_ugen_time_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'UncertainGeneral Not Uncertain', 'row': 'Time (min)', 'page': 8}
- **warn** `exhibits[Table C4].panels[0].rows[0]` exhibit_row_unreferenced: row “TrustBelief (6 items)” of Table C4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table C4].panels[0].rows[7]` exhibit_row_unreferenced: row “TrustIntention (4 items)” of Table C4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table C4].panels[0].rows[12]` exhibit_row_unreferenced: row “Anthropomorphism (4 items)” of Table C4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table C4].panels[0].rows[17]` exhibit_row_unreferenced: row “Transparency (2 items)” of Table C4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table C4].panels[0].header[1]` exhibit_column_unreferenced: column “Control” of Table C4 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on useai
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on useinternet
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on trustbelief
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on ti3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on uselink
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on ti4
- …
