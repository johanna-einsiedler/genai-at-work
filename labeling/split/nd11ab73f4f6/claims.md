# The abstract's claims — Understanding the Role of Explanation Modality in AI-assisted Decision-making (nd11ab73f4f6)

Two calls run 2026-12-03 15:59 with gemini-3.1-pro-preview, prompt version de773e57b5; 9,541 input and 8,299 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (5,591 characters, ending at heading: 2 BACKGROUND AND RELATED WORK), 33 sentences.

20 sentences, 6 results: 0 with a number, 6 without (0 given one by the introduction); 6 restated in the introduction. Against the record: 0 exact, 2 consistent, 3 partial, 1 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Advances in artificial intelligence and machine learning have led to a steep rise in the adoption of AI to augment or support human decision-making across domains. |  |  |  |  |  |  |
| A2 | background | There has been an increasing body of work addressing the benefits of model interpretability and explanations to help end-users or other stakeholders decipher the inner workings of the so-called "black box AI systems". |  |  |  |  |  |  |
| A3 | background | Yet, little is currently understood about the role of modalities through which explanations can be communicated (e.g., text, visualizations, or audio) to inform, augment, and shape human decision-making. |  |  |  |  |  |  |
| A4 | other | In our work, we address this research gap through the lens of a credibility assessment system. |  |  |  |  |  |  |
| A5 | background | Considering the deluge of information available through various channels, people constantly make decisions while considering the perceived credibility of the information they consume. |  |  |  |  |  |  |
| A6 | background | However, with an increasing information overload, assessing the credibility of the information we encounter is a non-trivial task. |  |  |  |  |  |  |
| A7 | background | To help users in this task, automated credibility assessment systems have been devised as decision support systems in various contexts (e.g., assessing the credibility of news or social media posts). |  |  |  |  |  |  |
| A8 | background | However, for these systems to be effective in supporting users, they need to be trusted and understood. |  |  |  |  |  |  |
| A9 | background | Explanations have been shown to play an essential role in informing users’ reliance on decision support systems. |  |  |  |  |  |  |
| A10 | other | In this paper, we investigate the influence of explanation modalities on an AI-assisted credibility assessment task. |  |  |  |  |  |  |
| A11 | method | We use a between-subjects experiment ( N = 375), spanning six different explanation modalities, to evaluate the role of explanation modality on the accuracy of AI-assisted decision outcomes, the perceived system trust among users, and system usability. | 375, six |  |  |  |  |  |
| A12 | result | Our results indicate that explanations play a significant role in shaping users’ reliance on the decision support system and, thereby, the accuracy of decisions made. |  | I30 (p. 2): “We found that users, when being presented with explanations, had a higher degree of agreement and performed with a higher accuracy on the credibility assessment tasks.” | est_acc_text, est_acc_audio, est_acc_graphic, est_acc_g_a, est_acc_g_t | partial |  | the record supports higher accuracy with explanations but lacks any outcome or estimates for users' reliance on the system or degree of agreement |
| A13 | result | We found that users performed with higher accuracy while assessing the credibility of statements in the presence of explanations. |  | I30 (p. 2): “We found that users, when being presented with explanations, had a higher degree of agreement and performed with a higher accuracy on the credibility assessment tasks.” | est_acc_text, est_acc_audio, est_acc_graphic, est_acc_g_a, est_acc_g_t | consistent |  |  |
| A14 | result | We also found that users had a significantly harder time agreeing on statement credibility without explanations. |  | I30 (p. 2): “We found that users, when being presented with explanations, had a higher degree of agreement and performed with a higher accuracy on the credibility assessment tasks.” |  | none |  | the record lacks an outcome and estimates for users agreeing on statement credibility |
| A15 | result | With explanations present, text and audio explanations were more effective than graphic explanations. |  | I31 (p. 2): “From the provided explanation types, text and audio explanations significantly outperformed graphic explanations.” | est_acc_text, est_acc_audio, est_acc_graphic, est_cred_audio_vs_graphic_oc | partial |  | the record shows higher means for text and audio over graphic on accuracy and a direct significant comparison between audio and graphic on credibility, but lacks a direct comparison between text and graphic |
| A16 | other | Additionally, we found that ∗Work partially performed while at Delft University of Technology, the Netherlands. |  |  |  |  |  |  (note: Parsing error: sentence mixes part of a result sentence with a footnote.) |
| A17 | other | This work is licensed under a Creative Commons Attribution International 4.0 License. | 4.0 |  |  |  |  |  |
| A18 | other | UMAP ’22, July 4–7, 2022, Barcelona, Spain © 2022 Copyright held by the owner/author(s). | 22, 4, 7, 2022, 2022 |  |  |  |  |  |
| A19 | result | ACM ISBN 978-1-4503-9207-5/22/07. https://doi.org/10.1145/3503252.3531311 combining graphical with text and/or audio explanations were significantly effective. |  | I32 (p. 2): “Additionally, we found that combining graphic with text and/or audio explanations has a significant positive effect on user performance.” | est_acc_g_a, est_acc_g_t, est_cred_g_a_oc, est_cred_g_t_oc, est_cred_g_a_c, est_cred_g_t_c | consistent |  |  (note: Parsing error: sentence mixes publication metadata with a finding.) |
| A20 | result | Such combinations of modalities led to a higher user performance than using graphical explanations alone. |  | I32 (p. 2): “Additionally, we found that combining graphic with text and/or audio explanations has a significant positive effect on user performance.” | est_acc_g_a, est_acc_g_t, est_acc_graphic | partial |  | the record shows higher accuracy means for the combinations than for graphic alone, but lacks a direct statistical comparison between them |

