# The abstract's claims — Beyond Performance: Replacing a Human Coworker with AI Enhances Motivation (8f275deb6b1c)

Two calls run 2026-11-30 23:28 with gemini-3.1-pro-preview, prompt version de773e57b5; 14,759 input and 7,833 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–5 (8,138 characters, ending at heading: 2 Hypotheses), 46 sentences.

7 sentences, 2 results: 2 with a number, 0 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 0 none; 9/12 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative artificial intelligence (GenAI) is rapidly reshaping the workplace, yet its long-term impact depends not only on productivity gains but also on its effects on human motivation. |  |  |  |  |  |  |
| A2 | background | Prior research has documented performance improvements when humans are augmented with AI, but little is known about the motivational consequences of replacing a human coworker with GenAI. |  |  |  |  |  |  |
| A3 | method | Drawing on self-determination theory and team climate theory, we develop and test a framework predicting how GenAI affects individual motivation. |  |  |  |  |  |  |
| A4 | method | In a preregistered experiment ( n = 1 ,091), participants completed a creative task either with another human or with GenAI under identical conditions. | 1 ,091 |  |  |  |  |  |
| A5 | result | Consistent with recent evidence, human–AI teams outperformed all-human teams (Cohen’s d = 0 .3). | 0 .3 | I32 (p. 3): “Quantitatively, the overall effect sizes of GenAI on core psychological needs and team climate (Cohen’s d ranging from 0.1 to 0.5) were at least as large as those observed for work performance (Cohen’s d = 0 .3).” I33 (p. 3): “These performance effects are broadly consistent with meta-analytic findings of 0.23 and 0.27 reported in Holzner et al. (2025) and Vaccaro et al. (2024), as well as the estimate of 0.40 in Noy and Zhang (2023).” I39 (p. 4): “Our results suggest that the performance gains associated with AI extend beyond individual productivity and can also enhance collective performance.” | est_15, est_16, est_17, est_18 | partial | 0 (abstract): rounded in est_15.effect_reported; 0.1 (I32): rounded in est_15.se; 0.5 (I32): rounded in est_17.effect_reported; 0 (I32): rounded in est_15.effect_reported; 0.23 (I33): not printed; 0.27 (I33): not printed; 0.40 (I33): not printed | The record shows that human-AI teams outperformed all-human teams across multiple quality measures, but it reports unstandardized coefficients (e.g., 0.413 points for overall quality) and lacks an estimate printing a Cohen's d of 0.3 for work performance. |
| A6 | result | Contrary to concerns that automation could erode intrinsic motivation, collaborating with GenAI increased perceived relatedness, competence, autonomy, job satisfaction, and interest (Cohen’s d = 0.2–0.5). | 0.2, 0.5 | I28 (p. 3): “Contrary to widespread concerns that automation can erode core psychological needs, we find that replacing a human coworker with GenAI has a positive effect.” I29 (p. 3): “Perhaps most strikingly, workers reported higher levels of relatedness toward GenAI than toward a human coworker.” I31 (p. 3): “The positive impact of GenAI on both core psychological needs and team climate led to higher levels of job satisfaction and job interest, which in turn predict a greater willingness to repeat the task.” I32 (p. 3): “Quantitatively, the overall effect sizes of GenAI on core psychological needs and team climate (Cohen’s d ranging from 0.1 to 0.5) were at least as large as those observed for work performance (Cohen’s d = 0 .3).” | est_1, est_2, est_5, est_7, est_9, est_10, est_19, est_20, E17_1, E19_1, E20_1 | partial | 0.2 (abstract): rounded in est_2.effect_reported; 0.5 (abstract): rounded in est_10.effect_reported; 0.1 (I32): rounded in est_1.se; 0.5 (I32): rounded in est_10.effect_reported; 0 (I32): rounded in est_1.effect_reported | The record supports that human-AI teams increased perceived relatedness, competence, autonomy, job satisfaction, and interest compared to human-human teams, but it reports Cohen's d estimates for these outcomes ranging from approximately 0.14 to 0.67 rather than exactly 0.2 and 0.5. ⚑ every stated number printed, but not called exact (note: The abstract reports Cohen's d ranging from 0.2 to 0.5, whereas the introduction (I32) states it ranges from 0.1 to 0.5.) |
| A7 | implication | These findings suggest that the psychological mechanisms underlying cooperation are sufficiently flexible to extend to automated partners, with important implications for work design. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “Consistent with recent evidence, human–AI teams outperformed all-human teams (Cohen’s d = 0 .3).” — The record shows that human-AI teams outperformed all-human teams across multiple quality measures, but it reports unstandardized coefficients (e.g., 0.413 points for overall quality) and lacks an estimate printing a Cohen's d of 0.3 for work performance.
- **A6** (partial): “Contrary to concerns that automation could erode intrinsic motivation, collaborating with GenAI increased perceived relatedness, competence, autonomy, job satisfaction, and interest (Cohen’s d = 0.2–0.5).” — The record supports that human-AI teams increased perceived relatedness, competence, autonomy, job satisfaction, and interest compared to human-human teams, but it reports Cohen's d estimates for these outcomes ranging from approximately 0.14 to 0.67 rather than exactly 0.2 and 0.5.

