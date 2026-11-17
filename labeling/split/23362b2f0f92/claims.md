# The abstract's claims — Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance (23362b2f0f92)

Two calls run 2026-11-17 06:55 with gemini-3.1-pro-preview, prompt version de773e57b5; 13,138 input and 7,485 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–6 (10,803 characters, ending at heading: 2 Theory), 53 sentences.

12 sentences, 8 results: 4 with a number, 4 without (1 given one by the introduction); 8 restated in the introduction. Against the record: 0 exact, 2 consistent, 4 partial, 2 none; 6/15 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We examined the mechanisms underlying productivity and performance gains from AI agents using a large-scale experiment on Pairit, a platform we developed to study human-AI collaboration. |  |  |  |  |  |  |
| A2 | method | We randomly assigned 2,234 participants to human-human and human-AI teams that produced 11,024 ads for a think tank. | 2,234, 11,024 |  |  |  |  |  |
| A3 | method | We evaluated the ads using independent human ratings and a field experiment onXwhich garnered ∼5M impressions. | ∼5M |  |  |  |  |  |
| A4 | result | We found human-AI teams produced 50% more ads per worker and higher text quality, while human-human teams produced higher image quality, suggesting ajagged frontierof AI agent capability. | 50% | I34 (p. 4): “We found evidence of all three effects in our agentic setting: human-AI teams produced 50% more ads per worker, higher-quality text, and more homogeneous outputs, while human-human teams produced higher-quality images.” | E1_main, E1_rob, E4_main, E4_rob, E7_main, E7_rob | partial | 50% (abstract): exact in E1_main.text_quote; 50% (I34): exact in E1_main.text_quote; three (I34): not printed | The 50% increase in ads per worker is a computed ratio (1.925 over 3.85 in E1_rob) that is not printed in the record; the directions for text and image quality are supported. |
| A5 | result | Human-AI teams also produced more homogeneous outputs (ordiversity collapse) as their ads were more self-similar. |  | I34 (p. 4): “We found evidence of all three effects in our agentic setting: human-AI teams produced 50% more ads per worker, higher-quality text, and more homogeneous outputs, while human-human teams produced higher-quality images.” | E13_main | consistent | 50% (I34): not printed; three (I34): not printed |  |
| A6 | result | The field experiment revealed higher text quality (produced by human-AI teams) improved click-through rates and view-through duration, while higher image quality (produced by human-human teams) improved cost-per-click rates. |  | I35 (p. 4): “Field tests revealed that higher image quality (from human-human teams) improved cost-per-click while higher text quality (from human-AI teams) improved click-through rates and view-through rates, with these offsetting quality effects explaining similar overall field experiment ad performance across team types.” |  | none |  | The record contains treatment effects on field metrics but lacks estimates showing the relationship between text or image quality and click-through rates, view-through duration, or cost-per-click. (note: The abstract mentions 'view-through duration' while the introduction (I35) refers to 'view-through rates'.) |
| A7 | result | We found three mechanisms explained these effects. | three | I36 (p. 4): “Most importantly, we found that specific teamwork dynamics—task-orientation,delegation, 4” I37 (p. 5): “andAI recognition—moderate these effects.” |  | none | three (abstract): not printed; 4 (I36): not printed | The record lists subgroups and outcomes but does not estimate the count of mechanisms as a distinct quantity. |
| A8 | result | First, human-AI collaboration was significantly moretask-oriented, with 25% more task-oriented messages and 18% fewer interpersonal messages. | 25%, 18% | I40 (p. 5): “Furthermore, human-AI teams sent 25% morecontent-andprocess-oriented messages, especially messages containing suggestions, instructions, prioritization, and planning.” I41 (p. 5): “Conversely, human-human teams sent 18% moresocialandemotionalmessages, including messages that expressed rapport building, self-assessment, and concern.” | E22_main, E24_main, E32_main, E33_main, E34_main, E35_main | partial | 25% (abstract): not printed; 18% (abstract): not printed; 25% (I40): not printed; 18% (I41): not printed | The 25% and 18% are computed from the effects and reference means for the respective message types (e.g., E22_main and E24_main) but are not printed as such. (note: The abstract states human-AI teams had '18% fewer interpersonal messages', whereas the introduction (I41) states human-human teams sent '18% more social and emotional messages'.) |
| A9 | result | Second, human-AI collaboration displayed moredelegation, as participants delegated 17% more work to AI agents than to human partners and performed 62% fewer direct text edits when working with AI. | 17%, 62% | I43 (p. 5): “We also tracked work process changes: human-AI teams made 62% fewer direct edits to the copy and delegated 17% more work to their AI partners.” | E26_main, E28_main | partial | 17% (abstract): exact in E28_main.text_quote; 62% (abstract): exact in E26_main.text_quote; 62% (I43): exact in E26_main.text_quote; 17% (I43): exact in E28_main.text_quote | The 17% and 62% are computed from the effects and reference means in E28_main and E26_main but are not printed as such. ⚑ every stated number printed, but not called exact |
| A10 | result | Third, recognitionthat the collaborator was an AI moderated these effects as participants who correctly identified they were working with AI were more task-oriented and more likely to delegate work. |  | I45 (p. 5): “To support the idea that AI reshapes teamwork, we found that participants who correctly recognized that they were working with AI were more task-oriented and more likely to delegate work to their AI partners, teamwork processes associated with higher performance.” | E23_main, E29_main | consistent |  |  |
| A11 | result | These mechanisms, in turn, explained performance as task-oriented communication improved ad quality, specifically when working with AI, while interpersonal communication reduced ad quality; delegation improved text quality but had no effect on image quality (consistent with the jagged frontier) and was positively associated with diversity collapse, creating homogeneous outputs of higher average quality. |  | I42 (p. 5): “Task-orientation, when working with AI, was then associated with higher text quality, image quality and likelihood of clicking, while interpersonal communication was associated with lower text quality, image quality and likelihood of clicking.” I44 (p. 5): “Higher delegation was then associated with improved text quality but not image quality, and with reduced output diversity.” | E5_main, E6_main, E8_main, E9_main, E11_main, E12_main | partial |  | The record supports the effects of task-oriented and interpersonal communication on ad quality, but lacks estimates for the association of delegation with text quality, image quality, and output diversity. |
| A12 | implication | The results suggest AI agents drive changes in productivity, performance, and output diversity by reshaping teamwork. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “We found human-AI teams produced 50% more ads per worker and higher text quality, while human-human teams produced higher image quality, suggesting ajagged frontierof AI agent capability.” — The 50% increase in ads per worker is a computed ratio (1.925 over 3.85 in E1_rob) that is not printed in the record; the directions for text and image quality are supported.
- **A6** (none): “The field experiment revealed higher text quality (produced by human-AI teams) improved click-through rates and view-through duration, while higher image quality (produced by human-human teams) improved cost-per-click rates.” — The record contains treatment effects on field metrics but lacks estimates showing the relationship between text or image quality and click-through rates, view-through duration, or cost-per-click.
- **A7** (none): “We found three mechanisms explained these effects.” — The record lists subgroups and outcomes but does not estimate the count of mechanisms as a distinct quantity.
- **A8** (partial): “First, human-AI collaboration was significantly moretask-oriented, with 25% more task-oriented messages and 18% fewer interpersonal messages.” — The 25% and 18% are computed from the effects and reference means for the respective message types (e.g., E22_main and E24_main) but are not printed as such.
- **A9** (partial): “Second, human-AI collaboration displayed moredelegation, as participants delegated 17% more work to AI agents than to human partners and performed 62% fewer direct text edits when working with AI.” — The 17% and 62% are computed from the effects and reference means in E28_main and E26_main but are not printed as such.
- **A11** (partial): “These mechanisms, in turn, explained performance as task-oriented communication improved ad quality, specifically when working with AI, while interpersonal communication reduced ad quality; delegation improved text quality but had no effect on image quality (consistent with the jagged frontier) and was positively associated with diversity collapse, creating homogeneous outputs of higher average quality.” — The record supports the effects of task-oriented and interpersonal communication on ad quality, but lacks estimates for the association of delegation with text quality, image quality, and output diversity.

