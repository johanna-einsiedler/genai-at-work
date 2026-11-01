# The abstract's claims — Promotion or substitution? The effect of AI assistants on physician performance in online healthcare platforms (e256115cf988)

Two calls run 2026-11-01 08:47 with gemini-3.1-pro-preview, prompt version de773e57b5; 12,768 input and 6,364 output tokens, about $0.10. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–9 (30,006 characters, ending at cap), 179 sentences.

12 sentences, 3 results: 1 with a number, 2 without (0 given one by the introduction); 3 restated in the introduction. Against the record: 1 exact, 1 consistent, 1 partial, 0 none; 1/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Purpose – Artificial intelligence (AI) is fundamentally reshaping healthcare delivery. |  |  |  |  |  |  |
| A2 | background | Physician-specific AI assistants, trained on individual physicians’ medical data, now provide personalized medical advice on online healthcare platforms. |  |  |  |  |  |  |
| A3 | background | While AI assistants improve the availability of physician expertise, they may substitute for cognitive tasks traditionally undertaken by physicians. |  |  |  |  |  |  |
| A4 | background | Despite this tension, few studies have examined how AI assistants affect physician performance. |  |  |  |  |  |  |
| A5 | background | This study aims to examine the causal impact of introducing AI assistants on physician consultation volume and how physicians’ existing resource configurations shape this impact. |  |  |  |  |  |  |
| A6 | method | Design/methodology/approach – This study leveraged the introduction of AI assistants on a leading online healthcare platform to establish a quasi-natural experimental setting. |  |  |  |  |  |  |
| A7 | method | We constructed a panel dataset covering 3,668 physicians and employed a difference-in-differences model to identify the causal effect of AI assistants on physician performance. | 3,668 |  |  |  |  |  |
| A8 | result | Findings – The results suggest that the introduction of AI assistants significantly improves physician performance, with physicians experiencing a 3.6% increase in consultation volume. | 3.6% | I48 (p. 3): “Our findings reveal that AI assistants significantly increase physicians’ consultation volume.” | est_E1_T2_M1 | exact | 3.6% (abstract): exact in est_E1_T2_M1.text_quote | 3.6% matches the 0.036 log points estimate for the full sample in est_E1_T2_M1 (note: The exact percentage (3.6%) is not restated in the provided introduction sentences.) |
| A9 | result | Moderation analyses reveal that the positive effect is weaker for high-reputation physicians and those with broader knowledge. |  | I49 (p. 3): “Notably, both physician reputation and knowledge breadth negatively moderate this effect.” | est_E15_T5_M1, est_E16_T5_M2 | partial |  | the record reports positive interaction estimates for reputation and knowledge breadth, which contradicts the claim's statement that they negatively moderate the effect |
| A10 | result | Further heterogeneity analysis shows that the effect is invariant to physician gender but more pronounced among physicians in non-first-tier cities. |  | I50 (p. 3): “Heterogeneity analyses further show consistent effects across physician gender but stronger benefits for physicians in non-first-tier cities.” | est_E17_T6_M1, est_E18_T6_M2, est_E19_T6_M3, est_E20_T6_M4, est_E21_T6_M5, est_E22_T6_M6 | consistent |  |  |
| A11 | other | Originality/value – This study provides causal evidence of the impact of AI assistants on individual performance in an online healthcare setting. |  |  |  |  |  |  |
| A12 | other | It further reveals how physicians’ existing resource configurations shape AI’s impact from a resource-based view and offers suggestive evidence on its promotion and substitution pathways. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A9** (partial): “Moderation analyses reveal that the positive effect is weaker for high-reputation physicians and those with broader knowledge.” — the record reports positive interaction estimates for reputation and knowledge breadth, which contradicts the claim's statement that they negatively moderate the effect

## Main estimates no claim rests on

- est_E12_T4_M4: In Providing online consultations (main sample), Treatment group (AI assistant) versus Control group (No AI assistant) on Monthly review volume, for full sample, at post-treatment. — 0.183*** (Table 4, col Model 4, row Treat 3 Post)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E1_T2_M1 | main | In Providing online consultations (main sample), Treatment group (AI assistant) versus Control group (No AI assistant) o | 0.036** | A8 |
| est_E15_T5_M1 | main | In Providing online consultations (main sample), Treatment group (AI assistant) versus Control group (No AI assistant) o | 0.072* | A9 |
| est_E16_T5_M2 | main | In Providing online consultations (main sample), Treatment group (AI assistant) versus Control group (No AI assistant) o | 0.053** | A9 |
| est_E17_T6_M1 | main | In Providing online consultations (main sample), Treatment group (AI assistant) versus Control group (No AI assistant) o | 0.036* | A10 |
| est_E18_T6_M2 | main | In Providing online consultations (main sample), Treatment group (AI assistant) versus Control group (No AI assistant) o | 0.033 | A10 |
| est_E19_T6_M3 | main | In Providing online consultations (main sample), Treatment group (AI assistant) versus Control group (No AI assistant) o | 0.005 | A10 |
| est_E20_T6_M4 | main | In Providing online consultations (main sample), Treatment group (AI assistant) versus Control group (No AI assistant) o | 0.006 | A10 |
| est_E21_T6_M5 | main | In Providing online consultations (main sample), Treatment group (AI assistant) versus Control group (No AI assistant) o | 0.073** | A10 |
| est_E22_T6_M6 | main | In Providing online consultations (main sample), Treatment group (AI assistant) versus Control group (No AI assistant) o | 0.076* | A10 |