## Main estimates no claim rests on

- est_8: In Book cover task, Human-AI team versus Human-Human team on Task Orientation — -0.84*** (Table B.3, col (3) Difference, row Task Orientation)
- est_11: In Book cover task, Human-AI team versus Human-Human team on Psychological Safety — 0.249 [0.124, 0.373] (Table B.5, col Cohen’s d [95% CI], row Psychological Safety)
- est_12: In Book cover task, Human-AI team versus Human-Human team on Core Psychological Needs — -0.39*** (Table B.3, col (3) Difference, row Core Psychological Needs)
- est_13: In Book cover task, Human-AI team versus Human-Human team on Team Climate — -0.62*** (Table B.3, col (3) Difference, row Team Climate)
- est_14: In Book cover task, Human-AI team versus Human-Human team on Willingness to repeat task — -0.03 (Table B.3, col (3) Difference, row Preference for book task)
- est_21: In Book cover task, Human-AI team versus Human-Human team on Core Psychological Needs (Chat) — 0.17** (Figure B.6, panel Bottom Panel, row beta1)
- est_22: In Book cover task, Human-AI team versus Human-Human team on Team Climate (Chat) — 0.30*** (Figure B.6, panel Bottom Panel, row beta2)
- est_23: In Book cover task, Human-AI team versus Human-Human team on Share of task-related content in chats — None (text)
- est_24: In Book cover task, Human-AI team versus Human-Human team on Total words sent — 36.6% (text)
- est_25: In Book cover task, Human-AI team versus Human-Human team on Interquartile spread of Job Interest — None (text)
- est_26: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Team Experience vs lower Team Experience — -0.226*** (Table B.9, col Job Satisfaction, row Human-AI × Team Experience)
- est_27: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for bottom quartile of outcome distribution — 0.429** (Table 1, col Q25, row Human-AI)
- E18_1: In Book cover task, Human-AI team versus Human-Human team on Task Orientation (Chat) — 0.600 (Table B.5, col Cohen’s d [95% CI], row Task Orientation (Chat))
- E21_1: In Book cover task, Human-AI team versus Human-Human team on Psychological Safety (Chat) — 0.713 (Table B.5, col Cohen’s d [95% CI], row Psychological Safety (Chat))
- E25_1: In Book cover task, Human-AI team versus Human-Human team on Number of messages sent — None (text)
- E26_1: In Book cover task, Human-AI team versus Human-Human team on Words per message — None (text)
- E28_1: In Book cover task, Human-AI team versus Human-Human team on Proportion rating team climate above neutral — None (text)
- E30_1: In Book cover task, Human-AI team versus Human-Human team on Interquartile spread of Job Satisfaction — None (text)
- E32_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher English Proficiency vs lower English Proficiency — -0.092* (Table B.9, col Job Satisfaction, row Human-AI × English Proficiency)
- E33_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Agreeableness vs lower Agreeableness — -0.084 (Table B.9, col Job Satisfaction, row Human-AI × Agreeableness)
- E34_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Extraversion vs lower Extraversion — -0.036 (Table B.9, col Job Satisfaction, row Human-AI × Extraversion)
- E35_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Neuroticism vs lower Neuroticism — -0.026 (Table B.9, col Job Satisfaction, row Human-AI × Neuroticism)
- E36_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Openness vs lower Openness — -0.000 (Table B.9, col Job Satisfaction, row Human-AI × Openness)
- E37_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for older vs younger — 0.042 (Table B.9, col Job Satisfaction, row Human-AI × Age)
- E38_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Team Working vs lower Team Working — 0.023 (Table B.9, col Job Satisfaction, row Human-AI × Team Working)
- E39_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher AI Use vs lower AI Use — 0.347*** (Table B.9, col Job Satisfaction, row Human-AI × AI Use)
- E40_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for Woman vs Man — 0.014 (Table B.9, col Job Satisfaction, row Human-AI × Woman)
- E41_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for higher Conscientiousness vs lower Conscientiousness — 0.054 (Table B.9, col Job Satisfaction, row Human-AI × Conscientiousness)
- E42_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Team Experience vs lower Team Experience — -0.107 (Table B.9, col Job Interest, row Human-AI × Team Experience)
- E43_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher English Proficiency vs lower English Proficiency — -0.073 (Table B.9, col Job Interest, row Human-AI × English Proficiency)
- E44_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Agreeableness vs lower Agreeableness — -0.118* (Table B.9, col Job Interest, row Human-AI × Agreeableness)
- E45_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Extraversion vs lower Extraversion — -0.008 (Table B.9, col Job Interest, row Human-AI × Extraversion)
- E46_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Neuroticism vs lower Neuroticism — -0.007 (Table B.9, col Job Interest, row Human-AI × Neuroticism)
- E47_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Openness vs lower Openness — 0.009 (Table B.9, col Job Interest, row Human-AI × Openness)
- E48_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for older vs younger — 0.007 (Table B.9, col Job Interest, row Human-AI × Age)
- E49_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Team Working vs lower Team Working — -0.000 (Table B.9, col Job Interest, row Human-AI × Team Working)
- E50_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher AI Use vs lower AI Use — 0.039 (Table B.9, col Job Interest, row Human-AI × AI Use)
- E51_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for Woman vs Man — -0.083 (Table B.9, col Job Interest, row Human-AI × Woman)
- E52_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for higher Conscientiousness vs lower Conscientiousness — 0.102 (Table B.9, col Job Interest, row Human-AI × Conscientiousness)
- E54_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for median of outcome distribution — 0.286* (Table 1, col Q50, row Human-AI)
- E55_1: In Book cover task, Human-AI team versus Human-Human team on Job Interest, for top quartile of outcome distribution — 0.286** (Table 1, col Q75, row Human-AI)
- E56_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for bottom quartile of outcome distribution — 0.429** (Table 1, col Q25, row Human-AI)
- E57_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for median of outcome distribution — 0.429*** (Table 1, col Q50, row Human-AI)
- E58_1: In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction, for top quartile of outcome distribution — 0.286*** (Table 1, col Q75, row Human-AI)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_15 | main | In Book cover task, Human-AI team versus Human-Human team on Overall Quality | 0.413*** | A5 |
| est_16 | main | In Book cover task, Human-AI team versus Human-Human team on Title Quality | 0.377*** | A5 |
| est_17 | main | In Book cover task, Human-AI team versus Human-Human team on Genre Quality | 0.546*** | A5 |
| est_18 | main | In Book cover task, Human-AI team versus Human-Human team on Background Quality | 0.251** | A5 |
| est_1 | main | In Book cover task, Human-AI team versus Human-Human team on Job Interest | -0.26*** | A6 |
| est_2 | robustness | In Book cover task, Human-AI team versus Human-Human team on Job Interest | 0.182 [0.058, 0.306] | A6 |
| est_5 | main | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction | -0.39*** | A6 |
| est_7 | main | In Book cover task, Human-AI team versus Human-Human team on Perceived Relatedness | -0.29*** | A6 |
| est_9 | main | In Book cover task, Human-AI team versus Human-Human team on Perceived Competence | 0.138 [0.014, 0.262] | A6 |
| est_10 | main | In Book cover task, Human-AI team versus Human-Human team on Perceived Autonomy | 0.480 [0.354, 0.605] | A6 |
| est_19 | main | In Book cover task, Human-AI team versus Human-Human team on Job Interest (Chat) | 0.528 [0.399, 0.657] | A6 |
| est_20 | main | In Book cover task, Human-AI team versus Human-Human team on Job Satisfaction (Chat) | 0.669 [0.539, 0.799] | A6 |
| E17_1 | main | In Book cover task, Human-AI team versus Human-Human team on Relatedness (Chat) | 0.378 | A6 |
| E19_1 | main | In Book cover task, Human-AI team versus Human-Human team on Autonomy (Chat) | 0.275 | A6 |
| E20_1 | main | In Book cover task, Human-AI team versus Human-Human team on Competence (Chat) | 0.353 | A6 |
