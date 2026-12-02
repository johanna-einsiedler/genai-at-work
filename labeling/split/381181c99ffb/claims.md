# The abstract's claims — AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice (381181c99ffb)

Two calls run 2026-11-30 23:25 with gemini-3.1-pro-preview, prompt version de773e57b5; 40,502 input and 13,440 output tokens, about $0.24. The abstract as printed in the PDF (p. 3, anchored); the introduction pp. 3–6 (15,809 characters, ending at heading: 3. Methodology), 90 sentences.

9 sentences, 5 results: 1 with a number, 4 without (4 given one by the introduction); 5 restated in the introduction. Against the record: 0 exact, 3 consistent, 2 partial, 0 none; 7/12 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative AI is set to transform the legal profession, though its most promising uses and ultimate effects are still unclear. |  |  |  |  |  |  |
| A2 | background | While AI models like GPT-4 improve ef ﬁciency, they can also “hallucinate” and may undermine legal judgment, particularly in complex tasks typically handled by skilled lawyers. |  |  |  |  |  |  |
| A3 | other | This article examines two emerging AI innovations that may mitigate these concerns: Retrieval Augmented Generation (RAG), which grounds AI-powered analysis in legal sources, and AI reasoning models, which structure complex reasoning before generating output. | two |  |  |  |  |  |
| A4 | method | We conduct the ﬁrst randomized controlled trial assessing these technologies, assigning upper-level law students to complete legal tasks using a RAG-powered legal AI tool (Vincent AI, 2024), an AI reasoning model (OpenAI ’s o1-preview), or no AI. |  |  |  |  |  |  |
| A5 | result | We ﬁnd that both AI tools signi ﬁcantly enhance legal work quality, a marked contrast with previous research examining older large language models like GPT-4. |  | I37 (p. 4): “Also, with respect to at least four of the six tasks, access to AI tools considerably improves the quality of legal work product.” I38 (p. 4): “While the speed-related gains are comparable in magnitude to those observed in prior research examining the impact of GPT-4 on lawyering, the quality enhancements of AI-augmented legal work product mark a signiﬁcant departure from the ﬁndings of earlier studies.” | E_T_V_O1_pooled_main, E_T_o_O1_pooled_main | consistent | four (I37): rounded in E_T_V_O1_pooled_main.mean_ref; six (I37): not printed; 4 (I38): rounded in E_T_V_O1_pooled_main.mean_ref |  |
| A6 | result | Moreover, these newer models appear to maintain the ef ﬁciency bene ﬁts associated with older AI technologies. |  | I38 (p. 4): “While the speed-related gains are comparable in magnitude to those observed in prior research examining the impact of GPT-4 on lawyering, the quality enhancements of AI-augmented legal work product mark a signiﬁcant departure from the ﬁndings of earlier studies.” | E_T1_V_O9_main, E_T1_o_O9_main, E_T2_V_O9_main, E_T2_o_O9_main, E_T3_V_O9_1, E_T3_o_O9_1, E_T4_V_O9_1, E_T4_o_O9_1, E_T5_V_O9_main, E_T5_o_O9_main, E_T6_V_O9_main, E_T6_o_O9_main | consistent | 4 (I38): rounded in E_T4_o_O9_1.quote |  ⚑ every stated number printed, but not called exact |
| A7 | result | Our ﬁndings also show that these AI tools signiﬁcantly boost productivity in ﬁve out of six tested legal tasks, with statistically signi ﬁcant gains of anywhere from 50% to 130%. | ﬁve, six, 50%, 130% | I36 (p. 4): “The ﬁndings reveal that access to both Vincent AI and o1-preview lead to substantial, statistically signiﬁcant improvements in the speed of lawyering.” | E_T1_V_O11_pct, E_T1_o_O11_pct, E_T2_V_O11_pct, E_T2_o_O11_pct, E_T3_V_O11_2, E_T3_o_O11_2, E_T4_V_O11_2, E_T4_o_O11_2, E_T5_V_O11_supp, E_T5_o_O11_supp, E_T6_V_O11_supp, E_T6_o_O11_pct | partial | six (abstract): rounded in E_T1_o_O11_pct.quote; 50% (abstract): not printed; 130% (abstract): not printed | The record prints percentage changes like 48.8% and 131.4% rather than exactly 50% and 130%. It also lacks an explicit count of 'five' out of 'six' tasks. (note: The introduction restates the productivity finding generally as speed improvements but omits the specific percentages and task count.) |
| A8 | result | They perform exceptionally well in complex tasks like drafting persuasive letters and analyzing complaints. |  | I43 (p. 4): “On the one hand, we ﬁnd no evidence that overall accuracy scores —which depend on whether work product includes and properly characterizes the most relevant legal authorities and facts —signiﬁcantly improve with access to Vincent AI, aside from a single task-speciﬁc gain with respect to analyzing a complaint.” I46 (p. 4): “Most notably, in addition to enhancing clarity, organization, and professionalism, o1-preview produces substantial improvements in the strength of legal analysis —reﬂecting logical coherence” I47 (p. 5): “and nuanced reasoning —especially in the two most analytically demanding tasks we test.” | E_T3_V_O1_main, E_T3_o_O1_main, E_T6_V_O1_main, E_T6_o_O1_main, E_T3_V_O2_main, E_T3_o_O3_main, E_T6_o_O3_main | consistent | one (I43): exact in E_T3_V_O1_main.effect_reported; two (I47): rounded in E_T6_V_O1_main.sd_ref |  ⚑ every stated number printed, but not called exact |
| A9 | result | Notably, o1preview improves the analytical depth of work product and Vincent AI avoids introducing more hallucinations, suggesting that integrating domain-speci ﬁc RAG capabilities with reasoning models could yield even larger improvements. |  | I44 (p. 4): “On the other hand, Vincent AIsupported work appears to contain fewer “hallucinated” citations to nonexistent source materials (3 total) than work produced using o1-preview (11 total).” I46 (p. 4): “Most notably, in addition to enhancing clarity, organization, and professionalism, o1-preview produces substantial improvements in the strength of legal analysis —reﬂecting logical coherence” I54 (p. 5): “Considered together, however, they are even more noteworthy: these two AI technologies enhance legal work in distinct yet complementary ways.” I57 (p. 5): “By contrast, o1preview offers technological improvements to foundation models, which can be integrated into legal AI tools like Vincent AI.” | E_T_o_O3_pooled_main | partial | 3 (I44): not printed; 11 (I44): not printed; two (I54): rounded in E_T_o_O3_pooled_main.sd_ref | The record supports the improvement in analytical depth for o1-preview, but lacks any estimates for the aggregate hallucination counts (3 and 11) stated in the introduction. (note: Mixes findings with an implication.) |

