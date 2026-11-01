# The abstract's claims — Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance (23362b2f0f92)

Two calls run 2026-11-01 08:44 with gemini-3.1-pro-preview, prompt version de773e57b5; 14,863 input and 6,149 output tokens, about $0.10. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–6 (10,803 characters, ending at heading: 2 Theory), 53 sentences.

12 sentences, 8 results: 4 with a number, 4 without (1 given one by the introduction); 8 restated in the introduction. Against the record: 0 exact, 2 consistent, 4 partial, 2 none; 10/15 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We examined the mechanisms underlying productivity and performance gains from AI agents using a large-scale experiment on Pairit, a platform we developed to study human-AI collaboration. |  |  |  |  |  |  |
| A2 | method | We randomly assigned 2,234 participants to human-human and human-AI teams that produced 11,024 ads for a think tank. | 2,234, 11,024 |  |  |  |  |  |
| A3 | method | We evaluated the ads using independent human ratings and a field experiment onXwhich garnered ∼5M impressions. | ∼5M |  |  |  |  |  |
| A4 | result | We found human-AI teams produced 50% more ads per worker and higher text quality, while human-human teams produced higher image quality, suggesting ajagged frontierof AI agent capability. | 50% | I34 (p. 4): “We found evidence of all three effects in our agentic setting: human-AI teams produced 50% more ads per worker, higher-quality text, and more homogeneous outputs, while human-human teams produced higher-quality images.” | E1_1, E3_1, E4_1 | partial | 50% (abstract): exact in E1_1.text_quote; 50% (I34): exact in E1_1.text_quote; three (I34): not printed | the 50% is a relative change computed from the estimated count difference (1.954) and an unrecorded baseline mean |
| A5 | result | Human-AI teams also produced more homogeneous outputs (ordiversity collapse) as their ads were more self-similar. |  | I34 (p. 4): “We found evidence of all three effects in our agentic setting: human-AI teams produced 50% more ads per worker, higher-quality text, and more homogeneous outputs, while human-human teams produced higher-quality images.” | E6_1 | consistent | 50% (I34): not printed; three (I34): not printed |  |
| A6 | result | The field experiment revealed higher text quality (produced by human-AI teams) improved click-through rates and view-through duration, while higher image quality (produced by human-human teams) improved cost-per-click rates. |  | I35 (p. 4): “Field tests revealed that higher image quality (from human-human teams) improved cost-per-click while higher text quality (from human-AI teams) improved click-through rates and view-through rates, with these offsetting quality effects explaining similar overall field experiment ad performance across team types.” |  | none |  | the record lacks the estimates for the effect of text quality and image quality on ad performance outcomes (CTR, VTD, CPC) (note: The abstract mentions 'view-through duration' while the introduction (I35) refers to 'view-through rates'.) |
| A7 | result | We found three mechanisms explained these effects. | three | I36 (p. 4): “Most importantly, we found that specific teamwork dynamics—task-orientation,delegation, 4” I37 (p. 5): “andAI recognition—moderate these effects.” |  | none | three (abstract): not printed; 4 (I36): not printed | "three" is a qualitative count of mechanisms, not a statistical estimate |
| A8 | result | First, human-AI collaboration was significantly moretask-oriented, with 25% more task-oriented messages and 18% fewer interpersonal messages. | 25%, 18% | I40 (p. 5): “Furthermore, human-AI teams sent 25% morecontent-andprocess-oriented messages, especially messages containing suggestions, instructions, prioritization, and planning.” I41 (p. 5): “Conversely, human-human teams sent 18% moresocialandemotionalmessages, including messages that expressed rapport building, self-assessment, and concern.” | E12_1, E13_1 | partial | 25% (abstract): exact in E12_1.text_quote; 18% (abstract): exact in E12_1.text_quote; 25% (I40): exact in E12_1.text_quote; 18% (I41): exact in E12_1.text_quote | the percentages (25%, 18%) are relative changes computed from the estimated fractions (0.090, -0.107) and unrecorded baseline means ⚑ every stated number printed, but not called exact (note: The abstract states human-AI teams had '18% fewer interpersonal messages', whereas the introduction (I41) states human-human teams sent '18% more social and emotional messages'.) |
| A9 | result | Second, human-AI collaboration displayed moredelegation, as participants delegated 17% more work to AI agents than to human partners and performed 62% fewer direct text edits when working with AI. | 17%, 62% | I43 (p. 5): “We also tracked work process changes: human-AI teams made 62% fewer direct edits to the copy and delegated 17% more work to their AI partners.” | E14_1, E15_1 | partial | 17% (abstract): exact in E15_1.text_quote; 62% (abstract): exact in E14_1.text_quote; 62% (I43): exact in E14_1.text_quote; 17% (I43): exact in E15_1.text_quote | the percentages (17%, 62%) are relative changes computed from the estimated fraction (0.083) and count (-1032.406) and unrecorded baseline means ⚑ every stated number printed, but not called exact |
| A10 | result | Third, recognitionthat the collaborator was an AI moderated these effects as participants who correctly identified they were working with AI were more task-oriented and more likely to delegate work. |  | I45 (p. 5): “To support the idea that AI reshapes teamwork, we found that participants who correctly recognized that they were working with AI were more task-oriented and more likely to delegate work to their AI partners, teamwork processes associated with higher performance.” | E30_1, E33_1 | consistent |  |  |
| A11 | result | These mechanisms, in turn, explained performance as task-oriented communication improved ad quality, specifically when working with AI, while interpersonal communication reduced ad quality; delegation improved text quality but had no effect on image quality (consistent with the jagged frontier) and was positively associated with diversity collapse, creating homogeneous outputs of higher average quality. |  | I42 (p. 5): “Task-orientation, when working with AI, was then associated with higher text quality, image quality and likelihood of clicking, while interpersonal communication was associated with lower text quality, image quality and likelihood of clicking.” I44 (p. 5): “Higher delegation was then associated with improved text quality but not image quality, and with reduced output diversity.” | E35_1, E36_1, E40_1, E41_1 | partial |  | the record lacks the estimates for the effect of delegation on text quality, image quality, and output diversity |
| A12 | implication | The results suggest AI agents drive changes in productivity, performance, and output diversity by reshaping teamwork. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “We found human-AI teams produced 50% more ads per worker and higher text quality, while human-human teams produced higher image quality, suggesting ajagged frontierof AI agent capability.” — the 50% is a relative change computed from the estimated count difference (1.954) and an unrecorded baseline mean
- **A6** (none): “The field experiment revealed higher text quality (produced by human-AI teams) improved click-through rates and view-through duration, while higher image quality (produced by human-human teams) improved cost-per-click rates.” — the record lacks the estimates for the effect of text quality and image quality on ad performance outcomes (CTR, VTD, CPC)
- **A7** (none): “We found three mechanisms explained these effects.” — "three" is a qualitative count of mechanisms, not a statistical estimate
- **A8** (partial): “First, human-AI collaboration was significantly moretask-oriented, with 25% more task-oriented messages and 18% fewer interpersonal messages.” — the percentages (25%, 18%) are relative changes computed from the estimated fractions (0.090, -0.107) and unrecorded baseline means
- **A9** (partial): “Second, human-AI collaboration displayed moredelegation, as participants delegated 17% more work to AI agents than to human partners and performed 62% fewer direct text edits when working with AI.” — the percentages (17%, 62%) are relative changes computed from the estimated fraction (0.083) and count (-1032.406) and unrecorded baseline means
- **A11** (partial): “These mechanisms, in turn, explained performance as task-oriented communication improved ad quality, specifically when working with AI, while interpersonal communication reduced ad quality; delegation improved text quality but had no effect on image quality (consistent with the jagged frontier) and was positively associated with diversity collapse, creating homogeneous outputs of higher average quality.” — the record lacks the estimates for the effect of delegation on text quality, image quality, and output diversity

