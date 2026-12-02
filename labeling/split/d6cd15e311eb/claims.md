# The abstract's claims — The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork (d6cd15e311eb)

Two calls run 2026-11-30 23:31 with gemini-3.1-pro-preview, prompt version de773e57b5; 15,438 input and 10,061 output tokens, about $0.15. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–4 (10,150 characters, ending at heading: 2. Theoretical Background), 56 sentences.

9 sentences, 5 results: 0 with a number, 5 without (1 given one by the introduction); 5 restated in the introduction. Against the record: 0 exact, 1 consistent, 1 partial, 3 none; 0/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We examine how artificial intelligence (AI) impacts three core pillars of collaboration—performance enhancement, expertise integration, and social engagement— through a preregistered field experiment with 791 professionals at Procter & Gamble, a global consumer packaged goods company. | three, 791 |  |  |  |  |  |
| A2 | method | Working on real product innovation chal lenges, professionals were randomly assigned to work either with or without AI, and either individually or with another professional in new product development teams. |  |  |  |  |  |  |
| A3 | result | Our find ings show that (1) AI significantly enhances performance: individuals with AI matched the performance of teams without AI, suggesting that AI can effectively replicate certain bene fits of human collaboration. |  | I40 (p. 4): “Our findings show that AI reproduces some of the benefits of human collaboration, acting as a cybernetic teammate.” I41 (p. 4): “2 Individuals with AI produce solutions at a quality level comparable to two-person teams, indicat ing that AI can indeed stand in for certain collabora tive functions.” | e1_1, e2_1 | partial | 2 (I41): not printed | The record shows that AI enhances individual performance (e2), but it lacks a direct numerical estimate comparing individuals with AI to teams without AI (e5). (note: The '(1)' is an enumeration marker rather than a quantity of the finding.) |
| A4 | result | Moreover, (2) AI helps bridge functional silos: without AI, research and development professionals tended to suggest more technical solutions, whereas commercial professionals leaned toward commercially oriented proposals. |  | I42 (p. 4): “The adoption of AI also broadens the user’s reach in areas outside their core expertise.” I43 (p. 4): “Workers without deep product development experi ence, for example, can leverage AI’s suggestions to bridge gaps in knowledge or domain understanding, reproducing some of the knowledge integration typi cally achieved through human collaboration.” I44 (p. 4): “This has the potential to diminish functional boundaries, improving access to expertise within teams and orga nizations.” |  | none |  | The record extracts no numerical estimates for the degree of solution technicality or commercial orientation by professional background. (note: The introduction restates this more generally as bridging knowledge gaps, without the specific R&D vs. commercial breakdown.) |
| A5 | result | Profes sionals using AI produced more balanced solutions, regardless of their professional back ground. |  | I42 (p. 4): “The adoption of AI also broadens the user’s reach in areas outside their core expertise.” I43 (p. 4): “Workers without deep product development experi ence, for example, can leverage AI’s suggestions to bridge gaps in knowledge or domain understanding, reproducing some of the knowledge integration typi cally achieved through human collaboration.” I44 (p. 4): “This has the potential to diminish functional boundaries, improving access to expertise within teams and orga nizations.” |  | none |  | The record lacks any estimates measuring the balance or technicality of solutions produced with AI across different professional backgrounds. (note: A4 and A5 jointly describe the finding that AI bridges functional silos, which is restated in I42-I44.) |
| A6 | result | (3) AI’s language-based interface prompted more positive self-reported emotional responses among participants, suggesting it can fulfill part of the social and motivational role traditionally offered by human teammates. |  | I45 (p. 4): “Moreover, professionals reported more pos itive emotions and fewer negative emotions when engaging with AI compared with working alone, echoing some of the emotional benefits traditionally associated with human teamwork.” | e18_1, e21_1 | consistent |  |  |
| A7 | result | Finally, decomposing the innovation pro cess suggests that AI primarily enhances the quality of generated ideas, shifting the distri bution of creative output upward, whereas human judgment retains value in evaluative selection. |  | I49 (p. 4): “By analyzing performance at each stage, we find that AI’s benefits stem primarily from enhancing idea generation quality rather than improving selection accuracy.” I50 (p. 4): “AI shifts the distribution of creative output upward, producing better ideas from the outset while preserving variance in outcomes.” I51 (p. 4): “This pattern sug gests AI functions as a quality amplifier in collabora tive work, improving the raw material of innovation while human evaluative judgment continues to play a role in identifying the most promising concepts.” |  | none |  | The record extracts no numerical estimates for the quality of generated ideas (e23-e25) or the accuracy of evaluative selection (e26-e28). |
| A8 | implication | This finding highlights the multiple and complementary roles that human and AI partners can play in new product development tasks and creative problem solving. |  |  |  |  |  |  |
| A9 | implication | More generally, our results suggest that AI adoption in knowledge work affects not only performance but also how expertise and sociality appear within teams, offering insights into the impact of generative AI on collaborative work within organizations. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A3** (partial): “Our find ings show that (1) AI significantly enhances performance: individuals with AI matched the performance of teams without AI, suggesting that AI can effectively replicate certain bene fits of human collaboration.” — The record shows that AI enhances individual performance (e2), but it lacks a direct numerical estimate comparing individuals with AI to teams without AI (e5).
- **A4** (none): “Moreover, (2) AI helps bridge functional silos: without AI, research and development professionals tended to suggest more technical solutions, whereas commercial professionals leaned toward commercially oriented proposals.” — The record extracts no numerical estimates for the degree of solution technicality or commercial orientation by professional background.
- **A5** (none): “Profes sionals using AI produced more balanced solutions, regardless of their professional back ground.” — The record lacks any estimates measuring the balance or technicality of solutions produced with AI across different professional backgrounds.
- **A7** (none): “Finally, decomposing the innovation pro cess suggests that AI primarily enhances the quality of generated ideas, shifting the distri bution of creative output upward, whereas human judgment retains value in evaluative selection.” — The record extracts no numerical estimates for the quality of generated ideas (e23-e25) or the accuracy of evaluative selection (e26-e28).

