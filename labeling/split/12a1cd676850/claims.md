# The abstract's claims — Tracing AI Assistance and AI Agents in Survey Research (12a1cd676850)

Two calls run 2026-11-30 23:23 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,728 input and 3,670 output tokens, about $0.06. The abstract as printed in the PDF (p. 1, label); the introduction pp. 1–10 (19,279 characters, ending at heading: 3 Research Design and Validation Benchma), 127 sentences.

10 sentences, 2 results: 0 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | GenerativeAIposesagrowingmeasurementchallengeforsurveyresearch. |  |  |  |  |  |  |
| A2 | background | When respondents use large language models to summarize texts, explain ideas, or retrieve facts, survey answers may no longer reflect their own reasoning. |  |  |  |  |  |  |
| A3 | method | We develop a survey-embedded design that generates study-specific labels for calibrating evidence of AI involvement. |  |  |  |  |  |  |
| A4 | method | We combine response-process paradata with text-embeddingbased measures of AI similarity and peer distinctiveness. |  |  |  |  |  |  |
| A5 | method | We validate the approach in a randomized survey experiment in which participants completed survey tasks either without AI access or with access to an AI tool embedded in the survey. |  |  |  |  |  |  |
| A6 | method | We also administer the same instrument to a synthetic AI agent. |  |  |  |  |  |  |
| A7 | result | AI-assisted responses were longer and cleaner; they showed fewer traces of drafting and revision, greater similarity to benchmark AI output, and lower distinctiveness relative to peer responses. |  | I37 (p. 4): “Relative to the blocked-AI control group, respondents offered AI assistance submit longer and cleaner answers but leave thinner traces of drafting and revision: paste activity increases, keystroke-to-character ratios and deletion rates decline, responses move closer to prompt-specific AI benchmarks, and peer distinctiveness falls.” | E1_1, E1_2, E2_1 | partial |  | The record contains estimates for AI-assisted responses being longer (Words), but lacks estimates for them being cleaner, having fewer traces of drafting and revision (paste activity, keystrokes, deletion rates), greater similarity to benchmark AI output, and lower distinctiveness (peer originality). |
| A8 | result | Fully automated agent responses intensified this pattern. |  | I38 (p. 4): “Non-adversarial automated agents extend this descriptive pattern, exhibiting the weakest production traces and lowest peer originality.” | E6_1 | partial |  | The record contains an estimate for automated agent responses being longer (Words), but lacks estimates showing they exhibit the weakest production traces and lowest peer originality. |
| A9 | implication | These findings show that, in the age of generative AI, authorship must be measured rather than assumed. |  |  |  |  |  |  |
| A10 | implication | The framework allows researchers to validate study-specific measures of response authorship and recalibrate them as AI models and patterns of use change. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A7** (partial): “AI-assisted responses were longer and cleaner; they showed fewer traces of drafting and revision, greater similarity to benchmark AI output, and lower distinctiveness relative to peer responses.” — The record contains estimates for AI-assisted responses being longer (Words), but lacks estimates for them being cleaner, having fewer traces of drafting and revision (paste activity, keystrokes, deletion rates), greater similarity to benchmark AI output, and lower distinctiveness (peer originality).
- **A8** (partial): “Fully automated agent responses intensified this pattern.” — The record contains an estimate for automated agent responses being longer (Words), but lacks estimates showing they exhibit the weakest production traces and lowest peer originality.

## Main estimates no claim rests on

- E3_1: In T1, A1 versus C1 on Submitted written response, for full sample. — +3.2 pp (Table A.2, col Difference, row Submitted written response)
- E4_1: In T1, A2 versus C1 on Submitted written response, for full sample. — -1.2 pp (Table A.3, col Retention difference, row Submitted written response | AI assistance + employer intent - Control)
- E5_1: In T1, A3 versus C1 on Submitted written response, for full sample. — +2.6 pp (Table A.3, col Retention difference, row Submitted written response | AI assistance (low quality) - Control)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_1 | main | In T1, A1 versus C1 on Words, for full sample. | 0.403*** | A7 |
| E1_2 | robustness | In T1, A1 versus C1 on Words, for full sample. | 0.403*** | A7 |
| E2_1 | main | In T1, A1 versus C1 on Words, for full sample (CACE). | 0.598*** | A7 |
| E6_1 | main | In T2, A4 versus C1 on Words, for full sample. | 0.792*** | A8 |