## Claims the record does not back in full

- **A12** (partial): “Our results indicate that explanations play a significant role in shaping users’ reliance on the decision support system and, thereby, the accuracy of decisions made.” — the record supports higher accuracy with explanations but lacks any outcome or estimates for users' reliance on the system or degree of agreement
- **A14** (none): “We also found that users had a significantly harder time agreeing on statement credibility without explanations.” — the record lacks an outcome and estimates for users agreeing on statement credibility
- **A15** (partial): “With explanations present, text and audio explanations were more effective than graphic explanations.” — the record shows higher means for text and audio over graphic on accuracy and a direct significant comparison between audio and graphic on credibility, but lacks a direct comparison between text and graphic
- **A20** (partial): “Such combinations of modalities led to a higher user performance than using graphical explanations alone.” — the record shows higher accuracy means for the combinations than for graphic alone, but lacks a direct statistical comparison between them

## Main estimates no claim rests on

- est_cred_text_oc: In T1, T_text versus C on O_cred, for overall credible statements — 0.55 (text)
- est_cred_audio_oc: In T1, T_audio versus C on O_cred, for overall credible statements — 0.68 (text)
- est_cred_g_t_onc: In T1, T_g_t versus C on O_cred, for overall not credible statements — 0.51 (text)
- est_cred_text_onc: In T1, T_text versus C on O_cred, for overall not credible statements — 0.49 (text)
- est_cred_text_c: In T1, T_text versus C on O_cred, for credible statements — 0.66 (Table 2, col Significance, row text > control)
- est_cred_audio_c: In T1, T_audio versus C on O_cred, for credible statements — 0.71 (Table 2, col Significance, row audio > control)
- est_cred_audio_sc: In T1, T_audio versus C on O_cred, for somewhat credible statements — 0.66 (Table 2, col Significance, row Somewhat credible)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_acc_text | main | In T1, T_text versus C on O_acc, for full sample |  | A12, A13, A15 |
| est_acc_audio | main | In T1, T_audio versus C on O_acc, for full sample |  | A12, A13, A15 |
| est_acc_graphic | main | In T1, T_graphic versus C on O_acc, for full sample |  | A12, A13, A15, A20 |
| est_acc_g_a | main | In T1, T_g_a versus C on O_acc, for full sample |  | A12, A13, A19, A20 |
| est_acc_g_t | main | In T1, T_g_t versus C on O_acc, for full sample |  | A12, A13, A19, A20 |
| est_cred_audio_vs_graphic_oc | main | In T1, T_audio versus T_graphic on O_cred, for overall credible statements | 0.39 | A15 |
| est_cred_g_a_oc | main | In T1, T_g_a versus C on O_cred, for overall credible statements | 0.6 | A19 |
| est_cred_g_t_oc | main | In T1, T_g_t versus C on O_cred, for overall credible statements | 0.51 | A19 |
| est_cred_g_a_c | main | In T1, T_g_a versus C on O_cred, for credible statements | 0.67 | A19 |
| est_cred_g_t_c | main | In T1, T_g_t versus C on O_cred, for credible statements | 0.62 | A19 |