## Main estimates no claim rests on

- e3_1: In t1, arm4 versus arm1 on o_qual. — 0.392*** (Table 2, col Quality, row Team + AI)
- e4_1: In t1, arm4 versus arm2 on o_qual. — None (Table 2, col Quality, row Team + AI - Team No AI)
- e6_1: In t1, arm2 versus arm1 on o_len. — 30.456 (Table 3, col Length, row Team No AI)
- e7_1: In t1, arm3 versus arm1 on o_len. — 504.507*** (Table 3, col Length, row Individual + AI)
- e8_1: In t1, arm4 versus arm1 on o_len. — 543.745*** (Table 3, col Length, row Team + AI)
- e9_1: In t1, arm2 versus arm1 on o_qual, for Noncore jobs. — 0.023 (Table 4, col Noncore jobs Model 1, row Team No AI)
- e10_1: In t1, arm3 versus arm1 on o_qual, for Noncore jobs. — 0.324** (Table 4, col Noncore jobs Model 1, row Individual + AI)
- e11_1: In t1, arm4 versus arm1 on o_qual, for Noncore jobs. — 0.330+ (Table 4, col Noncore jobs Model 1, row Team + AI)
- e12_1: In t1, arm2 versus arm1 on o_qual, for Core jobs. — 0.309** (Table 4, col Core jobs Model 1, row Team No AI)
- e13_1: In t1, arm3 versus arm1 on o_qual, for Core jobs. — 0.433*** (Table 4, col Core jobs Model 1, row Individual + AI)
- e14_1: In t1, arm4 versus arm1 on o_qual, for Core jobs. — 0.397** (Table 4, col Core jobs Model 1, row Team + AI)
- e17_1: In t1, arm2 versus arm1 on o_pos. — 0.269** (Table 5, col Positive emotions, row Team No AI)
- e19_1: In t1, arm4 versus arm1 on o_pos. — 0.635*** (Table 5, col Positive emotions, row Team + AI)
- e20_1: In t1, arm2 versus arm1 on o_neg. — -0.136 (Table 6, col Negative emotions, row Team No AI)
- e22_1: In t1, arm4 versus arm1 on o_neg. — -0.235** (Table 6, col Negative emotions, row Team + AI)
- e32_1: In t1, arm2 versus arm1 on o_top10. — 0.037 (Table 9, col Top quality, row Team No AI)
- e33_1: In t1, arm3 versus arm1 on o_top10. — 0.019 (Table 9, col Top quality, row Individual + AI)
- e34_1: In t1, arm4 versus arm1 on o_top10. — 0.092** (Table 9, col Top quality, row Team + AI)
- e35_1: In t1, arm4 versus arm2 on o_top10. — None (Table 9, col Top quality, row Team + AI - Team No AI)
- e36_1: In t1, arm4 versus arm3 on o_top10. — None (Table 9, col Top quality, row Team + AI - Individual + AI)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| e1_1 | main | In t1, arm2 versus arm1 on o_qual. | 0.245** | A3 |
| e2_1 | main | In t1, arm3 versus arm1 on o_qual. | 0.373*** | A3 |
| e18_1 | main | In t1, arm3 versus arm1 on o_pos. | 0.457*** | A6 |
| e21_1 | main | In t1, arm3 versus arm1 on o_neg. | -0.233** | A6 |
