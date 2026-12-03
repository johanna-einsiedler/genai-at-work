# The abstract's claims — An Analysis of Student Perceptions and Learning Impact of Large Language Models in Requirements Engineering Education (nd7ca7d7123a)

Two calls run 2026-12-03 16:02 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,211 input and 5,133 output tokens, about $0.08. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (7,811 characters, ending at heading: 2 Related Work), 43 sentences.

10 sentences, 2 results: 0 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 2 consistent, 0 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Nowadays, large language models (LLMs) are increasingly used in software engineering education. |  |  |  |  |  |  |
| A2 | background | However, evidence regarding their pedagogical value for improving Requirements Engineering (RE) education remains scant. |  |  |  |  |  |  |
| A3 | background | Past research has largely relied on small-scale or tool-centric evaluations, which are limited in their ability to provide meaningful insights into students’ perceptions and learning impact, necessary to guide the systematic integration of LLMs into curricula. |  |  |  |  |  |  |
| A4 | background | This work investigates the impact of using LLMs as co-analysts on student learning outcomes, student perceptions, and pedagogical feasibility in undergraduate RE education. |  |  |  |  |  |  |
| A5 | method | In a controlled experiment, we involved 238 undergraduate students studying Software Engineering. | 238 |  |  |  |  |  |
| A6 | method | We assigned participants the manual and LLM-assisted RE tasks and had them work on three RE learning activities: stakeholder analysis, development of user stories, and requirement prioritization and conflict detection. | three |  |  |  |  |  |
| A7 | method | The learning outcomes were assessed by structured rubrics addressing the quality of created artifacts, while student perceptions were measured through post-activity surveys and feedback forms. |  |  |  |  |  |  |
| A8 | method | Additionally, emotion and thematic analyses were performed to identify events that triggered these emotions. |  |  |  |  |  |  |
| A9 | result | Results suggest that LLM-supported co-analysis positively impacts student-created RE artifacts in terms of quality and consistency, particularly when addressing early-level problems or when used to convey structural information, while human insight remains critical for refinement and strategic-level cognitive processes. |  | I35 (p. 2): “We found that LLMs as co-analysts significantly improve the quality and consistency of the requirements engineering (RE) artifacts produced by students.” I37 (p. 2): “Students find LLMs to be an effective tool in the initial structuring phases of RE, but they are not ready to substitute human expertise regarding fine-tuning or higher-level thinking.” | est_SYN_d, est_SEM_d, est_PRA_d, est_INV_d, est_STK_d, est_Q12 | consistent |  |  |
| A10 | result | Emotion analysis shows a general acceptance with productive hesitancy, implying that LLMs are better off as human-guided co-analysts in RE education. |  | I38 (p. 2): “The emotion detection suggests general acceptance, implying that LLMs are better used cooperatively as guides rather than independent tools for teaching RE.” | est_EMO_DIM_adop, est_EMO_DIM_anx, est_EMO_DIM_conf, est_EMO_DIM_cur, est_EMO_DIM_eng, est_EMO_DIM_frust, est_EMO_DIM_ins, est_EMO_DIM_sat, est_EMO_DIM_self, est_EMO_DIM_soc, est_EMO_DIM_trust | consistent |  |  (note: The introduction restates the result but omits mentioning 'productive hesitancy'.) |

## Main estimates no claim rests on

- est_Q1: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q1: Support for identifying potential stakeholders. — None (Table 7, col Mean, row 1)
- est_Q2: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q2: Assistance in stakeholder classification. — None (Table 7, col Mean, row 2)
- est_Q3: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q3: Relevance of stakeholder suggestions. — None (Table 7, col Mean, row 3)
- est_Q4: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q4: Speed up stakeholder identification compared to manual. — None (Table 7, col Mean, row 4)
- est_Q5: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q5: Guidance for selecting elicitation techniques. — None (Table 7, col Mean, row 5)
- est_Q6: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q6: Appropriateness of elicitation suggestions. — None (Table 7, col Mean, row 6)
- est_Q7: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q7: Speed up elicitation planning compared to manual. — None (Table 7, col Mean, row 7)
- est_Q8: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q8: Usefulness of technique justifications. — None (Table 7, col Mean, row 8)
- est_Q9: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q9: Effectiveness of translating needs into user stories. — None (Table 7, col Mean, row 9)
- est_Q10: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q10: Adherence to standard story formats. — None (Table 7, col Mean, row 10)
- est_Q11: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q11: Generation of acceptance criteria. — None (Table 7, col Mean, row 11)
- est_Q13: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q13: Organization of stories into EPICs. — None (Table 7, col Mean, row 13)
- est_Q14: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q14: Confidence in completeness via INVEST. — None (Table 7, col Mean, row 14)
- est_Q15: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q15: Alignment of feedback with expert expectations. — None (Table 7, col Mean, row 15)
- est_Q16: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q16: Effectiveness in conflict detection. — None (Table 7, col Mean, row 16)
- est_Q17: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q17: Clarity of conflict explanations. — None (Table 7, col Mean, row 17)
- est_Q18: In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q18: Usefulness of conflict resolution suggestions. — None (Table 7, col Mean, row 18)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_SYN_d | main | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Syntactic correctness | 0.49 | A9 |
| est_SEM_d | main | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Semantic adequacy of  | 0.51 | A9 |
| est_PRA_d | main | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Pragmatic suitability | 0.56 | A9 |
| est_INV_d | main | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on INVEST compliance of  | 0.54 | A9 |
| est_STK_d | main | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Stakeholder coverage. | 0.84 | A9 |
| est_Q12 | main | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Survey Q12: Need to e |  | A9 |
| est_EMO_DIM_adop | supporting | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion d |  | A10 |
| est_EMO_DIM_anx | supporting | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion d |  | A10 |
| est_EMO_DIM_conf | supporting | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion d |  | A10 |
| est_EMO_DIM_cur | supporting | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion d |  | A10 |
| est_EMO_DIM_eng | supporting | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion d |  | A10 |
| est_EMO_DIM_frust | supporting | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion d |  | A10 |
| est_EMO_DIM_ins | supporting | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion d |  | A10 |
| est_EMO_DIM_sat | main | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion d |  | A10 |
| est_EMO_DIM_self | supporting | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion d |  | A10 |
| est_EMO_DIM_soc | supporting | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion d |  | A10 |
| est_EMO_DIM_trust | supporting | In Requirements Engineering (RE) tasks, LLM-assisted refinement versus Manual artifact creation on Educational emotion d |  | A10 |
