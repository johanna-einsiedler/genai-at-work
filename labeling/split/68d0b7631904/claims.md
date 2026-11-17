# The abstract's claims — Accepted with Minor Revisions: Value of AI-Assisted Scientific Writing (68d0b7631904)

Two calls run 2026-11-17 12:45 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,497 input and 5,742 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (11,568 characters, ending at heading: 2 Related Works), 57 sentences.

14 sentences, 5 results: 0 with a number, 5 without (1 given one by the introduction); 4 restated in the introduction. Against the record: 0 exact, 2 consistent, 3 partial, 0 none; 0/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Large Language Models have seen expanding application across domains, yet their effectiveness as assistive tools for scientific writing—an endeavor requiring precision, multimodal synthesis, and domain expertise—remains insufficiently understood. |  |  |  |  |  |  |
| A2 | background | We examine the potential of LLMs to support domain experts in scientific writing, with a focus on abstract composition. |  |  |  |  |  |  |
| A3 | method | We design an incentivized randomized controlled trial with a hypothetical conference setup where participants with relevant expertise are split into an author and reviewer pool. |  |  |  |  |  |  |
| A4 | method | Inspired by methods in behavioral science, our novel incentive structure encourages authors to edit the provided abstracts to an acceptable quality for a peer-reviewed submission. |  |  |  |  |  |  |
| A5 | method | Our 2 x 2 between-subject design expands into two dimensions: the implicit source of the provided abstract and the disclosure of it. | 2 x 2, two |  |  |  |  |  |
| A6 | result | We find authors make most edits when editing human-written abstracts compared to AI-generated abstractswithoutsource attribution, often guided by higher perceived readability in AI generation. |  | I27 (p. 2): “Figure 1: Curious case of scientific writing: We find thatexpertauthors (e.g., with PhD) make most edits when provided with human-written counterparts of AI-generated abstracts, especially so when the source of abstracts remains unattributed.” I49 (p. 3): “Without source disclosure, authors make fewer edits to AI-generated abstracts, perceiving them as more readable, though PhD-level authors edited AI text more extensively.” | E1_main, E1_supp, E1_robust, E2_main, E5_main | consistent | 1 (I27): not printed |  |
| A7 | result | Upon disclosure of source information, the volume of edits converges in both source treatments. |  | I51 (p. 3): “Disclosure of source primarily triggers social adjustments: authors reduced edits for human-written text when the source was revealed, whereas disclosure had only minor effects on AI-generated abstracts, with small impacts on perceived readability and confidence.” | E9_main, E13_main, E15_main, E17_main, E20_main | consistent |  |  (note: The introduction details the mechanics of this convergence (edits to human-written text decreased while AI-generated saw minor effects).) |
| A8 | result | Reviewer decisions remain unaffected by the source of the abstract, but bear a significant correlation with the number of edits made. |  | I50 (p. 3): “Despite these differences, reviewer evaluations showed no differences in accepting abstracts edited under no disclosure conditions.” | E6_main, E6_supp | partial |  | The record contains the effect of the source on acceptance rate under no disclosure, but lacks an estimate for the correlation between reviewer decisions and the number of edits made. (note: The introduction restates that reviewer decisions were unaffected, but it does not explicitly mention the correlation with the number of edits.) |
| A9 | result | Careful stylistic edits, especially in the case of AI-generated abstracts, in the presence of source information, improve the chance of acceptance. |  | I28 (p. 2): “With attribution, we see an opposite trend: authors made careful stylistic edits when the abstract was known to be AI-generated, which often raises the chance of getting the abstract accepted.” | E18_main, E25_main, E26_main, E27_main, E28_main, E29_main, E30_main, E31_main | partial |  | The record contains the effects of source attribution on stylistic changes and acceptance rates, but lacks a direct estimate of the correlation or mediation showing that stylistic edits themselves improve the chance of acceptance. |
| A10 | result | We find that AI-generated abstracts hold potential to reach comparable levels of acceptability to human-written ones with minimal revision, and that perceptions of AI authorship, rather than objective quality, drive much of the observed editing behavior. |  |  | E1_main, E6_main, E9_main | partial |  | The record contains estimates showing AI abstracts achieve comparable acceptance rates with fewer edits, and that disclosure of authorship alters editing behavior, but the claim that this is driven by perceptions rather than objective quality is a qualitative interpretation not explicitly quantified as an estimate. (note: This is a summarizing conclusion of the findings mixed with interpretation; there is no single sentence in the introduction that restates this exact synthesis.) |
| A11 | implication | Our findings reverberate the significance of source disclosure in collaborative scientific writing. |  |  |  |  |  |  |
| A12 | other | CCS Concepts •Human-centered computing→Empirical studies in HCI. ∗Both authors contributed equally to this research. |  |  |  |  |  |  |
| A13 | other | This work is licensed under a Creative Commons Attribution 4.0 International License. | 4.0 |  |  |  |  |  |
| A14 | other | IUI ’26, Paphos, Cyprus ©2026 Copyright held by the owner/author(s). | 26, 2026 |  |  |  |  |  |

## Claims the record does not back in full

