# The abstract's claims — Opening the Analogical Portal to Explainability: Can Analogies Help Laypeople in AI-assisted Decision Making? (ndc95b1aa8bd)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 12,210 input and 8,309 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–5 (11,456 characters, ending at heading: 2. Background and Related Work), 62 sentences.

17 sentences, 7 results: 0 with a number, 7 without (0 given one by the introduction); 5 restated in the introduction. Against the record: 0 exact, 1 consistent, 1 partial, 5 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Concepts are an important construct in semantics, based on which humans understand the world with various levels of abstraction. |  |  |  |  |  |  |
| A2 | background | With the recent advances in explainable artificial intelligence (XAI), concept-level explanations are receiving an increasing amount of attention from the broad research community. |  |  |  |  |  |  |
| A3 | background | However, laypeople may find such explanations difficult to digest due to the potential knowledge gap and the concomitant cognitive load. |  |  |  |  |  |  |
| A4 | background | Inspired by prior work that has explored analogies and sensemaking, we argue that augmenting concept-level explanations with analogical inference information from commonsense knowledge can be a potential solution to tackle this issue. |  |  |  |  |  |  |
| A5 | method | To investigate the validity of our proposition, we first designed an effective analogy-based explanation generation method and collected 600 analogy-based explanations from 100 crowd workers. | 600, 100 |  |  |  |  |  |
| A6 | method | Next, we proposed a set of structured dimensions for the qualitative assessment of such explanations, and conducted an empirical evaluation of the generated analogies with experts. |  |  |  |  |  |  |
| A7 | result | Our findings revealed significant positive correlations between the qualitative dimensions of analogies and the perceived helpfulness of analogy-based explanations, suggesting the effectiveness of the dimensions. |  |  |  | none |  | The record does not contain estimates for qualitative dimensions of analogies, perceived helpfulness, or correlations between them. |
| A8 | method | To understand the practical utility and the effectiveness of analogybased explanations in assisting human decision-making, we conducted a follow-up empirical study (N = 280 ) on a skin cancer detection task with non-expert humans and an imperfect AI system. | 280 |  |  |  |  |  |
| A9 | method | Thus, we designed a between-subjects study spanning five different experimental conditions with varying types of explanations. | five |  |  |  |  |  |
| A10 | result | The results of our study confirmed that a knowledge gap can prevent participants from understanding concept-level explanations. |  |  |  | none |  | The record does not contain estimates measuring knowledge gaps or their effect on understanding concept-level explanations. |
| A11 | result | Consequently, when only the target domain of our designed analogy-based explanation was provided (in a specific experimental condition), participants demonstrated relatively more appropriate reliance on the AI system. |  | I50 (p. 4): “In our empirical study, we found that the mere presence of the target domain information within the analogy-based explanations was most effective in mitigating under-reliance but also gave rise to over-reliance.” |  | none |  | The record does not explicitly identify which experimental condition corresponds to providing 'only the target domain' of the analogy-based explanation. (note: The introduction states it gave rise to over-reliance, which contrasts with the abstract's claim of more appropriate reliance.) |
| A12 | result | In contrast to our expectations, we found that analogies were not effective in fostering appropriate reliance. |  | I51 (p. 4): “However, we did not find an improved understanding of the AI system or a statistically significant increase in appropriate reliance when all the information contained in the analogybased explanations was presented.” I53 (p. 4): “Surprisingly, such analogy-based explanations could even have some negative impact on the appropriate reliance.” I56 (p. 4): “Collectively, our findings suggest that although analogies may not be universally effective in fostering appropriate reliance in the context of human-AI decision making, there is some potential for analogy-based explanations in assisting laypeople for efficient decision making if they can be personalized.” | E19_Table9, E20_Table9, E23_Table9, E24_Table9 (via estimand E19, E20, E23, E24) | consistent |  |  |
| A13 | method | We carried out a qualitative analysis of the open-ended responses from participants in the study regarding their perceived usefulness of explanations and analogies. |  |  |  |  |  |  |
| A14 | result | Our findings suggest that human intuition and the perceived plausibility of analogies may have played a role in affecting user reliance on the AI system. |  | I54 (p. 4): “Analyzing the participants’ qualitative feedback about the analogy-based explanations helped us understand the unexpected reliance patterns ( i.e., over-reliance and underreliance) and the potential role of human intuition and plausibility in shaping our findings.” |  | none |  | The record does not contain qualitative feedback or estimates regarding human intuition, perceived plausibility of analogies, or their effect on reliance. |
| A15 | result | We also found that the understanding of commonsense explanations varied with the varying experience of the recipient user, which points out the need for further work on personalization when leveraging commonsense explanations. |  | I56 (p. 4): “Collectively, our findings suggest that although analogies may not be universally effective in fostering appropriate reliance in the context of human-AI decision making, there is some potential for analogy-based explanations in assisting laypeople for efficient decision making if they can be personalized.” |  | none |  | The record does not contain estimates split by subgroups based on the varying experience of the recipient user. |
| A16 | result | In summary, although we did not find quantitative support for our hypotheses around the benefits of using analogies, we found considerable qualitative evidence suggesting the potential of high-quality analogies in aiding non-expert users in their decision making with AI-assistance. |  | I51 (p. 4): “However, we did not find an improved understanding of the AI system or a statistically significant increase in appropriate reliance when all the information contained in the analogybased explanations was presented.” I56 (p. 4): “Collectively, our findings suggest that although analogies may not be universally effective in fostering appropriate reliance in the context of human-AI decision making, there is some potential for analogy-based explanations in assisting laypeople for efficient decision making if they can be personalized.” | E3_Table9, E4_Table9, E19_Table9, E20_Table9, E23_Table9, E24_Table9 (via estimand E3, E4, E19, E20, E23, E24) | partial |  | The record shows a lack of quantitative benefits for the analogy conditions on performance and reliance outcomes, but does not contain the qualitative evidence mentioned in the claim. |
| A17 | implication | These insights can inform the design of future methods for the generation and use of effective analogy-based explanations. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A7** (none): “Our findings revealed significant positive correlations between the qualitative dimensions of analogies and the perceived helpfulness of analogy-based explanations, suggesting the effectiveness of the dimensions.” — The record does not contain estimates for qualitative dimensions of analogies, perceived helpfulness, or correlations between them.
- **A10** (none): “The results of our study confirmed that a knowledge gap can prevent participants from understanding concept-level explanations.” — The record does not contain estimates measuring knowledge gaps or their effect on understanding concept-level explanations.
- **A11** (none): “Consequently, when only the target domain of our designed analogy-based explanation was provided (in a specific experimental condition), participants demonstrated relatively more appropriate reliance on the AI system.” — The record does not explicitly identify which experimental condition corresponds to providing 'only the target domain' of the analogy-based explanation.
- **A14** (none): “Our findings suggest that human intuition and the perceived plausibility of analogies may have played a role in affecting user reliance on the AI system.” — The record does not contain qualitative feedback or estimates regarding human intuition, perceived plausibility of analogies, or their effect on reliance.
- **A15** (none): “We also found that the understanding of commonsense explanations varied with the varying experience of the recipient user, which points out the need for further work on personalization when leveraging commonsense explanations.” — The record does not contain estimates split by subgroups based on the varying experience of the recipient user.
- **A16** (partial): “In summary, although we did not find quantitative support for our hypotheses around the benefits of using analogies, we found considerable qualitative evidence suggesting the potential of high-quality analogies in aiding non-expert users in their decision making with AI-assistance.” — The record shows a lack of quantitative benefits for the analogy conditions on performance and reliance outcomes, but does not contain the qualitative evidence mentioned in the claim.

## Main estimates no claim rests on

- E1_Table9: In Skin cancer detection task, Concept versus Control on Accuracy. — None (Table 9, col Accuracy, row M(Concept))
- E2_Table9: In Skin cancer detection task, Concept-Imp versus Control on Accuracy. — None (Table 9, col Accuracy, row M(Concept-Imp))
- E5_Table9: In Skin cancer detection task, Concept versus Control on Agreement Fraction. — None (Table 9, col Agreement Fraction, row M(Concept))
- E6_Table9: In Skin cancer detection task, Concept-Imp versus Control on Agreement Fraction. — None (Table 9, col Agreement Fraction, row M(Concept-Imp))
- E7_Table9: In Skin cancer detection task, Analogy versus Control on Agreement Fraction. — None (Table 9, col Agreement Fraction, row M(Analogy))
- E8_Table9: In Skin cancer detection task, Analogy-OD versus Control on Agreement Fraction. — None (Table 9, col Agreement Fraction, row M(Analogy-OD))
- E9_Table9: In Skin cancer detection task, Concept versus Control on Switch Fraction. — None (Table 9, col Switch Fraction, row M(Concept))
- E10_Table9: In Skin cancer detection task, Concept-Imp versus Control on Switch Fraction. — None (Table 9, col Switch Fraction, row M(Concept-Imp))
- E11_Table9: In Skin cancer detection task, Analogy versus Control on Switch Fraction. — None (Table 9, col Switch Fraction, row M(Analogy))
- E12_Table9: In Skin cancer detection task, Analogy-OD versus Control on Switch Fraction. — None (Table 9, col Switch Fraction, row M(Analogy-OD))
- E13_Table9: In Skin cancer detection task, Concept versus Control on Accuracy-wid. — None (Table 9, col Accuracy-wid, row M(Concept))
- E14_Table9: In Skin cancer detection task, Concept-Imp versus Control on Accuracy-wid. — None (Table 9, col Accuracy-wid, row M(Concept-Imp))
- E15_Table9: In Skin cancer detection task, Analogy versus Control on Accuracy-wid. — None (Table 9, col Accuracy-wid, row M(Analogy))
- E16_Table9: In Skin cancer detection task, Analogy-OD versus Control on Accuracy-wid. — None (Table 9, col Accuracy-wid, row M(Analogy-OD))
- E17_Table9: In Skin cancer detection task, Concept versus Control on Relative positive AI reliance (RAIR). — None (Table 9, col RAIR, row M(Concept))
- E18_Table9: In Skin cancer detection task, Concept-Imp versus Control on Relative positive AI reliance (RAIR). — None (Table 9, col RAIR, row M(Concept-Imp))
- E21_Table9: In Skin cancer detection task, Concept versus Control on Relative positive self-reliance (RSR). — None (Table 9, col RSR, row M(Concept))
- E22_Table9: In Skin cancer detection task, Concept-Imp versus Control on Relative positive self-reliance (RSR). — None (Table 9, col RSR, row M(Concept-Imp))
- E25_Table10: In Skin cancer detection task, Concept versus Control on Cognitive Load - Avg. — None (Table 10, col Avg, row M(Concept))
- E26_Table10: In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Avg. — None (Table 10, col Avg, row M(Concept-Imp))
- E27_Table10: In Skin cancer detection task, Analogy versus Control on Cognitive Load - Avg. — None (Table 10, col Avg, row M(Analogy))
- E28_Table10: In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Avg. — None (Table 10, col Avg, row M(Analogy-OD))
- E29_Table10: In Skin cancer detection task, Concept versus Control on Cognitive Load - Mental Demand. — None (Table 10, col Mental, row M(Concept))
- E30_Table10: In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Mental Demand. — None (Table 10, col Mental, row M(Concept-Imp))
- E31_Table10: In Skin cancer detection task, Analogy versus Control on Cognitive Load - Mental Demand. — None (Table 10, col Mental, row M(Analogy))
- E32_Table10: In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Mental Demand. — None (Table 10, col Mental, row M(Analogy-OD))
- E33_Table10: In Skin cancer detection task, Concept versus Control on Cognitive Load - Physical Demand. — None (Table 10, col Physical, row M(Concept))
- E34_Table10: In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Physical Demand. — None (Table 10, col Physical, row M(Concept-Imp))
- E35_Table10: In Skin cancer detection task, Analogy versus Control on Cognitive Load - Physical Demand. — None (Table 10, col Physical, row M(Analogy))
- E36_Table10: In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Physical Demand. — None (Table 10, col Physical, row M(Analogy-OD))
- E37_Table10: In Skin cancer detection task, Concept versus Control on Cognitive Load - Temporal Demand. — None (Table 10, col Temporal, row M(Concept))
- E38_Table10: In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Temporal Demand. — None (Table 10, col Temporal, row M(Concept-Imp))
- E39_Table10: In Skin cancer detection task, Analogy versus Control on Cognitive Load - Temporal Demand. — None (Table 10, col Temporal, row M(Analogy))
- E40_Table10: In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Temporal Demand. — None (Table 10, col Temporal, row M(Analogy-OD))
- E41_Table10: In Skin cancer detection task, Concept versus Control on Cognitive Load - Performance. — None (Table 10, col Performance, row M(Concept))
- E42_Table10: In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Performance. — None (Table 10, col Performance, row M(Concept-Imp))
- E43_Table10: In Skin cancer detection task, Analogy versus Control on Cognitive Load - Performance. — None (Table 10, col Performance, row M(Analogy))
- E44_Table10: In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Performance. — None (Table 10, col Performance, row M(Analogy-OD))
- E45_Table10: In Skin cancer detection task, Concept versus Control on Cognitive Load - Effort. — None (Table 10, col Effort, row M(Concept))
- E46_Table10: In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Effort. — None (Table 10, col Effort, row M(Concept-Imp))
- E47_Table10: In Skin cancer detection task, Analogy versus Control on Cognitive Load - Effort. — None (Table 10, col Effort, row M(Analogy))
- E48_Table10: In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Effort. — None (Table 10, col Effort, row M(Analogy-OD))
- E49_Table10: In Skin cancer detection task, Concept versus Control on Cognitive Load - Frustration. — None (Table 10, col Frustration, row M(Concept))
- E50_Table10: In Skin cancer detection task, Concept-Imp versus Control on Cognitive Load - Frustration. — None (Table 10, col Frustration, row M(Concept-Imp))
- E51_Table10: In Skin cancer detection task, Analogy versus Control on Cognitive Load - Frustration. — None (Table 10, col Frustration, row M(Analogy))
- E52_Table10: In Skin cancer detection task, Analogy-OD versus Control on Cognitive Load - Frustration. — None (Table 10, col Frustration, row M(Analogy-OD))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E19_Table9 | main | In Skin cancer detection task, Analogy versus Control on Relative positive AI reliance (RAIR). |  | A12, A16 |
| E20_Table9 | main | In Skin cancer detection task, Analogy-OD versus Control on Relative positive AI reliance (RAIR). |  | A12, A16 |
| E23_Table9 | main | In Skin cancer detection task, Analogy versus Control on Relative positive self-reliance (RSR). |  | A12, A16 |
| E24_Table9 | main | In Skin cancer detection task, Analogy-OD versus Control on Relative positive self-reliance (RSR). |  | A12, A16 |
| E3_Table9 | main | In Skin cancer detection task, Analogy versus Control on Accuracy. |  | A16 |
| E4_Table9 | main | In Skin cancer detection task, Analogy-OD versus Control on Accuracy. |  | A16 |
