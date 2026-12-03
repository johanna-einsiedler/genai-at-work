# The abstract's claims — The effects of generative AI’s human-like competencies on clinical decision-making (nd7069c4be5f)

Two calls run 2026-12-03 16:01 with gemini-3.1-pro-preview, prompt version de773e57b5; 12,650 input and 3,427 output tokens, about $0.07. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–9 (30,060 characters, ending at cap), 130 sentences.

7 sentences, 2 results: 0 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 2 consistent, 0 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative AI (genAI) has revolutionized clinical AI systems by leveraging human language. |  |  |  |  |  |  |
| A2 | background | Yet, challenges remain in its integra tion into clinical settings, particularly regarding the risk of physi cians relying on hallucinated advice. |  |  |  |  |  |  |
| A3 | method | We conducted an experimental study with 368 novice physicians who diagnosed patient cases while being augmented with clinical genAI systems. | 368 |  |  |  |  |  |
| A4 | method | A theoretical model was empirically tested to examine how anthro pomorphism and advice elaboration affect trust and cognitive load as mediators for appropriate reliance. |  |  |  |  |  |  |
| A5 | result | Findings show that augment ing clinical decisions with genAI systems can improve physicians’ diagnostic accuracy but also frequently results in inappropriate reliance on hallucinated advice due to miscalibrated trust. |  | I38 (p. 3): “Our study reveals social and ethical risks associated with the use of clinical genAI systems by misleading physicians into relying on hallucinated diagnostic advice, potentially replacing human agency more broadly than pre viously acknowledged.” | est_accuracy_prepost, est_overreliance | consistent |  |  (note: The introduction restates the finding about inappropriate reliance on hallucinated advice in I38, but it does not explicitly restate the finding about improved diagnostic accuracy.) |
| A6 | result | Moreover, we emphasize the uncanny familiarity evoked by anthro pomorphizing genAI systems, which diminishes trust while redu cing cognitive load. |  | I40 (p. 3): “In particular, our findings enhance our understanding of the perceived human- likeness of AI systems (Chandra et al., 2022 ; Pfeuffer et al., 2019 ; Saffarizadeh et al., 2024 ; Seeger et al., 2021 ) by revealing a novel boundary condition: the uncanny familiarity evoked by anthropomorphising genAI systems, which simultaneously diminishes trust while reducing cognitive load.” | est_trust_anthro_1, est_cogload_anthro_m1 | consistent |  |  |
| A7 | implication | Our findings highlight the benefits and ethical challenges of genAI in clinical decision support, underscoring the need to balance its advantages with safeguarding the integrity of physicians’ decision agency. |  |  |  |  |  |  |

## Main estimates no claim rests on

- est_trust_elab_1: In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system — None (text)
- est_trust_elab_lownfc: In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system, for low need for cognition — 0.1887 (text)
- est_trust_elab_highnfc: In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system, for high need for cognition — 0.5401 (text)
- est_trust_elab_intnfc_m3: In Clinical Decision Augmentation Task, Elaborate advice versus Concise advice on Trust in the genAI system, for high need for cognition vs low need for cognition — 0.3515 (Table C1, col Estimate, row Advice Elaboration*Need for Cognition)
- est_reliance_desc: In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on AI reliance — None (text)
- est_correctselfreliance: In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Correct Self-Reliance — None (Table 3, col Physician’s Final Decision Correct, row Correct)
- est_correctaireliance: In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Correct AI Reliance — None (Table 3, col Physician’s Final Decision Correct, row Incorrect)
- est_underreliance: In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Underreliance — None (Table 3, col Physician’s Final Decision Incorrect, row Incorrect)
- est_mc_anthro: In Manipulation Check Study, MC Anthropomorphic genAI versus MC Non-anthropomorphic genAI on Perceived Anthropomorphism — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_accuracy_prepost | main | In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus Pre-advice decision on Decision accuracy | 6 | A5 |
| est_overreliance | main | In Clinical Decision Augmentation Task, Post-advice decision (pooled) versus No comparison (descriptive baseline) on Ove |  | A5 |
| est_trust_anthro_1 | main | In Clinical Decision Augmentation Task, Anthropomorphic genAI versus Non-anthropomorphic genAI on Trust in the genAI sys |  | A6 |
| est_cogload_anthro_m1 | main | In Clinical Decision Augmentation Task, Anthropomorphic genAI versus Non-anthropomorphic genAI on Perceived cognitive lo | -0.3010 | A6 |