- **A8** (partial): “Reviewer decisions remain unaffected by the source of the abstract, but bear a significant correlation with the number of edits made.” — The record contains the effect of the source on acceptance rate under no disclosure, but lacks an estimate for the correlation between reviewer decisions and the number of edits made.
- **A9** (partial): “Careful stylistic edits, especially in the case of AI-generated abstracts, in the presence of source information, improve the chance of acceptance.” — The record contains the effects of source attribution on stylistic changes and acceptance rates, but lacks a direct estimate of the correlation or mediation showing that stylistic edits themselves improve the chance of acceptance.
- **A10** (partial): “We find that AI-generated abstracts hold potential to reach comparable levels of acceptability to human-written ones with minimal revision, and that perceptions of AI authorship, rather than objective quality, drive much of the observed editing behavior.” — The record contains estimates showing AI abstracts achieve comparable acceptance rates with fewer edits, and that disclosure of authorship alters editing behavior, but the claim that this is driven by perceptions rather than objective quality is a qualitative interpretation not explicitly quantified as an estimate.

## Main estimates no claim rests on

- E4_main: In Editing scientific abstracts, AI-noInfo versus Human-noInfo on Confidence change, for full sample. — 2.34 (text)
- E7_main: In Editing scientific abstracts, AI-noInfo versus Human-noInfo on Topic-Continuity Index, for full sample. — + 0.051 (text)
- E8_main: In Editing scientific abstracts, AI-noInfo versus Human-noInfo on Nominalization Density, for full sample. — - 0.0036 (text)
- E10_main: In Editing scientific abstracts, Human-withInfo versus Human-noInfo on Original confidence, for full sample. — None (text)
- E11_main: In Editing scientific abstracts, Human-withInfo versus Human-noInfo on Confidence change, for full sample. — None (text)
- E12_main: In Editing scientific abstracts, Human-withInfo versus Human-noInfo on Acceptance rate, for full sample. — -.006 (text)
- E14_main: In Editing scientific abstracts, AI-withInfo versus AI-noInfo on Edit distance, for willingness to use AI. — None (Figure 6, panel Middle)
- E19_main: In Editing scientific abstracts, AI-withInfo versus AI-noInfo on Human-like classification rate, for full sample. — None (text)
- E21_main: In Editing scientific abstracts, AI-withInfo versus Human-withInfo on Edit distance, for believe others use GPT. — +193.86 (text)
- E22_main: In Editing scientific abstracts, AI-withInfo versus Human-withInfo on Edit distance, for would not use GPT. — -189.80 (text)
- E23_main: In Editing scientific abstracts, AI-withInfo versus Human-withInfo on Original confidence, for full sample. — None (text)
- E24_main: In Editing scientific abstracts, AI-withInfo versus Human-withInfo on Confidence change, for full sample. — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_main | main | In Editing scientific abstracts, AI-noInfo versus Human-noInfo on Edit distance, for full sample. | -64.9 | A6, A10 |
| E1_supp | supporting | In Editing scientific abstracts, AI-noInfo versus Human-noInfo on Edit distance, for full sample. |  | A6 |
| E1_robust | robustness | In Editing scientific abstracts, AI-noInfo versus Human-noInfo on Edit distance, for full sample. | 63 | A6 |
| E2_main | main | In Editing scientific abstracts, AI-noInfo versus Human-noInfo on Edit distance, for doctorate vs undergrad/masters. |  | A6 |
| E5_main | main | In Editing scientific abstracts, AI-noInfo versus Human-noInfo on Perceived readability, for full sample. |  | A6 |
| E9_main | main | In Editing scientific abstracts, Human-withInfo versus Human-noInfo on Edit distance, for full sample. |  | A7, A10 |
| E13_main | main | In Editing scientific abstracts, AI-withInfo versus AI-noInfo on Edit distance, for full sample. |  | A7 |
| E15_main | main | In Editing scientific abstracts, AI-withInfo versus AI-noInfo on Original confidence, for full sample. | -0.15 | A7 |
| E17_main | main | In Editing scientific abstracts, AI-withInfo versus AI-noInfo on Perceived readability, for full sample. |  | A7 |
| E20_main | main | In Editing scientific abstracts, AI-withInfo versus Human-withInfo on Edit distance, for full sample. |  | A7 |
| E6_main | main | In Editing scientific abstracts, AI-noInfo versus Human-noInfo on Acceptance rate, for full sample. | -0.198 | A8, A10 |
| E6_supp | supporting | In Editing scientific abstracts, AI-noInfo versus Human-noInfo on Acceptance rate, for full sample. |  | A8 |
| E18_main | main | In Editing scientific abstracts, AI-withInfo versus AI-noInfo on Acceptance rate, for full sample. | -.068 | A9 |
| E25_main | main | In Editing scientific abstracts, AI-withInfo versus Human-withInfo on Acceptance rate, for full sample. |  | A9 |
| E26_main | main | In Editing scientific abstracts, AI-withInfo versus Human-withInfo on Topic-Continuity Index, for full sample. |  | A9 |
| E27_main | main | In Editing scientific abstracts, AI-withInfo versus Human-withInfo on New-at-End Score, for full sample. |  | A9 |
| E28_main | main | In Editing scientific abstracts, AI-withInfo versus Human-withInfo on Passive-Voice Share, for full sample. |  | A9 |
| E29_main | main | In Editing scientific abstracts, AI-withInfo versus Human-withInfo on Initial-Momentum, for full sample. |  | A9 |
| E30_main | main | In Editing scientific abstracts, AI-withInfo versus Human-withInfo on Subject-Onset Distance, for full sample. |  | A9 |
| E31_main | main | In Editing scientific abstracts, AI-withInfo versus Human-withInfo on Pre-Main-Clause Length, for full sample. |  | A9 |
