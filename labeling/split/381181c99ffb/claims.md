# The abstract's claims — AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice (381181c99ffb)

Two calls run 2026-10-31 03:07 with gemini-3.1-pro-preview, prompt version de773e57b5; 27,388 input and 12,204 output tokens, about $0.20. The abstract as printed in the PDF (p. 3, anchored); the introduction pp. 3–6 (15,809 characters, ending at heading: 3. Methodology), 90 sentences.

9 sentences, 5 results: 1 with a number, 4 without (4 given one by the introduction); 5 restated in the introduction. Against the record: 0 exact, 3 consistent, 2 partial, 0 none; 9/12 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative AI is set to transform the legal profession, though its most promising uses and ultimate effects are still unclear. |  |  |  |  |  |  |
| A2 | background | While AI models like GPT-4 improve ef ﬁciency, they can also “hallucinate” and may undermine legal judgment, particularly in complex tasks typically handled by skilled lawyers. |  |  |  |  |  |  |
| A3 | other | This article examines two emerging AI innovations that may mitigate these concerns: Retrieval Augmented Generation (RAG), which grounds AI-powered analysis in legal sources, and AI reasoning models, which structure complex reasoning before generating output. | two |  |  |  |  |  |
| A4 | method | We conduct the ﬁrst randomized controlled trial assessing these technologies, assigning upper-level law students to complete legal tasks using a RAG-powered legal AI tool (Vincent AI, 2024), an AI reasoning model (OpenAI ’s o1-preview), or no AI. |  |  |  |  |  |  |
| A5 | result | We ﬁnd that both AI tools signi ﬁcantly enhance legal work quality, a marked contrast with previous research examining older large language models like GPT-4. |  | I37 (p. 4): “Also, with respect to at least four of the six tasks, access to AI tools considerably improves the quality of legal work product.” I38 (p. 4): “While the speed-related gains are comparable in magnitude to those observed in prior research examining the impact of GPT-4 on lawyering, the quality enhancements of AI-augmented legal work product mark a signiﬁcant departure from the ﬁndings of earlier studies.” | e_t2_vincent_1, e_t2_o1_1, e_t4_t1_v_1, e_t4_t3_v_1, e_t4_t5_v_1, e_t4_t6_v_1, e_t4_t1_o_1, e_t4_t3_o_1, e_t4_t6_o_1 | consistent | four (I37): rounded in e_t2_vincent_1.mean_ref; six (I37): not printed; 4 (I38): rounded in e_t2_vincent_1.mean_ref |  |
| A6 | result | Moreover, these newer models appear to maintain the ef ﬁciency bene ﬁts associated with older AI technologies. |  | I38 (p. 4): “While the speed-related gains are comparable in magnitude to those observed in prior research examining the impact of GPT-4 on lawyering, the quality enhancements of AI-augmented legal work product mark a signiﬁcant departure from the ﬁndings of earlier studies.” | e_t10_t1_v_1, e_t10_t1_o_1, e_t10_t2_v_1, e_t10_t2_o_1, e_t10_t3_v_1, e_t10_t3_o_1, e_t10_t4_v_1, e_t10_t4_o_1, e_t10_t5_v_1, e_t10_t5_o_1, e_t10_t6_v_1, e_t10_t6_o_1 | consistent | 4 (I38): rounded in e_t10_t4_o_1.quote |  ⚑ every stated number printed, but not called exact |
| A7 | result | Our ﬁndings also show that these AI tools signiﬁcantly boost productivity in ﬁve out of six tested legal tasks, with statistically signi ﬁcant gains of anywhere from 50% to 130%. | ﬁve, six, 50%, 130% | I36 (p. 4): “The ﬁndings reveal that access to both Vincent AI and o1-preview lead to substantial, statistically signiﬁcant improvements in the speed of lawyering.” | e_t12_t1_v_1, e_t12_t1_o_1, e_t12_t2_v_1, e_t12_t2_o_1, e_t12_t3_v_1, e_t12_t3_o_1, e_t12_t4_v_1, e_t12_t4_o_1, e_t12_t5_v_1, e_t12_t5_o_1, e_t12_t6_v_1, e_t12_t6_o_1 | partial | six (abstract): exact in e_t12_t1_v_1.text_quote; 50% (abstract): exact in e_t12_t1_v_1.text_quote; 130% (abstract): exact in e_t12_t1_o_1.text_quote | The record provides the raw productivity estimates showing gains in five out of six tasks, but lacks the computed percentages (50% and 130%) which are derived from these raw estimates and the reference means. ⚑ every stated number printed, but not called exact (note: The introduction restates the productivity finding generally as speed improvements but omits the specific percentages and task count.) |
| A8 | result | They perform exceptionally well in complex tasks like drafting persuasive letters and analyzing complaints. |  | I43 (p. 4): “On the one hand, we ﬁnd no evidence that overall accuracy scores —which depend on whether work product includes and properly characterizes the most relevant legal authorities and facts —signiﬁcantly improve with access to Vincent AI, aside from a single task-speciﬁc gain with respect to analyzing a complaint.” I46 (p. 4): “Most notably, in addition to enhancing clarity, organization, and professionalism, o1-preview produces substantial improvements in the strength of legal analysis —reﬂecting logical coherence” I47 (p. 5): “and nuanced reasoning —especially in the two most analytically demanding tasks we test.” | e_t4_t3_v_1, e_t4_t3_o_1, e_t4_t6_v_1, e_t4_t6_o_1, e_t5_t3_v_1, e_t5_t3_o_1, e_t5_t6_v_1, e_t5_t6_o_1, e_t6_t3_v_1, e_t6_t3_o_1, e_t6_t6_v_1, e_t6_t6_o_1 | consistent | one (I43): exact in e_t4_t3_v_1.effect_reported; two (I47): rounded in e_t4_t6_v_1.sd_ref |  ⚑ every stated number printed, but not called exact |
| A9 | result | Notably, o1preview improves the analytical depth of work product and Vincent AI avoids introducing more hallucinations, suggesting that integrating domain-speci ﬁc RAG capabilities with reasoning models could yield even larger improvements. |  | I44 (p. 4): “On the other hand, Vincent AIsupported work appears to contain fewer “hallucinated” citations to nonexistent source materials (3 total) than work produced using o1-preview (11 total).” I46 (p. 4): “Most notably, in addition to enhancing clarity, organization, and professionalism, o1-preview produces substantial improvements in the strength of legal analysis —reﬂecting logical coherence” I54 (p. 5): “Considered together, however, they are even more noteworthy: these two AI technologies enhance legal work in distinct yet complementary ways.” I57 (p. 5): “By contrast, o1preview offers technological improvements to foundation models, which can be integrated into legal AI tools like Vincent AI.” | e_t3_anal_o1_1 | partial | 3 (I44): not printed; 11 (I44): not printed; two (I54): rounded in e_t3_anal_o1_1.sd_ref | The record provides the positive effect of o1-preview on analysis, but it lacks the raw counts of hallucinated citations (3 for Vincent AI and 11 for o1-preview) mentioned in the claim's supporting sentences. (note: Mixes findings with an implication.) |