## Claims the record does not back in full

- **A7** (partial): “Our ﬁndings also show that these AI tools signiﬁcantly boost productivity in ﬁve out of six tested legal tasks, with statistically signi ﬁcant gains of anywhere from 50% to 130%.” — The record prints percentage changes like 48.8% and 131.4% rather than exactly 50% and 130%. It also lacks an explicit count of 'five' out of 'six' tasks.
- **A9** (partial): “Notably, o1preview improves the analytical depth of work product and Vincent AI avoids introducing more hallucinations, suggesting that integrating domain-speci ﬁc RAG capabilities with reasoning models could yield even larger improvements.” — The record supports the improvement in analytical depth for o1-preview, but lacks any estimates for the aggregate hallucination counts (3 and 11) stated in the introduction.

## Main estimates no claim rests on

- E_T_V_O2_pooled_main: In Pooled tasks, Vincent AI versus No AI on Accuracy. — 0.03 (Table 3, col With participant FEs Effect, row Vincent AI)
- E_T_o_O2_pooled_main: In Pooled tasks, o1-preview versus No AI on Accuracy. — 0.10 (Table 3, col With participant FEs Effect, row o1-preview)
- E_T_V_O3_pooled_main: In Pooled tasks, Vincent AI versus No AI on Analysis. — 0.17 (Table 3, col With participant FEs Effect, row Vincent AI)
- E_T_V_O4_pooled_main: In Pooled tasks, Vincent AI versus No AI on Organization. — 0.25 * (Table 3, col With participant FEs Effect, row Vincent AI)
- E_T_o_O4_pooled_main: In Pooled tasks, o1-preview versus No AI on Organization. — 0.63 *** (Table 3, col With participant FEs Effect, row o1-preview)
- E_T_V_O5_pooled_main: In Pooled tasks, Vincent AI versus No AI on Clarity. — 0.47 *** (Table 3, col With participant FEs Effect, row Vincent AI)
- E_T_o_O5_pooled_main: In Pooled tasks, o1-preview versus No AI on Clarity. — 0.61 *** (Table 3, col With participant FEs Effect, row o1-preview)
- E_T_V_O6_pooled_main: In Pooled tasks, Vincent AI versus No AI on Professionalism. — 0.43 *** (Table 3, col With participant FEs Effect, row Vincent AI)
- E_T_o_O6_pooled_main: In Pooled tasks, o1-preview versus No AI on Professionalism. — 0.95 *** (Table 3, col With participant FEs Effect, row o1-preview)
- E_T1_V_O1_main: In Draft client email, Vincent AI versus No AI on Overall quality score. — 0.28* (Table 4, col With participant FEs Effect, row Vincent AI)
- E_T1_o_O1_main: In Draft client email, o1-preview versus No AI on Overall quality score. — 0.56* (Table 4, col With participant FEs Effect, row o1-preview)
- E_T1_V_O2_main: In Draft client email, Vincent AI versus No AI on Accuracy. — (/C0 0.05) (Table 5, col Effect, row Vincent AI)
- E_T1_o_O2_main: In Draft client email, o1-preview versus No AI on Accuracy. — (/C0 0.21) (Table 5, col Effect, row o1-preview)
- E_T1_V_O3_main: In Draft client email, Vincent AI versus No AI on Analysis. — 0.04 (Table 6, col Effect, row Vincent AI)
- E_T1_o_O3_main: In Draft client email, o1-preview versus No AI on Analysis. — (/C0 0.02) (Table 6, col Effect, row o1-preview)
- E_T1_V_O4_main: In Draft client email, Vincent AI versus No AI on Organization. — 0.08 (Table 7, col Effect, row Vincent AI)
- E_T1_o_O4_main: In Draft client email, o1-preview versus No AI on Organization. — 0.49 (Table 7, col Effect, row o1-preview)
- E_T1_V_O5_main: In Draft client email, Vincent AI versus No AI on Clarity. — 0.58* (Table 8, col Effect, row Vincent AI)
- E_T1_o_O5_main: In Draft client email, o1-preview versus No AI on Clarity. — 1.27*** (Table 8, col Effect, row o1-preview)
- E_T1_V_O6_main: In Draft client email, Vincent AI versus No AI on Professionalism. — 0.36 (Table 9, col Effect, row Vincent AI)
- E_T1_o_O6_main: In Draft client email, o1-preview versus No AI on Professionalism. — 1.26*** (Table 9, col Effect, row o1-preview)
- E_T1_V_O11_main: In Draft client email, Vincent AI versus No AI on Productivity. — 17.16*** (Table 12, col Effect, row Draft client email / Vincent AI)
- E_T1_o_O11_main: In Draft client email, o1-preview versus No AI on Productivity. — 4.97 (Table 12, col Effect, row Draft client email / o1-preview)
- E_T2_V_O1_main: In Draft legal memo, Vincent AI versus No AI on Overall quality score. — 0.23 (Table 4, col With participant FEs Effect, row Draft legal memo / Vincent AI)
- E_T2_o_O1_main: In Draft legal memo, o1-preview versus No AI on Overall quality score. — 0.10 (Table 4, col With participant FEs Effect, row Draft legal memo / o1-preview)
- E_T2_V_O2_main: In Draft legal memo, Vincent AI versus No AI on Accuracy. — 0.09 (Table 5, col Effect, row Draft legal memo / Vincent AI)
- E_T2_o_O2_main: In Draft legal memo, o1-preview versus No AI on Accuracy. — (/C0 0.67**) (Table 5, col Effect, row Draft legal memo / o1-preview)
- E_T2_V_O3_main: In Draft legal memo, Vincent AI versus No AI on Analysis. — 0.16 (Table 6, col Effect, row Draft legal memo / Vincent AI)
- E_T2_o_O3_main: In Draft legal memo, o1-preview versus No AI on Analysis. — (/C0 0.24) (Table 6, col Effect, row Draft legal memo / o1-preview)
- E_T2_V_O4_main: In Draft legal memo, Vincent AI versus No AI on Organization. — (/C0 0.07) (Table 7, col Effect, row Draft legal memo / Vincent AI)
- E_T2_o_O4_main: In Draft legal memo, o1-preview versus No AI on Organization. — 0.19 (Table 7, col Effect, row Draft legal memo / o1-preview)
- E_T2_V_O5_main: In Draft legal memo, Vincent AI versus No AI on Clarity. — 0.55* (Table 8, col Effect, row Draft legal memo / Vincent AI)
- E_T2_o_O5_main: In Draft legal memo, o1-preview versus No AI on Clarity. — 0.16 (Table 8, col Effect, row Draft legal memo / o1-preview)
- E_T2_V_O6_main: In Draft legal memo, Vincent AI versus No AI on Professionalism. — 0.44 (Table 9, col Effect, row Draft legal memo / Vincent AI)
- E_T2_o_O6_main: In Draft legal memo, o1-preview versus No AI on Professionalism. — 0.68** (Table 9, col Effect, row Draft legal memo / o1-preview)
- E_T2_V_O11_main: In Draft legal memo, Vincent AI versus No AI on Productivity. — 19.27*** (Table 12, col Effect, row Draft legal memo / Vincent AI)
- E_T2_o_O11_main: In Draft legal memo, o1-preview versus No AI on Productivity. — 25.86*** (Table 12, col Effect, row Draft legal memo / o1-preview)
- E_T3_o_O2_main: In Analysis of complaint, o1-preview versus No AI on Accuracy. — 0.98*** (Table 5, col Effect, row Analysis of complaint / o1-preview)
- E_T3_V_O3_main: In Analysis of complaint, Vincent AI versus No AI on Analysis. — 1.02*** (Table 6, col Effect, row Analysis of complaint / Vincent AI)
- E_T3_V_O4_main: In Analysis of complaint, Vincent AI versus No AI on Organization. — 1.16*** (Table 7, col Effect, row Analysis of complaint / Vincent AI)
- E_T3_o_O4_main: In Analysis of complaint, o1-preview versus No AI on Organization. — 1.05*** (Table 7, col Effect, row Analysis of complaint / o1-preview)
- E_T3_V_O5_main: In Analysis of complaint, Vincent AI versus No AI on Clarity. — 0.84** (Table 8, col Effect, row Analysis of complaint / Vincent AI)
- E_T3_o_O5_main: In Analysis of complaint, o1-preview versus No AI on Clarity. — 0.71** (Table 8, col Effect, row Analysis of complaint / o1-preview)
- E_T3_V_O6_1: In Analysis of complaint, Vincent AI versus No AI on Professionalism. — 1.41*** (Table 9, col Effect, row Analysis of complaint)
- E_T3_o_O6_1: In Analysis of complaint, o1-preview versus No AI on Professionalism. — 1.40*** (Table 9, col Effect, row Analysis of complaint)
- E_T3_V_O11_1: In Analysis of complaint, Vincent AI versus No AI on Productivity. — 26.08*** (Table 12, col Effect, row Analysis of complaint)
- E_T3_o_O11_1: In Analysis of complaint, o1-preview versus No AI on Productivity. — 22.07*** (Table 12, col Effect, row Analysis of complaint)
- E_T4_V_O1_2: In Draft NDA, Vincent AI versus No AI on Overall quality score. — (/C0 0.43) (Table 4, col With participant FEs Effect, row Draft NDA)
- E_T4_o_O1_2: In Draft NDA, o1-preview versus No AI on Overall quality score. — (/C0 0.08) (Table 4, col With participant FEs Effect, row Draft NDA)
- E_T4_V_O2_1: In Draft NDA, Vincent AI versus No AI on Accuracy. — (/C0 0.60*) (Table 5, col Effect, row Draft NDA)
- E_T4_o_O2_1: In Draft NDA, o1-preview versus No AI on Accuracy. — (/C0 0.05) (Table 5, col Effect, row Draft NDA)
- E_T4_V_O3_1: In Draft NDA, Vincent AI versus No AI on Analysis. — (/C0 0.66**) (Table 6, col Effect, row Draft NDA)
- E_T4_o_O3_1: In Draft NDA, o1-preview versus No AI on Analysis. — (/C0 0.02) (Table 6, col Effect, row Draft NDA)
- E_T4_V_O4_1: In Draft NDA, Vincent AI versus No AI on Organization. — (/C0 0.49) (Table 7, col Effect, row Draft NDA)
- E_T4_o_O4_1: In Draft NDA, o1-preview versus No AI on Organization. — (/C0 0.11) (Table 7, col Effect, row Draft NDA)
- E_T4_V_O5_1: In Draft NDA, Vincent AI versus No AI on Clarity. — (/C0 0.46) (Table 8, col Effect, row Draft NDA)
- E_T4_o_O5_1: In Draft NDA, o1-preview versus No AI on Clarity. — (/C0 0.07) (Table 8, col Effect, row Draft NDA)
- E_T4_V_O6_1: In Draft NDA, Vincent AI versus No AI on Professionalism. — (/C0 0.33) (Table 9, col Effect, row Draft NDA)
- E_T4_o_O6_1: In Draft NDA, o1-preview versus No AI on Professionalism. — (/C0 0.18) (Table 9, col Effect, row Draft NDA)
- E_T4_V_O11_1: In Draft NDA, Vincent AI versus No AI on Productivity. — 15.72 (Table 12, col Effect, row Draft NDA)
- E_T4_o_O11_1: In Draft NDA, o1-preview versus No AI on Productivity. — 3.24 (Table 12, col Effect, row Draft NDA)
- E_T5_V_O1_2: In Draft motion to consolidate, Vincent AI versus No AI on Overall quality score. — 0.28* (Table 4, col With participant FEs Effect, row Draft motion to consolidate)
- E_T5_o_O1_2: In Draft motion to consolidate, o1-preview versus No AI on Overall quality score. — 0.41 (Table 4, col With participant FEs Effect, row Draft motion to consolidate)
- E_T5_V_O2_1: In Draft motion to consolidate, Vincent AI versus No AI on Accuracy. — (/C0 0.05) (Table 5, col Effect, row Draft motion to consolidate)
- E_T5_o_O2_1: In Draft motion to consolidate, o1-preview versus No AI on Accuracy. — (/C0 0.27) (Table 5, col Effect, row Draft motion to consolidate)
- E_T5_V_O3_main: In Draft motion to consolidate, Vincent AI versus No AI on Analysis. — 0.16 (Table 6, col Effect, row Draft motion to consolidate / Vincent AI)
- E_T5_o_O3_main: In Draft motion to consolidate, o1-preview versus No AI on Analysis. — 0.16 (Table 6, col Effect, row Draft motion to consolidate / o1-preview)
- E_T5_V_O4_main: In Draft motion to consolidate, Vincent AI versus No AI on Organization. — 0.63* (Table 7, col Effect, row Draft motion to consolidate / Vincent AI)
- E_T5_o_O4_main: In Draft motion to consolidate, o1-preview versus No AI on Organization. — 0.81** (Table 7, col Effect, row Draft motion to consolidate / o1-preview)
- E_T5_V_O5_main: In Draft motion to consolidate, Vincent AI versus No AI on Clarity. — 0.33 (Table 8, col Effect, row Draft motion to consolidate / Vincent AI)
- E_T5_o_O5_main: In Draft motion to consolidate, o1-preview versus No AI on Clarity. — 0.16 (Table 8, col Effect, row Draft motion to consolidate / o1-preview)
- E_T5_V_O6_main: In Draft motion to consolidate, Vincent AI versus No AI on Professionalism. — 0.35 (Table 9, col Effect, row Draft motion to consolidate / Vincent AI)
- E_T5_o_O6_main: In Draft motion to consolidate, o1-preview versus No AI on Professionalism. — 0.82** (Table 9, col Effect, row Draft motion to consolidate / o1-preview)
- E_T5_V_O11_main: In Draft motion to consolidate, Vincent AI versus No AI on Productivity. — 17.16*** (Table 12, col Effect, row Draft motion to consolidate / Vincent AI)
- E_T5_o_O11_main: In Draft motion to consolidate, o1-preview versus No AI on Productivity. — 32.11*** (Table 12, col Effect, row Draft motion to consolidate / o1-preview)
- E_T6_V_O2_main: In Draft persuasive letter, Vincent AI versus No AI on Accuracy. — -0.05 (Table 5, col Effect, row Draft persuasive letter / Vincent AI)
- E_T6_o_O2_main: In Draft persuasive letter, o1-preview versus No AI on Accuracy. — 0.85*** (Table 5, col Effect, row Draft persuasive letter / o1-preview)
- E_T6_V_O3_main: In Draft persuasive letter, Vincent AI versus No AI on Analysis. — 0.35 (Table 6, col Effect, row Draft persuasive letter / Vincent AI)
- E_T6_V_O4_main: In Draft persuasive letter, Vincent AI versus No AI on Organization. — 0.18 (Table 7, col Effect, row Draft persuasive letter / Vincent AI)
- E_T6_o_O4_main: In Draft persuasive letter, o1-preview versus No AI on Organization. — 1.51*** (Table 7, col Effect, row Draft persuasive letter / o1-preview)
- E_T6_V_O5_main: In Draft persuasive letter, Vincent AI versus No AI on Clarity. — 0.88*** (Table 8, col Effect, row Draft persuasive letter / Vincent AI)
- E_T6_o_O5_main: In Draft persuasive letter, o1-preview versus No AI on Clarity. — 1.29*** (Table 8, col Effect, row Draft persuasive letter / o1-preview)
- E_T6_V_O6_main: In Draft persuasive letter, Vincent AI versus No AI on Professionalism. — 0.40 (Table 9, col Effect, row Draft persuasive letter / Vincent AI)
- E_T6_o_O6_main: In Draft persuasive letter, o1-preview versus No AI on Professionalism. — 1.75*** (Table 9, col Effect, row Draft persuasive letter / o1-preview)
- E_T6_V_O11_main: In Draft persuasive letter, Vincent AI versus No AI on Productivity. — 17.16*** (Table 12, col Effect, row Draft persuasive letter / Vincent AI)
- E_T6_o_O11_main: In Draft persuasive letter, o1-preview versus No AI on Productivity. — 38.01*** (Table 12, col Effect, row Draft persuasive letter)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E_T_V_O1_pooled_main | main | In Pooled tasks, Vincent AI versus No AI on Overall quality score. | 0.27*** | A5 |
| E_T_o_O1_pooled_main | main | In Pooled tasks, o1-preview versus No AI on Overall quality score. | 0.53*** | A5 |
| E_T1_V_O9_main | main | In Draft client email, Vincent AI versus No AI on Time spent (share). | (/C0 0.17***) | A6 |
| E_T1_o_O9_main | main | In Draft client email, o1-preview versus No AI on Time spent (share). | (/C0 0.05) | A6 |
| E_T2_V_O9_main | main | In Draft legal memo, Vincent AI versus No AI on Time spent (share). | (/C0 0.18***) | A6 |
| E_T2_o_O9_main | main | In Draft legal memo, o1-preview versus No AI on Time spent (share). | (/C0 0.20***) | A6 |
| E_T3_V_O9_1 | main | In Analysis of complaint, Vincent AI versus No AI on Time spent (share). | (/C0 0.25***) | A6 |
| E_T3_o_O9_1 | main | In Analysis of complaint, o1-preview versus No AI on Time spent (share). | (/C0 0.22***) | A6 |
| E_T4_V_O9_1 | main | In Draft NDA, Vincent AI versus No AI on Time spent (share). | (/C0 0.06) | A6 |
| E_T4_o_O9_1 | main | In Draft NDA, o1-preview versus No AI on Time spent (share). | (/C0 0.02) | A6 |
| E_T5_V_O9_main | main | In Draft motion to consolidate, Vincent AI versus No AI on Time spent (share). | -0.17*** | A6 |
| E_T5_o_O9_main | main | In Draft motion to consolidate, o1-preview versus No AI on Time spent (share). | -0.21*** | A6 |
| E_T6_V_O9_main | main | In Draft persuasive letter, Vincent AI versus No AI on Time spent (share). | -0.17*** | A6 |
| E_T6_o_O9_main | main | In Draft persuasive letter, o1-preview versus No AI on Time spent (share). | -0.16*** | A6 |
| E_T1_V_O11_pct | supporting | In Draft client email, Vincent AI versus No AI on Productivity. | +72.8% | A7 |
| E_T1_o_O11_pct | supporting | In Draft client email, o1-preview versus No AI on Productivity. | +21.1% | A7 |
| E_T2_V_O11_pct | supporting | In Draft legal memo, Vincent AI versus No AI on Productivity. | +80.0% | A7 |
| E_T2_o_O11_pct | supporting | In Draft legal memo, o1-preview versus No AI on Productivity. | +107.4% | A7 |
| E_T3_V_O11_2 | supporting | In Analysis of complaint, Vincent AI versus No AI on Productivity. | +91.4% | A7 |
| E_T3_o_O11_2 | supporting | In Analysis of complaint, o1-preview versus No AI on Productivity. | +77.3% | A7 |
| E_T4_V_O11_2 | supporting | In Draft NDA, Vincent AI versus No AI on Productivity. | +23.4% | A7 |
| E_T4_o_O11_2 | supporting | In Draft NDA, o1-preview versus No AI on Productivity. | +4.8% | A7 |
| E_T5_V_O11_supp | supporting | In Draft motion to consolidate, Vincent AI versus No AI on Productivity. | +48.8% | A7 |
| E_T5_o_O11_supp | supporting | In Draft motion to consolidate, o1-preview versus No AI on Productivity. | +91.3% | A7 |
| E_T6_V_O11_supp | supporting | In Draft persuasive letter, Vincent AI versus No AI on Productivity. | +59.3% | A7 |
| E_T6_o_O11_pct | supporting | In Draft persuasive letter, o1-preview versus No AI on Productivity. | +131.4% | A7 |
| E_T3_V_O1_main | main | In Analysis of complaint, Vincent AI versus No AI on Overall quality score. | 1.00*** | A8 |
| E_T3_o_O1_main | main | In Analysis of complaint, o1-preview versus No AI on Overall quality score. | 0.94*** | A8 |
| E_T6_V_O1_main | main | In Draft persuasive letter, Vincent AI versus No AI on Overall quality score. | 0.28* | A8 |
| E_T6_o_O1_main | main | In Draft persuasive letter, o1-preview versus No AI on Overall quality score. | 1.28*** | A8 |
| E_T3_V_O2_main | main | In Analysis of complaint, Vincent AI versus No AI on Accuracy. | 0.95*** | A8 |
| E_T3_o_O3_main | main | In Analysis of complaint, o1-preview versus No AI on Analysis. | 0.97*** | A8 |
| E_T6_o_O3_main | main | In Draft persuasive letter, o1-preview versus No AI on Analysis. | 1.38*** | A8 |
| E_T_o_O3_pooled_main | main | In Pooled tasks, o1-preview versus No AI on Analysis. | 0.36 *** | A9 |
