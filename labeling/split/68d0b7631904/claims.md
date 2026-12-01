# The abstract's claims — Accepted with Minor Revisions: Value of AI-Assisted Scientific Writing (68d0b7631904)

Two calls run 2026-11-30 23:26 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,721 input and 8,361 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (11,568 characters, ending at heading: 2 Related Works), 57 sentences.

14 sentences, 5 results: 0 with a number, 5 without (1 given one by the introduction); 4 restated in the introduction. Against the record: 0 exact, 2 consistent, 3 partial, 0 none; 0/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Large Language Models have seen expanding application across domains, yet their effectiveness as assistive tools for scientific writing—an endeavor requiring precision, multimodal synthesis, and domain expertise—remains insufficiently understood. |  |  |  |  |  |  |
| A2 | background | We examine the potential of LLMs to support domain experts in scientific writing, with a focus on abstract composition. |  |  |  |  |  |  |
| A3 | method | We design an incentivized randomized controlled trial with a hypothetical conference setup where participants with relevant expertise are split into an author and reviewer pool. |  |  |  |  |  |  |
| A4 | method | Inspired by methods in behavioral science, our novel incentive structure encourages authors to edit the provided abstracts to an acceptable quality for a peer-reviewed submission. |  |  |  |  |  |  |
| A5 | method | Our 2 x 2 between-subject design expands into two dimensions: the implicit source of the provided abstract and the disclosure of it. | 2 x 2, two |  |  |  |  |  |
| A6 | result | We find authors make most edits when editing human-written abstracts compared to AI-generated abstractswithoutsource attribution, often guided by higher perceived readability in AI generation. |  | I27 (p. 2): “Figure 1: Curious case of scientific writing: We find thatexpertauthors (e.g., with PhD) make most edits when provided with human-written counterparts of AI-generated abstracts, especially so when the source of abstracts remains unattributed.” I49 (p. 3): “Without source disclosure, authors make fewer edits to AI-generated abstracts, perceiving them as more readable, though PhD-level authors edited AI text more extensively.” | est_1, est_2, est_3, est_4 | consistent | 1 (I27): not printed |  |
| A7 | result | Upon disclosure of source information, the volume of edits converges in both source treatments. |  | I51 (p. 3): “Disclosure of source primarily triggers social adjustments: authors reduced edits for human-written text when the source was revealed, whereas disclosure had only minor effects on AI-generated abstracts, with small impacts on perceived readability and confidence.” | est_11, est_13, est_14, est_17 | partial |  | The record lacks a comparison between the Human-written, With Info and Human-written, No Info arms to support the claim that authors reduced edits for human-written text when the source was revealed. (note: The introduction details the mechanics of this convergence (edits to human-written text decreased while AI-generated saw minor effects).) |
| A8 | result | Reviewer decisions remain unaffected by the source of the abstract, but bear a significant correlation with the number of edits made. |  | I50 (p. 3): “Despite these differences, reviewer evaluations showed no differences in accepting abstracts edited under no disclosure conditions.” | est_8, est_22 | partial |  | The record lacks an estimate of the correlation between the number of edits made and the acceptance rate. (note: The introduction restates that reviewer decisions were unaffected, but it does not explicitly mention the correlation with the number of edits.) |
| A9 | result | Careful stylistic edits, especially in the case of AI-generated abstracts, in the presence of source information, improve the chance of acceptance. |  | I28 (p. 2): “With attribution, we see an opposite trend: authors made careful stylistic edits when the abstract was known to be AI-generated, which often raises the chance of getting the abstract accepted.” | est_23, est_24, est_25, est_26, est_27, est_28 | partial |  | The record provides estimates for the stylistic edits made under the disclosure condition but lacks an estimate linking these edits to an increased chance of acceptance. |
| A10 | result | We find that AI-generated abstracts hold potential to reach comparable levels of acceptability to human-written ones with minimal revision, and that perceptions of AI authorship, rather than objective quality, drive much of the observed editing behavior. |  |  | est_1, est_8, est_11, est_14, est_17, est_18, est_19, est_22 | consistent |  |  (note: This is a summarizing conclusion of the findings mixed with interpretation; there is no single sentence in the introduction that restates this exact synthesis.) |
| A11 | implication | Our findings reverberate the significance of source disclosure in collaborative scientific writing. |  |  |  |  |  |  |
| A12 | other | CCS Concepts •Human-centered computing→Empirical studies in HCI. ∗Both authors contributed equally to this research. |  |  |  |  |  |  |
| A13 | other | This work is licensed under a Creative Commons Attribution 4.0 International License. | 4.0 |  |  |  |  |  |
| A14 | other | IUI ’26, Paphos, Cyprus ©2026 Copyright held by the owner/author(s). | 26, 2026 |  |  |  |  |  |

## Claims the record does not back in full

- **A7** (partial): “Upon disclosure of source information, the volume of edits converges in both source treatments.” — The record lacks a comparison between the Human-written, With Info and Human-written, No Info arms to support the claim that authors reduced edits for human-written text when the source was revealed.
- **A8** (partial): “Reviewer decisions remain unaffected by the source of the abstract, but bear a significant correlation with the number of edits made.” — The record lacks an estimate of the correlation between the number of edits made and the acceptance rate.
- **A9** (partial): “Careful stylistic edits, especially in the case of AI-generated abstracts, in the presence of source information, improve the chance of acceptance.” — The record provides estimates for the stylistic edits made under the disclosure condition but lacks an estimate linking these edits to an increased chance of acceptance.

## Main estimates no claim rests on

- est_5: In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Confidence in edits (post-edit), for full sample. — 2.34 (text)
- est_9: In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Topic-Continuity Index change, for full sample. — + 0.051 (text)
- est_10: In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Nominalization Density change, for full sample. — − 0.0036 (text)
- est_12: In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Character-level edit distance, for willing to use AI. — None (text)
- est_15: In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Acceptance rate, for full sample. — −.068 (text)
- est_16: In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Probability that edited abstract is no longer classified as AI, for full sample. — None (text)
- est_20: In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Original confidence (pre-edit), for full sample. — None (text)
- est_21: In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Confidence change, for full sample. — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_1 | main | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Character-level edit distance, f | 63 | A6, A10 |
| est_2 | robustness | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Character-level edit distance, f | −64.9 | A6 |
| est_3 | main | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Character-level edit distance, f |  | A6 |
| est_4 | main | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Perceived readability, for full  |  | A6 |
| est_11 | main | In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Character-level edit distance,  |  | A7, A10 |
| est_13 | main | In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Original confidence (pre-edit), | −0.15 | A7 |
| est_14 | main | In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Perceived readability, for full |  | A7, A10 |
| est_17 | main | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Character-level edit distanc |  | A7, A10 |
| est_8 | main | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Acceptance rate, for full sample | −0.198 | A8, A10 |
| est_22 | main | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Acceptance rate, for full sa |  | A8, A10 |
| est_23 | main | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Topic-Continuity Index chang |  | A9 |
| est_24 | main | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on New-at-End Score change, for |  | A9 |
| est_25 | main | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Passive-Voice Share change,  |  | A9 |
| est_26 | main | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Initial-Momentum change, for |  | A9 |
| est_27 | main | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Subject-Onset Distance chang |  | A9 |
| est_28 | main | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Pre-Main-Clause Length chang |  | A9 |
| est_18 | main | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Character-level edit distanc | +193.86 | A10 |
| est_19 | main | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Character-level edit distanc | −189.80 | A10 |
