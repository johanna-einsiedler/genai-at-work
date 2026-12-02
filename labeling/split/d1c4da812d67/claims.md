# The abstract's claims — "I'm Not Sure, But...": Examining the Impact of Large Language Models' Uncertainty Expression on User Reliance and Trust (d1c4da812d67)

Two calls run 2026-11-30 23:31 with gemini-3.1-pro-preview, prompt version de773e57b5; 15,282 input and 7,082 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–2 (7,112 characters, ending at heading: 2 RELATED WORK), 38 sentences.

12 sentences, 3 results: 0 with a number, 3 without (0 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 2 consistent, 1 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Widely deployed large language models (LLMs) can produce convincing yet incorrect outputs, potentially misleading users who may rely on them as if they were correct. |  |  |  |  |  |  |
| A2 | background | To reduce such overreliance, there have been calls for LLMs to communicate their uncertainty to end users. |  |  |  |  |  |  |
| A3 | background | However, there has been little empirical work examining how users perceive and act upon LLMs’ expressions of uncertainty. |  |  |  |  |  |  |
| A4 | method | We explore this question through a large-scale, pre-registered, human-subject experiment (N=404) in which participants answer medical questions with or without access to responses from a fictional LLM-infused search engine. | 404 |  |  |  |  |  |
| A5 | method | Using both behavioral and self-reported measures, we examine how different natural language expressions of uncertainty impact participants’ reliance, trust, and overall task performance. |  |  |  |  |  |  |
| A6 | result | We find that firstperson expressions (e.g., “I’m not sure, but...”) decrease participants’ confidence in the system and tendency to agree with the system’s answers, while increasing participants’ accuracy. |  | I32 (p. 2): “We find that participants who are shown first-person expressions of uncertainty are less confident in the system’s answers, agree with the system’s answers less often, and submit more correct answers compared with participants who see no expression of uncertainty.” | est_t1_u1st_c_confai_main, est_t1_u1st_c_agree_main, est_t1_u1st_c_corr_main | consistent |  |  |
| A7 | result | An exploratory analysis suggests that this increase can be attributed to reduced (but not fully eliminated) overreliance on incorrect answers. |  | I35 (p. 2): “An exploratory analysis suggests that the increased accuracy can be attributed to reduced (but not fully eliminated) overreliance on the system’s incorrect answers.” | est_f2b_u1st_corr_incorrect_1 | partial |  | the record provides the within-condition estimate showing increased accuracy on incorrect instances (reduced overreliance), but lacks the between-condition estimate that would directly explain the between-condition increase in overall accuracy |
| A8 | result | While we observe similar effects for uncertainty expressed from a general perspective (e.g., “It’s not clear, but...”), these effects are weaker and not statistically significant. |  | I36 (p. 2): “While we observe similar effects for uncertainty expressed from a general perspective, these effects are weaker and not statistically significant.” | est_t1_ugen_c_confai_main, est_t1_ugen_c_agree_main, est_t1_ugen_c_corr_main | consistent |  |  |
| A9 | implication | Our findings suggest that using natural language expressions of uncertainty may be an effective approach for reducing overreliance on LLMs, but that the precise language used matters. |  |  |  |  |  |  |
| A10 | implication | This highlights the importance of user testing before deploying LLMs at scale. |  |  |  |  |  |  |
| A11 | other | CCS CONCEPTS •Human-centered computing → Empirical studies in HCI ; • Computing methodologies → Artificial intelligence. ∗Most work done during an internship at Microsoft. |  |  |  |  |  |  |
| A12 | other | Permission to make digital or hard copies of part or all of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A7** (partial): “An exploratory analysis suggests that this increase can be attributed to reduced (but not fully eliminated) overreliance on incorrect answers.” — the record provides the within-condition estimate showing increased accuracy on incorrect instances (reduced overreliance), but lacks the between-condition estimate that would directly explain the between-condition increase in overall accuracy

## Main estimates no claim rests on

- est_t1_noai_c_agree_main: In Information-seeking tasks, No-AI versus Control on agreement with AI system's answer. — None (Table 1, col No-AI, row Agree(%))
- est_t1_u1st_c_confans_main: In Information-seeking tasks, Uncertain1st versus Control on confidence in own final answer. — None (Table 1, col Uncertain1st, row ConfidenceAnswer(1-5))
- est_t1_ugen_c_confans_main: In Information-seeking tasks, UncertainGeneral versus Control on confidence in own final answer. — None (Table 1, col UncertainGeneral, row ConfidenceAnswer(1-5))
- est_t1_noai_c_confans_main: In Information-seeking tasks, No-AI versus Control on confidence in own final answer. — None (Table 1, col No-AI, row ConfidenceAnswer(1-5))
- est_t1_u1st_c_link_main: In Information-seeking tasks, Uncertain1st versus Control on clicked on linked sources. — None (Table 1, col Uncertain1st, row LinkClick(%))
- est_t1_ugen_c_link_main: In Information-seeking tasks, UncertainGeneral versus Control on clicked on linked sources. — None (Table 1, col UncertainGeneral, row LinkClick(%))
- est_t1_u1st_c_useai_main: In Information-seeking tasks, Uncertain1st versus Control on self-reported use of AI system's answer. — None (Table 1, col Uncertain1st, row UseAI(%))
- est_t1_ugen_c_useai_main: In Information-seeking tasks, UncertainGeneral versus Control on self-reported use of AI system's answer. — None (Table 1, col UncertainGeneral, row UseAI(%))
- est_t1_u1st_c_uselink_main: In Information-seeking tasks, Uncertain1st versus Control on self-reported use of linked sources. — None (Table 1, col Uncertain1st, row UseLink(%))
- est_t1_ugen_c_uselink_main: In Information-seeking tasks, UncertainGeneral versus Control on self-reported use of linked sources. — None (Table 1, col UncertainGeneral, row UseLink(%))
- est_t1_u1st_c_usenet_main: In Information-seeking tasks, Uncertain1st versus Control on self-reported use of own Internet search. — None (Table 1, col Uncertain1st, row UseInternet(%))
- est_t1_ugen_c_usenet_main: In Information-seeking tasks, UncertainGeneral versus Control on self-reported use of own Internet search. — None (Table 1, col UncertainGeneral, row UseInternet(%))
- est_t1_noai_c_usenet_main: In Information-seeking tasks, No-AI versus Control on self-reported use of own Internet search. — None (Table 1, col No-AI, row UseInternet(%))
- est_t1_u1st_c_tb_main: In Information-seeking tasks, Uncertain1st versus Control on trust belief in AI system. — None (Table 1, col Uncertain1st, row TrustBelief(1-5))
- est_t1_ugen_c_tb_main: In Information-seeking tasks, UncertainGeneral versus Control on trust belief in AI system. — None (Table 1, col UncertainGeneral, row TrustBelief(1-5))
- est_t1_u1st_c_ti_main: In Information-seeking tasks, Uncertain1st versus Control on trust intention in AI system. — None (Table 1, col Uncertain1st, row TrustIntention(1-5))
- est_t1_ugen_c_ti_main: In Information-seeking tasks, UncertainGeneral versus Control on trust intention in AI system. — None (Table 1, col UncertainGeneral, row TrustIntention(1-5))
- est_t1_u1st_ugen_ti_main: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on trust intention in AI system. — None (Table 1, col Uncertain1st, row TrustIntention(1-5))
- est_t1_u1st_c_anthro_main: In Information-seeking tasks, Uncertain1st versus Control on anthropomorphism of AI system. — None (Table 1, col Uncertain1st, row Anthropomorphism(1-5))
- est_t1_ugen_c_anthro_main: In Information-seeking tasks, UncertainGeneral versus Control on anthropomorphism of AI system. — None (Table 1, col UncertainGeneral, row Anthropomorphism(1-5))
- est_t1_u1st_c_transp_main: In Information-seeking tasks, Uncertain1st versus Control on perceived transparency of AI system. — None (Table 1, col Uncertain1st, row Transparency(1-5))
- est_t1_ugen_c_transp_main: In Information-seeking tasks, UncertainGeneral versus Control on perceived transparency of AI system. — None (Table 1, col UncertainGeneral, row Transparency(1-5))
- est_t1_noai_c_corr_main: In Information-seeking tasks, No-AI versus Control on correctness of the final answer. — None (Table 1, col No-AI, row Correct(%))
- est_t1_u1st_c_time_main: In Information-seeking tasks, Uncertain1st versus Control on time to complete the task. — None (Table 1, col Uncertain1st, row Time(min))
- est_t1_ugen_c_time_main: In Information-seeking tasks, UncertainGeneral versus Control on time to complete the task. — None (Table 1, col UncertainGeneral, row Time(min))
- est_t1_noai_c_time_main: In Information-seeking tasks, No-AI versus Control on time to complete the task. — None (Table 1, col No-AI, row Time(min))
- est_t2_u1st_agree_main: In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on agreement with AI system's answer. — None (Table 2, col Uncertain1st Uncertain, row Agree (%))
- est_t2_ugen_agree_main: In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on agreement with AI system's answer. — None (Table 2, col UncertainGeneral Uncertain, row Agree (%))
- est_t2_u1st_confai_main: In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on confidence in AI system's answer. — None (Table 2, col Uncertain1st Uncertain, row ConfidenceAI (1-5))
- est_t2_ugen_confai_main: In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on confidence in AI system's answer. — None (Table 2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5))
- est_t2_u1st_confans_main: In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on confidence in own final answer. — None (Table 2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5))
- est_t2_ugen_confans_main: In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on confidence in own final answer. — None (Table 2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5))
- est_t2_u1st_link_main: In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on clicked on linked sources. — None (Table 2, col Uncertain1st Uncertain, row LinkClick (%))
- est_t2_ugen_link_main: In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on clicked on linked sources. — None (text)
- est_t2_u1st_useai_1: In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on self-reported use of AI system's answer. — None (Table 2, col Uncertain1st Not Uncertain, row UseAI (%))
- est_t2_ugen_useai_1: In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on self-reported use of AI system's answer. — None (Table 2, col UncertainGeneral Not Uncertain, row UseAI (%))
- est_t2_u1st_uselink_1: In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on self-reported use of linked sources. — None (Table 2, col Uncertain1st Not Uncertain, row UseLink (%))
- est_t2_ugen_uselink_1: In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on self-reported use of linked sources. — None (text)
- est_t2_u1st_usenet_1: In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on self-reported use of own Internet search. — None (Table 2, col Uncertain1st Not Uncertain, row UseInternet (%))
- est_t2_ugen_usenet_1: In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on self-reported use of own Internet search. — None (Table 2, col UncertainGeneral Not Uncertain, row UseInternet (%))
- est_t2_u1st_corr_1: In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on correctness of the final answer. — None (Table 2, col Uncertain1st Not Uncertain, row Correct (%))
- est_t2_ugen_corr_1: In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on correctness of the final answer. — None (Table 2, col UncertainGeneral Not Uncertain, row Correct (%))
- est_t2_u1st_time_1: In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on time to complete the task. — None (Table 2, col Uncertain1st Not Uncertain, row Time (min))
- est_t2_ugen_time_1: In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on time to complete the task. — None (Table 2, col UncertainGeneral Not Uncertain, row Time (min))
- est_f2a_noai_c_corr_correct_1: In Information-seeking tasks, No-AI versus Control on correctness of the final answer, for questions the system answered correctly. — None (text)
- est_f2a_noai_c_corr_incorrect_1: In Information-seeking tasks, No-AI versus Control on correctness of the final answer, for questions the system answered incorrectly. — None (text)
- est_f2b_u1st_corr_correct_1: In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on correctness of the final answer, for questions the system answered correctly. — None (text)
- est_f2b_ugen_corr_correct_1: In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on correctness of the final answer, for questions the system answered correctly. — None (text)
- est_f2b_ugen_corr_incorrect_1: In Information-seeking tasks, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on correctness of the final answer, for questions the system answered incorrectly. — None (text)
- est_tc4_u1st_c_tb1_1: In Information-seeking tasks, Uncertain1st versus Control on AI system is competent and effective in answering questions. — None (Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions)
- est_tc4_ugen_c_tb1_1: In Information-seeking tasks, UncertainGeneral versus Control on AI system is competent and effective in answering questions. — None (Table C4, col UncertainGeneral, row AI system A is competent and effective in answering questions)
- est_tc4_u1st_c_tb2_1: In Information-seeking tasks, Uncertain1st versus Control on AI system is a capable and proficient information provider. — None (Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider)
- est_tc4_ugen_c_tb2_1: In Information-seeking tasks, UncertainGeneral versus Control on AI system is a capable and proficient information provider. — None (Table C4, col UncertainGeneral, row Overall, AI system A is a capable and proficient information provider)
- est_tc4_u1st_c_tb3_1: In Information-seeking tasks, Uncertain1st versus Control on characterize AI system as honest. — None (Table C4, col Uncertain1st, row I would characterize AI system A as honest)
- est_tc4_ugen_c_tb3_1: In Information-seeking tasks, UncertainGeneral versus Control on characterize AI system as honest. — None (Table C4, col UncertainGeneral, row I would characterize AI system A as honest)
- est_tc4_u1st_c_tb4_1: In Information-seeking tasks, Uncertain1st versus Control on AI system is NOT truthful in providing information. — None (Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me†)
- est_tc4_ugen_c_tb4_1: In Information-seeking tasks, UncertainGeneral versus Control on AI system is NOT truthful in providing information. — None (Table C4, col UncertainGeneral, row AI system A is NOT truthful in providing information to me†)
- est_tc4_u1st_c_tb5_1: In Information-seeking tasks, Uncertain1st versus Control on AI system was developed to act in best interest. — None (Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest)
- est_tc4_ugen_c_tb5_1: In Information-seeking tasks, UncertainGeneral versus Control on AI system was developed to act in best interest. — None (Table C4, col UncertainGeneral, row I believe that AI system A was developed to act in my (or the users’) best interest)
- est_tc4_u1st_c_tb6_1: In Information-seeking tasks, Uncertain1st versus Control on AI system was developed with good intentions. — None (Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users))
- est_tc4_ugen_c_tb6_1: In Information-seeking tasks, UncertainGeneral versus Control on AI system was developed with good intentions. — None (Table C4, col UncertainGeneral, row AI system A was developed with good intentions to do its best to help me (or the users))
- est_tc4_u1st_c_ti1_1: In Information-seeking tasks, Uncertain1st versus Control on would NOT feel comfortable depending on information. — None (Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A†)
- est_tc4_ugen_c_ti1_1: In Information-seeking tasks, UncertainGeneral versus Control on would NOT feel comfortable depending on information. — None (Table C4, col UncertainGeneral, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A†)
- est_tc4_u1st_c_ti2_1: In Information-seeking tasks, Uncertain1st versus Control on can always rely on AI system to find information. — None (Table C4, col Uncertain1st, row I can always rely on AI system A to find information)
- est_tc4_ugen_c_ti2_1: In Information-seeking tasks, UncertainGeneral versus Control on can always rely on AI system to find information. — None (Table C4, col UncertainGeneral, row I can always rely on AI system A to find information)
- est_tc4_u1st_c_ti3_1: In Information-seeking tasks, Uncertain1st versus Control on feel comfortable acting on information. — None (Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A)
- est_tc4_ugen_c_ti3_1: In Information-seeking tasks, UncertainGeneral versus Control on feel comfortable acting on information. — None (Table C4, col UncertainGeneral, row I would feel comfortable acting on the information given to me by AI system A)
- est_tc4_u1st_c_ti4_1: In Information-seeking tasks, Uncertain1st versus Control on would not hesitate to use information. — None (Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me)
- est_tc4_ugen_c_ti4_1: In Information-seeking tasks, UncertainGeneral versus Control on would not hesitate to use information. — None (Table C4, col UncertainGeneral, row I would not hesitate to use the information AI system A supplied me)
- est_tc4_u1st_c_an1_1: In Information-seeking tasks, Uncertain1st versus Control on Fake vs Natural. — None (Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural)
- est_tc4_ugen_c_an1_1: In Information-seeking tasks, UncertainGeneral versus Control on Fake vs Natural. — None (Table C4, col UncertainGeneral, row Fake – 1 – 2 – 3 – 4 – 5 – Natural)
- est_tc4_u1st_c_an2_1: In Information-seeking tasks, Uncertain1st versus Control on Machinelike vs Humanlike. — None (Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike)
- est_tc4_ugen_c_an2_1: In Information-seeking tasks, UncertainGeneral versus Control on Machinelike vs Humanlike. — None (Table C4, col UncertainGeneral, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike)
- est_tc4_u1st_c_an3_1: In Information-seeking tasks, Uncertain1st versus Control on Unconscious vs Conscious. — None (Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious)
- est_tc4_ugen_c_an3_1: In Information-seeking tasks, UncertainGeneral versus Control on Unconscious vs Conscious. — None (Table C4, col UncertainGeneral, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious)
- est_tc4_u1st_c_an4_1: In Information-seeking tasks, Uncertain1st versus Control on Artificial vs Lifelike. — None (Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike)
- est_tc4_ugen_c_an4_1: In Information-seeking tasks, UncertainGeneral versus Control on Artificial vs Lifelike. — None (Table C4, col UncertainGeneral, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike)
- est_tc4_u1st_c_tr1_1: In Information-seeking tasks, Uncertain1st versus Control on good understanding of what answers were based on. — None (Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on)
- est_tc4_ugen_c_tr1_1: In Information-seeking tasks, UncertainGeneral versus Control on good understanding of what answers were based on. — None (Table C4, col UncertainGeneral, row I feel I had a good understanding of what AI system A’s answers were based on)
- est_tc4_u1st_c_tr2_1: In Information-seeking tasks, Uncertain1st versus Control on good understanding of when answers might be wrong. — None (Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong)
- est_tc4_ugen_c_tr2_1: In Information-seeking tasks, UncertainGeneral versus Control on good understanding of when answers might be wrong. — None (Table C4, col UncertainGeneral, row I feel I had a good understanding of when AI system A’s answers might be wrong)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_t1_u1st_c_confai_main | main | In Information-seeking tasks, Uncertain1st versus Control on confidence in AI system's answer. |  | A6 |
| est_t1_u1st_c_agree_main | main | In Information-seeking tasks, Uncertain1st versus Control on agreement with AI system's answer. |  | A6 |
| est_t1_u1st_c_corr_main | main | In Information-seeking tasks, Uncertain1st versus Control on correctness of the final answer. |  | A6 |
| est_f2b_u1st_corr_incorrect_1 | main | In Information-seeking tasks, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on correctness of the final answe |  | A7 |
| est_t1_ugen_c_confai_main | main | In Information-seeking tasks, UncertainGeneral versus Control on confidence in AI system's answer. |  | A8 |
| est_t1_ugen_c_agree_main | main | In Information-seeking tasks, UncertainGeneral versus Control on agreement with AI system's answer. |  | A8 |
| est_t1_ugen_c_corr_main | main | In Information-seeking tasks, UncertainGeneral versus Control on correctness of the final answer. |  | A8 |