## Claims the record does not back in full

- **A7** (partial): “Our ﬁndings also show that these AI tools signiﬁcantly boost productivity in ﬁve out of six tested legal tasks, with statistically signi ﬁcant gains of anywhere from 50% to 130%.” — The record provides the raw productivity estimates showing gains in five out of six tasks, but lacks the computed percentages (50% and 130%) which are derived from these raw estimates and the reference means.
- **A9** (partial): “Notably, o1preview improves the analytical depth of work product and Vincent AI avoids introducing more hallucinations, suggesting that integrating domain-speci ﬁc RAG capabilities with reasoning models could yield even larger improvements.” — The record provides the positive effect of o1-preview on analysis, but it lacks the raw counts of hallucinated citations (3 for Vincent AI and 11 for o1-preview) mentioned in the claim's supporting sentences.

## Main estimates no claim rests on

- e_t3_acc_vincent_1: In all tasks pooled, Vincent AI vs No AI on Accuracy for full sample — 0.03 (Table 3, col With participant FEs Effect, row Accuracy)
- e_t3_acc_o1_1: In all tasks pooled, o1-preview vs No AI on Accuracy for full sample — 0.10 (Table 3, col With participant FEs Effect, row Accuracy)
- e_t3_anal_vincent_1: In all tasks pooled, Vincent AI vs No AI on Analysis for full sample — 0.17 (Table 3, col With participant FEs Effect, row Analysis)
- e_t3_org_vincent_1: In all tasks pooled, Vincent AI vs No AI on Organization for full sample — 0.25 ∗ (Table 3, col With participant FEs Effect, row Organization)
- e_t3_org_o1_1: In all tasks pooled, o1-preview vs No AI on Organization for full sample — 0.63 ∗∗∗ (Table 3, col With participant FEs Effect, row Organization)
- e_t3_clar_vincent_1: In all tasks pooled, Vincent AI vs No AI on Clarity for full sample — 0.47 ∗∗∗ (Table 3, col With participant FEs Effect, row Clarity)
- e_t3_clar_o1_1: In all tasks pooled, o1-preview vs No AI on Clarity for full sample — 0.61 ∗∗∗ (Table 3, col With participant FEs Effect, row Clarity)
- e_t3_prof_vincent_1: In all tasks pooled, Vincent AI vs No AI on Professionalism for full sample — 0.43 ∗∗∗ (Table 3, col With participant FEs Effect, row Professionalism)
- e_t3_prof_o1_1: In all tasks pooled, o1-preview vs No AI on Professionalism for full sample — 0.95 ∗∗∗ (Table 3, col With participant FEs Effect, row Professionalism)
- e_t4_t2_v_1: In Draft legal memo, Vincent AI vs No AI on Total Score for full sample — 0.23 (Table 4, col With participant FEs Effect, row Draft legal memo)
- e_t4_t2_o_1: In Draft legal memo, o1-preview vs No AI on Total Score for full sample — 0.10 (Table 4, col With participant FEs Effect, row Draft legal memo)
- e_t4_t4_v_1: In Draft NDA, Vincent AI vs No AI on Total Score for full sample — /C0 0.43 (Table 4, col With participant FEs Effect, row Draft NDA)
- e_t4_t4_o_1: In Draft NDA, o1-preview vs No AI on Total Score for full sample — /C0 0.08 (Table 4, col With participant FEs Effect, row Draft NDA)
- e_t4_t5_o_1: In Draft motion to consolidate, o1-preview vs No AI on Total Score for full sample — 0.41 (Table 4, col With participant FEs Effect, row Draft motion to consolidate)
- e_t5_t1_v_1: In Draft client email, Vincent AI vs No AI on Accuracy for full sample — /C0 0.05 (Table 5, col Effect, row Draft client email)
- e_t5_t1_o_1: In Draft client email, o1-preview vs No AI on Accuracy for full sample — /C0 0.21 (Table 5, col Effect, row Draft client email)
- e_t5_t2_v_1: In Draft legal memo, Vincent AI vs No AI on Accuracy for full sample — 0.09 (Table 5, col Effect, row Draft legal memo)
- e_t5_t2_o_1: In Draft legal memo, o1-preview vs No AI on Accuracy for full sample — /C0 0.67** (Table 5, col Effect, row Draft legal memo)
- e_t5_t4_v_1: In Draft NDA, Vincent AI vs No AI on Accuracy for full sample — /C0 0.60* (Table 5, col Effect, row Draft NDA)
- e_t5_t4_o_1: In Draft NDA, o1-preview vs No AI on Accuracy for full sample — /C0 0.05 (Table 5, col Effect, row Draft NDA)
- e_t5_t5_v_1: In Draft motion to consolidate, Vincent AI vs No AI on Accuracy for full sample — /C0 0.05 (Table 5, col Effect, row Draft motion to consolidate)
- e_t5_t5_o_1: In Draft motion to consolidate, o1-preview vs No AI on Accuracy for full sample — /C0 0.27 (Table 5, col Effect, row Draft motion to consolidate)
- e_t6_t1_v_1: In Draft client email, Vincent AI vs No AI on Analysis for full sample — 0.04 (Table 6, col Effect, row Draft client email)
- e_t6_t1_o_1: In Draft client email, o1-preview vs No AI on Analysis for full sample — /C0 0.02 (Table 6, col Effect, row Draft client email)
- e_t6_t2_v_1: In Draft legal memo, Vincent AI vs No AI on Analysis for full sample — 0.16 (Table 6, col Effect, row Draft legal memo)
- e_t6_t2_o_1: In Draft legal memo, o1-preview vs No AI on Analysis for full sample — /C0 0.24 (Table 6, col Effect, row Draft legal memo)
- e_t6_t4_v_1: In Draft NDA, Vincent AI vs No AI on Analysis for full sample — /C0 0.66** (Table 6, col Effect, row Draft NDA)
- e_t6_t4_o_1: In Draft NDA, o1-preview vs No AI on Analysis for full sample — /C0 0.02 (Table 6, col Effect, row Draft NDA)
- e_t6_t5_v_1: In Draft motion to consolidate, Vincent AI vs No AI on Analysis for full sample — 0.16 (Table 6, col Effect, row Draft motion to consolidate)
- e_t6_t5_o_1: In Draft motion to consolidate, o1-preview vs No AI on Analysis for full sample — 0.16 (Table 6, col Effect, row Draft motion to consolidate)
- e_t7_t1_v_1: In Draft client email, Vincent AI vs No AI on Organization for full sample — 0.08 (Table 7, col Effect, row Draft client email)
- e_t7_t1_o_1: In Draft client email, o1-preview vs No AI on Organization for full sample — 0.49 (Table 7, col Effect, row Draft client email)
- e_t7_t2_v_1: In Draft legal memo, Vincent AI vs No AI on Organization for full sample — /C0 0.07 (Table 7, col Effect, row Draft legal memo)
- e_t7_t2_o_1: In Draft legal memo, o1-preview vs No AI on Organization for full sample — 0.19 (Table 7, col Effect, row Draft legal memo)
- e_t7_t3_v_1: In Analysis of complaint, Vincent AI vs No AI on Organization for full sample — 1.16*** (Table 7, col Effect, row Analysis of complaint)
- e_t7_t3_o_1: In Analysis of complaint, o1-preview vs No AI on Organization for full sample — 1.05*** (Table 7, col Effect, row Analysis of complaint)
- e_t7_t4_v_1: In Draft NDA, Vincent AI vs No AI on Organization for full sample — /C0 0.49 (Table 7, col Effect, row Draft NDA)
- e_t7_t4_o_1: In Draft NDA, o1-preview vs No AI on Organization for full sample — /C0 0.11 (Table 7, col Effect, row Draft NDA)
- e_t7_t5_v_1: In Draft motion to consolidate, Vincent AI vs No AI on Organization for full sample — 0.63* (Table 7, col Effect, row Draft motion to consolidate)
- e_t7_t5_o_1: In Draft motion to consolidate, o1-preview vs No AI on Organization for full sample — 0.81** (Table 7, col Effect, row Draft motion to consolidate)
- e_t7_t6_v_1: In Draft persuasive letter, Vincent AI vs No AI on Organization for full sample — 0.18 (Table 7, col Effect, row Draft persuasive letter)
- e_t7_t6_o_1: In Draft persuasive letter, o1-preview vs No AI on Organization for full sample — 1.51*** (Table 7, col Effect, row Draft persuasive letter)
- e_t8_t1_v_1: In Draft client email, Vincent AI vs No AI on Clarity for full sample — 0.58* (Table 8, col Effect, row Draft client email)
- e_t8_t1_o_1: In Draft client email, o1-preview vs No AI on Clarity for full sample — 1.27*** (Table 8, col Effect, row Draft client email)
- e_t8_t2_v_1: In Draft legal memo, Vincent AI vs No AI on Clarity for full sample — 0.55* (Table 8, col Effect, row Draft legal memo)
- e_t8_t2_o_1: In Draft legal memo, o1-preview vs No AI on Clarity for full sample — 0.16 (Table 8, col Effect, row Draft legal memo)
- e_t8_t3_v_1: In Analysis of complaint, Vincent AI vs No AI on Clarity for full sample — 0.84** (Table 8, col Effect, row Analysis of complaint)
- e_t8_t3_o_1: In Analysis of complaint, o1-preview vs No AI on Clarity for full sample — 0.71** (Table 8, col Effect, row Analysis of complaint)
- e_t8_t4_v_1: In Draft NDA, Vincent AI vs No AI on Clarity for full sample — /C0 0.46 (Table 8, col Effect, row Draft NDA)
- e_t8_t4_o_1: In Draft NDA, o1-preview vs No AI on Clarity for full sample — /C0 0.07 (Table 8, col Effect, row Draft NDA)
- e_t8_t5_v_1: In Draft motion to consolidate, Vincent AI vs No AI on Clarity for full sample — 0.33 (Table 8, col Effect, row Draft motion to consolidate)
- e_t8_t5_o_1: In Draft motion to consolidate, o1-preview vs No AI on Clarity for full sample — 0.16 (Table 8, col Effect, row Draft motion to consolidate)
- e_t8_t6_v_1: In Draft persuasive letter, Vincent AI vs No AI on Clarity for full sample — 0.88*** (Table 8, col Effect, row Draft persuasive letter)
- e_t8_t6_o_1: In Draft persuasive letter, o1-preview vs No AI on Clarity for full sample — 1.29*** (Table 8, col Effect, row Draft persuasive letter)
- e_t9_t1_v_1: In Draft client email, Vincent AI vs No AI on Professionalism for full sample — 0.36 (Table 9, col Effect, row Draft client email)
- e_t9_t1_o_1: In Draft client email, o1-preview vs No AI on Professionalism for full sample — 1.26*** (Table 9, col Effect, row Draft client email)
- e_t9_t2_v_1: In Draft legal memo, Vincent AI vs No AI on Professionalism for full sample — 0.44 (Table 9, col Effect, row Draft legal memo)
- e_t9_t2_o_1: In Draft legal memo, o1-preview vs No AI on Professionalism for full sample — 0.68** (Table 9, col Effect, row Draft legal memo)
- e_t9_t3_v_1: In Analysis of complaint, Vincent AI vs No AI on Professionalism for full sample — 1.41*** (Table 9, col Effect, row Analysis of complaint)
- e_t9_t3_o_1: In Analysis of complaint, o1-preview vs No AI on Professionalism for full sample — 1.40*** (Table 9, col Effect, row Analysis of complaint)
- e_t9_t4_v_1: In Draft NDA, Vincent AI vs No AI on Professionalism for full sample — /C0 0.33 (Table 9, col Effect, row Draft NDA)
- e_t9_t4_o_1: In Draft NDA, o1-preview vs No AI on Professionalism for full sample — /C0 0.18 (Table 9, col Effect, row Draft NDA)
- e_t9_t5_v_1: In Draft motion to consolidate, Vincent AI vs No AI on Professionalism for full sample — 0.35 (Table 9, col Effect, row Draft motion to consolidate)
- e_t9_t5_o_1: In Draft motion to consolidate, o1-preview vs No AI on Professionalism for full sample — 0.82** (Table 9, col Effect, row Draft motion to consolidate)
- e_t9_t6_v_1: In Draft persuasive letter, Vincent AI vs No AI on Professionalism for full sample — 0.40 (Table 9, col Effect, row Draft persuasive letter)
- e_t9_t6_o_1: In Draft persuasive letter, o1-preview vs No AI on Professionalism for full sample — 1.75*** (Table 9, col Effect, row Draft persuasive letter)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| e_t2_vincent_1 | main | In all tasks pooled, Vincent AI vs No AI on Total Score for full sample | 0.27*** | A5 |
| e_t2_o1_1 | main | In all tasks pooled, o1-preview vs No AI on Total Score for full sample | 0.53*** | A5 |
| e_t4_t1_v_1 | main | In Draft client email, Vincent AI vs No AI on Total Score for full sample | 0.28* | A5 |
| e_t4_t3_v_1 | main | In Analysis of complaint, Vincent AI vs No AI on Total Score for full sample | 1.00*** | A5, A8 |
| e_t4_t5_v_1 | main | In Draft motion to consolidate, Vincent AI vs No AI on Total Score for full sample | 0.28* | A5 |
| e_t4_t6_v_1 | main | In Draft persuasive letter, Vincent AI vs No AI on Total Score for full sample | 0.28* | A5, A8 |
| e_t4_t1_o_1 | main | In Draft client email, o1-preview vs No AI on Total Score for full sample | 0.56* | A5 |
| e_t4_t3_o_1 | main | In Analysis of complaint, o1-preview vs No AI on Total Score for full sample | 0.94*** | A5, A8 |
| e_t4_t6_o_1 | main | In Draft persuasive letter, o1-preview vs No AI on Total Score for full sample | 1.28*** | A5, A8 |
| e_t10_t1_v_1 | main | In Draft client email, Vincent AI vs No AI on Time spent for full sample | /C0 0.17*** | A6 |
| e_t10_t1_o_1 | main | In Draft client email, o1-preview vs No AI on Time spent for full sample | /C0 0.05 | A6 |
| e_t10_t2_v_1 | main | In Draft legal memo, Vincent AI vs No AI on Time spent for full sample | /C0 0.18*** | A6 |
| e_t10_t2_o_1 | main | In Draft legal memo, o1-preview vs No AI on Time spent for full sample | /C0 0.20*** | A6 |
| e_t10_t3_v_1 | main | In Analysis of complaint, Vincent AI vs No AI on Time spent for full sample | /C0 0.25*** | A6 |
| e_t10_t3_o_1 | main | In Analysis of complaint, o1-preview vs No AI on Time spent for full sample | /C0 0.22*** | A6 |
| e_t10_t4_v_1 | main | In Draft NDA, Vincent AI vs No AI on Time spent for full sample | /C0 0.06 | A6 |
| e_t10_t4_o_1 | main | In Draft NDA, o1-preview vs No AI on Time spent for full sample | /C0 0.02 | A6 |
| e_t10_t5_v_1 | main | In Draft motion to consolidate, Vincent AI vs No AI on Time spent for full sample | /C0 0.17*** | A6 |
| e_t10_t5_o_1 | main | In Draft motion to consolidate, o1-preview vs No AI on Time spent for full sample | /C0 0.21*** | A6 |
| e_t10_t6_v_1 | main | In Draft persuasive letter, Vincent AI vs No AI on Time spent for full sample | /C0 0.17*** | A6 |
| e_t10_t6_o_1 | main | In Draft persuasive letter, o1-preview vs No AI on Time spent for full sample | /C0 0.16*** | A6 |
| e_t12_t1_v_1 | main | In Draft client email, Vincent AI vs No AI on Productivity for full sample | 17.16*** | A7 |
| e_t12_t1_o_1 | main | In Draft client email, o1-preview vs No AI on Productivity for full sample | 4.97 | A7 |
| e_t12_t2_v_1 | main | In Draft legal memo, Vincent AI vs No AI on Productivity for full sample | 19.27*** | A7 |
| e_t12_t2_o_1 | main | In Draft legal memo, o1-preview vs No AI on Productivity for full sample | 25.86*** | A7 |
| e_t12_t3_v_1 | main | In Analysis of complaint, Vincent AI vs No AI on Productivity for full sample | 26.08*** | A7 |
| e_t12_t3_o_1 | main | In Analysis of complaint, o1-preview vs No AI on Productivity for full sample | 22.07*** | A7 |
| e_t12_t4_v_1 | main | In Draft NDA, Vincent AI vs No AI on Productivity for full sample | 15.72 | A7 |
| e_t12_t4_o_1 | main | In Draft NDA, o1-preview vs No AI on Productivity for full sample | 3.24 | A7 |
| e_t12_t5_v_1 | main | In Draft motion to consolidate, Vincent AI vs No AI on Productivity for full sample | 17.16*** | A7 |
| e_t12_t5_o_1 | main | In Draft motion to consolidate, o1-preview vs No AI on Productivity for full sample | 32.11*** | A7 |
| e_t12_t6_v_1 | main | In Draft persuasive letter, Vincent AI vs No AI on Productivity for full sample | 17.16*** | A7 |
| e_t12_t6_o_1 | main | In Draft persuasive letter, o1-preview vs No AI on Productivity for full sample | 38.01*** | A7 |
| e_t5_t3_v_1 | main | In Analysis of complaint, Vincent AI vs No AI on Accuracy for full sample | 0.95*** | A8 |
| e_t5_t3_o_1 | main | In Analysis of complaint, o1-preview vs No AI on Accuracy for full sample | 0.98*** | A8 |
| e_t5_t6_v_1 | main | In Draft persuasive letter, Vincent AI vs No AI on Accuracy for full sample | /C0 0.05 | A8 |
| e_t5_t6_o_1 | main | In Draft persuasive letter, o1-preview vs No AI on Accuracy for full sample | 0.85*** | A8 |
| e_t6_t3_v_1 | main | In Analysis of complaint, Vincent AI vs No AI on Analysis for full sample | 1.02*** | A8 |
| e_t6_t3_o_1 | main | In Analysis of complaint, o1-preview vs No AI on Analysis for full sample | 0.97*** | A8 |
| e_t6_t6_v_1 | main | In Draft persuasive letter, Vincent AI vs No AI on Analysis for full sample | 0.35 | A8 |
| e_t6_t6_o_1 | main | In Draft persuasive letter, o1-preview vs No AI on Analysis for full sample | 1.38*** | A8 |
| e_t3_anal_o1_1 | main | In all tasks pooled, o1-preview vs No AI on Analysis for full sample | 0.36 ∗∗∗ | A9 |
