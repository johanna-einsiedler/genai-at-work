# The abstract's claims — Building a better lawyer: Experimental evidence that artificial intelligence can increase legal work efficiency (nde28513d112)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 13,829 input and 7,618 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–10 (30,008 characters, ending at cap), 141 sentences.

8 sentences, 4 results: 1 with a number, 3 without (1 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 1 consistent, 3 partial, 0 none; 2/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Rapidly improving artificial intelligence (AI) technologies have created opportunities for human–machine cooperation in legal practice. |  |  |  |  |  |  |
| A2 | method | We provide evidence from an experiment with law students ( N = 206) on the causal impact of machine assistance on the efficiency of legal task completion in a private law setting with natural language inputs and multidimensional AI outputs. | 206 |  |  |  |  |  |
| A3 | method | We tested two forms of machine assistance: AI-generated summaries of legal complaints and AI-generated text highlighting within those complaints. | two |  |  |  |  |  |
| A4 | result | AI-generated highlighting reduced task completion time by 30% without any reduction in measured quality indicators compared to no AI assistance. | 30% | I11 (p. 2): “Measuring a range of quality indicators, we found no change in work quality resulting from the AI interventions.” I12 (p. 2): “However, we also discovered that AI highlighting makes task completion about 30% faster, supporting the possibility that legal AI can make lawyers drastically more efficient without diminishing work quality.” | est_1_text, est_1_table2, est_43_table3, est_46_table3, est_49_table3, est_52_table3 | partial | 30% (abstract): rounded in est_1_text.effect_reported; 30% (I12): rounded in est_1_text.effect_reported | The record prints a time reduction of 29.7% rather than exactly 30%, and lacks an estimate for accuracy as a quality indicator. ⚑ every stated number printed, but not called exact |
| A5 | result | AI-generated summaries produced no change in performance metrics. |  | I11 (p. 2): “Measuring a range of quality indicators, we found no change in work quality resulting from the AI interventions.” | est_2_table2, est_44_table3, est_47_table3, est_50_table3, est_53_table3 | partial |  | The record shows no significant differences for summaries on time and several quality indicators, but lacks an estimate for its effect on accuracy. (note: The abstract states no change in 'performance metrics' (which includes speed and quality), but the introduction only explicitly restates no change in 'work quality' for the AI interventions.) |
| A6 | result | AI summaries and AI highlighting together improved efficiency but not as much as AI highlighting alone. |  |  | est_3_table2, est_5_table2 | partial |  | The record supports that highlighting alone was faster than full AI, but the reduction in time for full AI versus the control group is not statistically significant (p=0.4), only partially supporting an improvement in efficiency. (note: The introduction does not explicitly restate the specific finding regarding the combined effect of summaries and highlighting.) |
| A7 | result | Our results show that AI support can dramatically increase the efficiency of legal task completion, but finding the optimal form of AI assistance is a fine-tuning exercise. |  | I12 (p. 2): “However, we also discovered that AI highlighting makes task completion about 30% faster, supporting the possibility that legal AI can make lawyers drastically more efficient without diminishing work quality.” I14 (p. 2): “Further, this work demonstrates the utility of studying specific forms of AI outputs rather than studying AI as a monolithic whole.” | est_1_table2, est_4_table2, est_5_table2 | consistent | 30% (I12): not printed |  |
| A8 | implication | Currently, AI-generated highlighting is not readily available from state-of-the-art, consumer-facing large language models, but our work suggests that this capability should be prioritized in the development of legal AI products. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “AI-generated highlighting reduced task completion time by 30% without any reduction in measured quality indicators compared to no AI assistance.” — The record prints a time reduction of 29.7% rather than exactly 30%, and lacks an estimate for accuracy as a quality indicator.
- **A5** (partial): “AI-generated summaries produced no change in performance metrics.” — The record shows no significant differences for summaries on time and several quality indicators, but lacks an estimate for its effect on accuracy.
- **A6** (partial): “AI summaries and AI highlighting together improved efficiency but not as much as AI highlighting alone.” — The record supports that highlighting alone was faster than full AI, but the reduction in time for full AI versus the control group is not statistically significant (p=0.4), only partially supporting an improvement in efficiency.

## Main estimates no claim rests on

- est_6_table2: In TP, T_Sum versus T_Full on time, for full sample. — None (Table 2, col Full ML, row Summary)
- est_12_text: In TP, T_Sum versus T_Full on accuracy, for full sample. — None (text)
- est_55_table4: In TP, T_High versus C on scroll, for full sample. — /C00.08 (Table 4, col Estimate, row Highlighting)
- est_56_table4: In TP, T_Sum versus C on scroll, for full sample. — /C00.15 (Table 4, col Estimate, row Summary)
- est_60_text: In TP, T_Full versus C on subjective_perf, for full sample. — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_1_text | supporting | In TP, T_High versus C on time, for full sample. | 29.7% | A4 |
| est_1_table2 | main | In TP, T_High versus C on time, for full sample. |  | A4, A7 |
| est_43_table3 | main | In TP, T_High versus C on quality_rating, for full sample. | /C00.07 | A4 |
| est_46_table3 | main | In TP, T_High versus C on char_count, for full sample. | /C06.1 | A4 |
| est_49_table3 | main | In TP, T_High versus C on complexity, for full sample. | /C00.38 | A4 |
| est_52_table3 | main | In TP, T_High versus C on extractiveness, for full sample. | 0.009 | A4 |
| est_2_table2 | main | In TP, T_Sum versus C on time, for full sample. |  | A5 |
| est_44_table3 | main | In TP, T_Sum versus C on quality_rating, for full sample. | /C00.09 | A5 |
| est_47_table3 | main | In TP, T_Sum versus C on char_count, for full sample. | 13.3 | A5 |
| est_50_table3 | main | In TP, T_Sum versus C on complexity, for full sample. | /C00.19 | A5 |
| est_53_table3 | main | In TP, T_Sum versus C on extractiveness, for full sample. | 0.002 | A5 |
| est_3_table2 | main | In TP, T_Full versus C on time, for full sample. |  | A6 |
| est_5_table2 | main | In TP, T_High versus T_Full on time, for full sample. |  | A6, A7 |
| est_4_table2 | main | In TP, T_High versus T_Sum on time, for full sample. |  | A7 |