## Main estimates no claim rests on

- E2_1: In Ad creation task, Human-AI versus Human-Human on Team productivity, for full sample. — -1.847*** (Table B, col Team, row Human-AI)
- E5_1: In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for full sample. — -0.013 (Table 2, col Click, row Human-AI)
- E7_1: In Ad creation task, Human-AI versus Human-Human on Cost-per-click (CPC), for full sample. — 0.122 (Table 3, col CPC ($), row Human-AI)
- E8_1: In Ad creation task, Human-AI versus Human-Human on Click-through rate (CTR), for full sample. — -0.000 (Table 3, col CTR (%), row Human-AI)
- E9_1: In Ad creation task, Human-AI versus Human-Human on View-through duration (VTD), for full sample. — 0.002 (Table 3, col VTD (log-sec), row Human-AI)
- E10_1: In Ad creation task, Human-AI versus Human-Human on View-through rate (VTR), for full sample. — 0.001 (Table I, col VTR (first), row Human-AI)
- E11_1: In Ad creation task, Human-AI versus Human-Human on Message count, for full sample. — 12.580*** (Table 4, col Count, row Human-AI)
- E16_1: In Ad creation task, Human-AI versus Human-Human on Image edits, for full sample. — 6.592*** (Table C, col Image Edits, row Human-AI)
- E17_1: In Ad creation task, Human-AI versus Human-Human on AI images generated, for full sample. — 0.328 (Table C, col AI Images, row Human-AI)
- E18_1: In Ad creation task, Human-AI versus Human-Human on Content messages, for full sample. — 0.048*** (Table D, col Content, row Human-AI)
- E19_1: In Ad creation task, Human-AI versus Human-Human on Process messages, for full sample. — 0.040*** (Table D, col Process, row Human-AI)
- E20_1: In Ad creation task, Human-AI versus Human-Human on Emotional messages, for full sample. — -0.044*** (Table D, col Emotional, row Human-AI)
- E21_1: In Ad creation task, Human-AI versus Human-Human on Social messages, for full sample. — -0.067*** (Table D, col Social, row Human-AI)
- E22_1: In Ad creation task, Human-AI versus Human-Human on Feedback messages, for full sample. — 0.022*** (Table D, col Feedback, row Human-AI)
- E23_1: In Ad creation task, Human-AI versus Human-Human on Headline completion, for full sample. — 0.150*** (Table E, col Headline, row Human-AI)
- E24_1: In Ad creation task, Human-AI versus Human-Human on Primary text completion, for full sample. — 0.169*** (Table E, col Primary Text, row Human-AI)
- E25_1: In Ad creation task, Human-AI versus Human-Human on Description completion, for full sample. — 0.161*** (Table E, col Description, row Human-AI)
- E26_1: In Ad creation task, Human-AI versus Human-Human on Text quality (AI rating), for full sample. — 0.128*** (Table H, col Text (first), row Human-AI)
- E27_1: In Ad creation task, Human-AI versus Human-Human on Image quality (AI rating), for full sample. — 0.120*** (Table H, col Image (first), row Human-AI)
- E28_1: In Ad creation task, Human-AI versus Human-Human on Click likelihood (AI rating), for full sample. — -0.011 (Table H, col Click (first), row Human-AI)
- E29_1: In Ad creation task, Human-AI versus Human-Human on Message count, for Recognition. — 11.453*** (Table 5, col Count, row Human-AI×Recognition)
- E31_1: In Ad creation task, Human-AI versus Human-Human on Interpersonal communication, for Recognition. — -0.059** (Table 5, col Interpersonal, row Human-AI×Recognition)
- E32_1: In Ad creation task, Human-AI versus Human-Human on Copy edits, for Recognition. — 150.632* (Table 5, col Copy Edits, row Human-AI×Recognition)
- E34_1: In Ad creation task, Human-AI versus Human-Human on Individual productivity, for Task-Oriented communication. — 4.693*** (Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI)
- E37_1: In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Task-Oriented communication. — 0.584*** (Table 6, panel Panel A: Communication, col Click, row Task-Oriented×H-AI)
- E38_1: In Ad creation task, Human-AI versus Human-Human on Output diversity, for Task-Oriented communication. — -0.035 (Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI)
- E39_1: In Ad creation task, Human-AI versus Human-Human on Individual productivity, for Interpersonal communication. — -4.799*** (Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI)
- E42_1: In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Interpersonal communication. — -0.599*** (Table 6, panel Panel A: Communication, col Click, row Interpersonal×H-AI)
- E43_1: In Ad creation task, Human-AI versus Human-Human on Output diversity, for Interpersonal communication. — 0.030 (Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI)
- E44_1: In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Human Copy Edits. — -0.032 (Table G, col Text, row # Human Copy Edits×(H-AI))
- E45_1: In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Human Copy Edits. — -0.001 (Table G, col Image, row # Human Copy Edits×(H-AI))
- E46_1: In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Human Copy Edits. — -0.019 (Table G, col Click, row # Human Copy Edits×(H-AI))
- E47_1: In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Human Image Edits. — 2.255* (Table G, col Text, row # Human Image Edits×(H-AI))
- E48_1: In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Human Image Edits. — 2.072* (Table G, col Image, row # Human Image Edits×(H-AI))
- E49_1: In Ad creation task, Human-AI versus Human-Human on Click likelihood (Human rating), for Human Image Edits. — 1.832* (Table G, col Click, row # Human Image Edits×(H-AI))
- E50_1: In Ad creation task, Human-AI versus Human-Human on Text quality (AI rating), for Human Copy Edits. — -0.038* (Table H, col Text, row # Human Copy Edits×(H-AI))
- E51_1: In Ad creation task, Human-AI versus Human-Human on Image quality (AI rating), for Human Copy Edits. — 0.004 (Table H, col Image, row # Human Copy Edits×(H-AI))
- E52_1: In Ad creation task, Human-AI versus Human-Human on Click likelihood (AI rating), for Human Copy Edits. — -0.061*** (Table H, col Click, row # Human Copy Edits×(H-AI))
- E53_1: In Ad creation task, Human-AI versus Human-Human on Text quality (AI rating), for Human Image Edits. — 0.342 (Table H, col Text, row # Human Image Edits×(H-AI))
- E54_1: In Ad creation task, Human-AI versus Human-Human on Image quality (AI rating), for Human Image Edits. — 2.381*** (Table H, col Image, row # Human Image Edits×(H-AI))
- E55_1: In Ad creation task, Human-AI versus Human-Human on Click likelihood (AI rating), for Human Image Edits. — 0.999* (Table H, col Click, row # Human Image Edits×(H-AI))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_1 | main | In Ad creation task, Human-AI versus Human-Human on Individual productivity, for full sample. | 1.954*** | A4 |
| E3_1 | main | In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for full sample. | 0.327*** | A4 |
| E4_1 | main | In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for full sample. | -0.133*** | A4 |
| E6_1 | main | In Ad creation task, Human-AI versus Human-Human on Output diversity, for full sample. | -0.094*** | A5 |
| E12_1 | main | In Ad creation task, Human-AI versus Human-Human on Task-oriented communication, for full sample. | 0.090*** | A8 |
| E13_1 | main | In Ad creation task, Human-AI versus Human-Human on Interpersonal communication, for full sample. | -0.107*** | A8 |
| E14_1 | main | In Ad creation task, Human-AI versus Human-Human on Copy edits, for full sample. | -1032.406*** | A9 |
| E15_1 | main | In Ad creation task, Human-AI versus Human-Human on Delegation, for full sample. | 0.083*** | A9 |
| E30_1 | main | In Ad creation task, Human-AI versus Human-Human on Task-oriented communication, for Recognition. | 0.061*** | A10 |
| E33_1 | main | In Ad creation task, Human-AI versus Human-Human on Delegation, for Recognition. | 0.056* | A10 |
| E35_1 | main | In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Task-Oriented communication. | 0.746*** | A11 |
| E36_1 | main | In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Task-Oriented communication. | 0.506** | A11 |
| E40_1 | main | In Ad creation task, Human-AI versus Human-Human on Text quality (Human rating), for Interpersonal communication. | -0.685*** | A11 |
| E41_1 | main | In Ad creation task, Human-AI versus Human-Human on Image quality (Human rating), for Interpersonal communication. | -0.581*** | A11 |