## Main estimates no claim rests on

- E2_main: In Ad Creation Task, Human-AI versus Human-Human on Productivity (Individual), for by Task-Oriented communication — 4.693 ∗∗∗ (Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI)
- E3_main: In Ad Creation Task, Human-AI versus Human-Human on Productivity (Individual), for by Interpersonal communication — -4.799 ∗∗∗ (Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI)
- E10_main: In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (Human), for full sample — -0.013 (Table 2, col Click, row Human-AI)
- E14_main: In Ad Creation Task, Human-AI versus Human-Human on Output Diversity, for by Task-Oriented communication — -0.035 (Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI)
- E15_main: In Ad Creation Task, Human-AI versus Human-Human on Output Diversity, for by Interpersonal communication — 0.030 (Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI)
- E16_main: In Ad Creation Task, Human-AI versus Human-Human on Cost-per-click (CPC), for full sample — 0.122 (Table 3, col CPC ($), row Human-AI)
- E17_main: In Ad Creation Task, Human-AI versus Human-Human on Click-through rate (CTR), for full sample — -0.000 (Table 3, col CTR (%), row Human-AI)
- E18_main: In Ad Creation Task, Human-AI versus Human-Human on View-through duration (VTD), for full sample — 0.002 (Table 3, col VTD (log-sec), row Human-AI)
- E19_main: In Ad Creation Task, Human-AI versus Human-Human on View-through rate (VTR), for full sample — -0.000 (Table I, col VTR, row Human-AI)
- E20_main: In Ad Creation Task, Human-AI versus Human-Human on Message Count, for full sample — 12.580 ∗∗∗ (Table 4, col Count, row Human-AI)
- E21_main: In Ad Creation Task, Human-AI versus Human-Human on Message Count, for by Recognition — 11.453 ∗∗∗ (Table 5, col Count, row Human-AI×Recognition)
- E25_main: In Ad Creation Task, Human-AI versus Human-Human on Interpersonal Messages, for by Recognition — -0.059∗∗ (Table 5, col Interpersonal, row Human-AI×Recognition)
- E27_main: In Ad Creation Task, Human-AI versus Human-Human on Copy Edits, for by Recognition — 150.632∗ (Table 5, col Copy Edits, row Human-AI×Recognition)
- E30_main: In Ad Creation Task, Human-AI versus Human-Human on Image Edits, for full sample — 6.592∗∗∗ (Table C, col Image Edits, row Human-AI)
- E31_main: In Ad Creation Task, Human-AI versus Human-Human on AI Images Generated, for full sample — 0.328 (Table C, col AI Images, row Human-AI)
- E36_main: In Ad Creation Task, Human-AI versus Human-Human on Feedback Messages, for full sample — 0.022∗∗∗ (Table D, col Feedback, row Human-AI)
- E37_main: In Ad Creation Task, Human-AI versus Human-Human on Productivity (Team), for full sample — -1.847 ∗∗∗ (Table B, col Team, row Human-AI)
- E38_main: In Ad Creation Task, Human-AI versus Human-Human on Headline Completion, for full sample — 0.150 ∗∗∗ (Table E, col Headline, row Human-AI)
- E39_main: In Ad Creation Task, Human-AI versus Human-Human on Primary Text Completion, for full sample — 0.169∗∗∗ (Table E, col Primary Text, row Human-AI)
- E40_main: In Ad Creation Task, Human-AI versus Human-Human on Description Completion, for full sample — 0.161∗∗∗ (Table E, col Description, row Human-AI)
- E41_main: In Ad Creation Task, Human-AI versus Human-Human on Text Quality (AI), for full sample — 0.128 ∗∗∗ (Table H, col Text, row Human-AI)
- E42_main: In Ad Creation Task, Human-AI versus Human-Human on Image Quality (AI), for full sample — -0.011 (Table H, col Image, row Human-AI)
- E43_main: In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (AI), for full sample — 0.071∗∗∗ (Table H, col Click, row Human-AI)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_main | main | In Ad Creation Task, Human-AI versus Human-Human on Productivity (Individual), for full sample | 1.954 ∗∗∗ | A4 |
| E1_rob | robustness | In Ad Creation Task, Human-AI versus Human-Human on Productivity (Individual), for full sample | 1.925∗∗∗ | A4 |
| E4_main | main | In Ad Creation Task, Human-AI versus Human-Human on Text Quality (Human), for full sample | 0.327∗∗∗ | A4 |
| E4_rob | robustness | In Ad Creation Task, Human-AI versus Human-Human on Text Quality (Human), for full sample | 0.432∗∗∗ | A4 |
| E7_main | main | In Ad Creation Task, Human-AI versus Human-Human on Image Quality (Human), for full sample | -0.133∗∗∗ | A4 |
| E7_rob | robustness | In Ad Creation Task, Human-AI versus Human-Human on Image Quality (Human), for full sample | -0.165∗∗∗ | A4 |
| E13_main | main | In Ad Creation Task, Human-AI versus Human-Human on Output Diversity, for full sample | -0.094 ∗∗∗ | A5 |
| E22_main | main | In Ad Creation Task, Human-AI versus Human-Human on Task-Oriented Messages, for full sample | 0.090∗∗∗ | A8 |
| E24_main | main | In Ad Creation Task, Human-AI versus Human-Human on Interpersonal Messages, for full sample | -0.107∗∗∗ | A8 |
| E32_main | main | In Ad Creation Task, Human-AI versus Human-Human on Content Messages, for full sample | 0.048 ∗∗∗ | A8 |
| E33_main | main | In Ad Creation Task, Human-AI versus Human-Human on Process Messages, for full sample | 0.040∗∗∗ | A8 |
| E34_main | main | In Ad Creation Task, Human-AI versus Human-Human on Emotional Messages, for full sample | -0.044∗∗∗ | A8 |
| E35_main | main | In Ad Creation Task, Human-AI versus Human-Human on Social Messages, for full sample | -0.067∗∗∗ | A8 |
| E26_main | main | In Ad Creation Task, Human-AI versus Human-Human on Copy Edits, for full sample | -1032.406∗∗∗ | A9 |
| E28_main | main | In Ad Creation Task, Human-AI versus Human-Human on Delegation, for full sample | 0.083∗∗∗ | A9 |
| E23_main | main | In Ad Creation Task, Human-AI versus Human-Human on Task-Oriented Messages, for by Recognition | 0.061∗∗∗ | A10 |
| E29_main | main | In Ad Creation Task, Human-AI versus Human-Human on Delegation, for by Recognition | 0.056∗ | A10 |
| E5_main | main | In Ad Creation Task, Human-AI versus Human-Human on Text Quality (Human), for by Task-Oriented communication | 0.746∗∗∗ | A11 |
| E6_main | main | In Ad Creation Task, Human-AI versus Human-Human on Text Quality (Human), for by Interpersonal communication | -0.685∗∗∗ | A11 |
| E8_main | main | In Ad Creation Task, Human-AI versus Human-Human on Image Quality (Human), for by Task-Oriented communication | 0.506∗∗ | A11 |
| E9_main | main | In Ad Creation Task, Human-AI versus Human-Human on Image Quality (Human), for by Interpersonal communication | -0.581∗∗∗ | A11 |
| E11_main | main | In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (Human), for by Task-Oriented communication | 0.584∗∗∗ | A11 |
| E12_main | main | In Ad Creation Task, Human-AI versus Human-Human on Click Likelihood (Human), for by Interpersonal communication | -0.599∗∗∗ | A11 |
