# The abstract's claims — Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance (23362b2f0f92)

Two calls run 2026-11-30 23:24 with gemini-3.1-pro-preview, prompt version de773e57b5; 22,537 input and 9,438 output tokens, about $0.16. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–6 (10,803 characters, ending at heading: 2 Theory), 53 sentences.

12 sentences, 8 results: 4 with a number, 4 without (1 given one by the introduction); 8 restated in the introduction. Against the record: 0 exact, 4 consistent, 4 partial, 0 none; 10/15 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We examined the mechanisms underlying productivity and performance gains from AI agents using a large-scale experiment on Pairit, a platform we developed to study human-AI collaboration. |  |  |  |  |  |  |
| A2 | method | We randomly assigned 2,234 participants to human-human and human-AI teams that produced 11,024 ads for a think tank. | 2,234, 11,024 |  |  |  |  |  |
| A3 | method | We evaluated the ads using independent human ratings and a field experiment onXwhich garnered ∼5M impressions. | ∼5M |  |  |  |  |  |
| A4 | result | We found human-AI teams produced 50% more ads per worker and higher text quality, while human-human teams produced higher image quality, suggesting ajagged frontierof AI agent capability. | 50% | I34 (p. 4): “We found evidence of all three effects in our agentic setting: human-AI teams produced 50% more ads per worker, higher-quality text, and more homogeneous outputs, while human-human teams produced higher-quality images.” | E2_main, E2_supporting, E3_main, E4_main | partial | 50% (abstract): exact in E2_main.text_quote; 50% (I34): exact in E2_main.text_quote; three (I34): not printed | The 50% figure for increased ads per worker is a computed relative change based on the effect and reference mean for individual productivity (e.g., 1.925/3.850), and is not printed directly in the estimates. |
| A5 | result | Human-AI teams also produced more homogeneous outputs (ordiversity collapse) as their ads were more self-similar. |  | I34 (p. 4): “We found evidence of all three effects in our agentic setting: human-AI teams produced 50% more ads per worker, higher-quality text, and more homogeneous outputs, while human-human teams produced higher-quality images.” | E6_main | consistent | 50% (I34): not printed; three (I34): not printed |  |
| A6 | result | The field experiment revealed higher text quality (produced by human-AI teams) improved click-through rates and view-through duration, while higher image quality (produced by human-human teams) improved cost-per-click rates. |  | I35 (p. 4): “Field tests revealed that higher image quality (from human-human teams) improved cost-per-click while higher text quality (from human-AI teams) improved click-through rates and view-through rates, with these offsetting quality effects explaining similar overall field experiment ad performance across team types.” | E65_1, E70_1, E71_1, E72_1 | consistent |  |  (note: The abstract mentions 'view-through duration' while the introduction (I35) refers to 'view-through rates'.) |
| A7 | result | We found three mechanisms explained these effects. | three | I36 (p. 4): “Most importantly, we found that specific teamwork dynamics—task-orientation,delegation, 4” I37 (p. 5): “andAI recognition—moderate these effects.” |  | partial | three (abstract): not printed; 4 (I36): not printed | The number 'three' counts the qualitative mechanisms identified in the study, rather than stating a quantitative statistical estimate. |
| A8 | result | First, human-AI collaboration was significantly moretask-oriented, with 25% more task-oriented messages and 18% fewer interpersonal messages. | 25%, 18% | I40 (p. 5): “Furthermore, human-AI teams sent 25% morecontent-andprocess-oriented messages, especially messages containing suggestions, instructions, prioritization, and planning.” I41 (p. 5): “Conversely, human-human teams sent 18% moresocialandemotionalmessages, including messages that expressed rapport building, self-assessment, and concern.” | E12_main, E13_main | partial | 25% (abstract): exact in E12_main.text_quote; 18% (abstract): exact in E13_main.text_quote; 25% (I40): exact in E12_main.text_quote; 18% (I41): exact in E13_main.text_quote | The percentages 25% and 18% are computed relative differences based on the estimated fractions and reference means for task-oriented and interpersonal messages (0.090/0.362 and -0.107/0.580 respectively), not printed directly as such in the estimates. ⚑ every stated number printed, but not called exact (note: The abstract states human-AI teams had '18% fewer interpersonal messages', whereas the introduction (I41) states human-human teams sent '18% more social and emotional messages'.) |
| A9 | result | Second, human-AI collaboration displayed moredelegation, as participants delegated 17% more work to AI agents than to human partners and performed 62% fewer direct text edits when working with AI. | 17%, 62% | I43 (p. 5): “We also tracked work process changes: human-AI teams made 62% fewer direct edits to the copy and delegated 17% more work to their AI partners.” | E19_main, E20_main | partial | 17% (abstract): exact in E20_main.text_quote; 62% (abstract): exact in E19_main.text_quote; 62% (I43): exact in E19_main.text_quote; 17% (I43): exact in E20_main.text_quote | The percentages 17% and 62% are computed relative changes based on the estimates and their reference means (0.083/0.478 for delegation and -1032.406/1676.458 for copy edits), and are not printed directly in the estimates. ⚑ every stated number printed, but not called exact |
| A10 | result | Third, recognitionthat the collaborator was an AI moderated these effects as participants who correctly identified they were working with AI were more task-oriented and more likely to delegate work. |  | I45 (p. 5): “To support the idea that AI reshapes teamwork, we found that participants who correctly recognized that they were working with AI were more task-oriented and more likely to delegate work to their AI partners, teamwork processes associated with higher performance.” | E32_main, E38_main | consistent |  |  |
| A11 | result | These mechanisms, in turn, explained performance as task-oriented communication improved ad quality, specifically when working with AI, while interpersonal communication reduced ad quality; delegation improved text quality but had no effect on image quality (consistent with the jagged frontier) and was positively associated with diversity collapse, creating homogeneous outputs of higher average quality. |  | I42 (p. 5): “Task-orientation, when working with AI, was then associated with higher text quality, image quality and likelihood of clicking, while interpersonal communication was associated with lower text quality, image quality and likelihood of clicking.” I44 (p. 5): “Higher delegation was then associated with improved text quality but not image quality, and with reduced output diversity.” | E42_1, E44_1, E46_1, E52_1, E54_1, E56_1, E60_1, E61_1, E63_1 | consistent |  |  |
| A12 | implication | The results suggest AI agents drive changes in productivity, performance, and output diversity by reshaping teamwork. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “We found human-AI teams produced 50% more ads per worker and higher text quality, while human-human teams produced higher image quality, suggesting ajagged frontierof AI agent capability.” — The 50% figure for increased ads per worker is a computed relative change based on the effect and reference mean for individual productivity (e.g., 1.925/3.850), and is not printed directly in the estimates.
- **A7** (partial): “We found three mechanisms explained these effects.” — The number 'three' counts the qualitative mechanisms identified in the study, rather than stating a quantitative statistical estimate.
- **A8** (partial): “First, human-AI collaboration was significantly moretask-oriented, with 25% more task-oriented messages and 18% fewer interpersonal messages.” — The percentages 25% and 18% are computed relative differences based on the estimated fractions and reference means for task-oriented and interpersonal messages (0.090/0.362 and -0.107/0.580 respectively), not printed directly as such in the estimates.
- **A9** (partial): “Second, human-AI collaboration displayed moredelegation, as participants delegated 17% more work to AI agents than to human partners and performed 62% fewer direct text edits when working with AI.” — The percentages 17% and 62% are computed relative changes based on the estimates and their reference means (0.083/0.478 for delegation and -1032.406/1676.458 for copy edits), and are not printed directly in the estimates.

## Main estimates no claim rests on

- E1_main: In Ad creation task, Human-AI versus Human-Human on Team submissions. — -1.847 *** (Table B, col Team, row Human-AI)
- E5_main: In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood. — -0.013 (Table 2, col Click, row Human-AI)
- E7_main: In Ad creation task, Human-AI versus Human-Human on Cost-per-click. — 0.122 (Table 3, col CPC ($), row Human-AI)
- E8_main: In Ad creation task, Human-AI versus Human-Human on Click-through rate. — -0.000 (Table 3, col CTR (%), row Human-AI)
- E9_main: In Ad creation task, Human-AI versus Human-Human on View-through duration. — 0.002 (Table 3, col VTD (log-sec), row Human-AI)
- E10_main: In Ad creation task, Human-AI versus Human-Human on View-through rate. — 0.001 (Table I, col VTR, row Human-AI)
- E11_main: In Ad creation task, Human-AI versus Human-Human on Message count. — 12.580 *** (Table 4, col Count, row Human-AI)
- E14_main: In Ad creation task, Human-AI versus Human-Human on Content messages. — 0.048 *** (Table D, col Content, row Human-AI)
- E15_main: In Ad creation task, Human-AI versus Human-Human on Process messages. — 0.040*** (Table D, col Process, row Human-AI)
- E16_main: In Ad creation task, Human-AI versus Human-Human on Emotional messages. — -0.044*** (Table D, col Emotional, row Human-AI)
- E17_main: In Ad creation task, Human-AI versus Human-Human on Social messages. — -0.067*** (Table D, col Social, row Human-AI)
- E18_main: In Ad creation task, Human-AI versus Human-Human on Feedback messages. — 0.022*** (Table D, col Feedback, row Human-AI)
- E21_main: In Ad creation task, Human-AI versus Human-Human on Image edits. — 6.592*** (Table C, col Image Edits, row Human-AI)
- E22_main: In Ad creation task, Human-AI versus Human-Human on AI image generations. — 0.328 (Table C, col AI Images, row Human-AI)
- E23_main: In Ad creation task, Human-AI versus Human-Human on Headline completion. — 0.150 *** (Table E, col Headline, row Human-AI)
- E24_main: In Ad creation task, Human-AI versus Human-Human on Primary text completion. — 0.169*** (Table E, col Primary Text, row Human-AI)
- E25_main: In Ad creation task, Human-AI versus Human-Human on Description completion. — 0.161*** (Table E, col Description, row Human-AI)
- E26_main: In Ad creation task, Human-AI versus Human-Human on AI rating of text quality. — 0.128 *** (Table H, col Text, row Human-AI)
- E27_main: In Ad creation task, Human-AI versus Human-Human on AI rating of image quality. — -0.011 (Table H, col Image, row Human-AI)
- E28_main: In Ad creation task, Human-AI versus Human-Human on AI rating of estimated click likelihood. — 0.071*** (Table H, col Click, row Human-AI)
- E29_main: In Ad creation task, Human-AI versus Human-Human on Message count, for Did not recognize partner. — 3.280 * (Table 5, col Count, row Human-AI)
- E30_main: In Ad creation task, Human-AI versus Human-Human on Message count, for Correctly recognized partner vs Did not recognize partner. — 11.453 *** (Table 5, col Count, row Human-AI×Recognition)
- E31_main: In Ad creation task, Human-AI versus Human-Human on Task-oriented messages, for Did not recognize partner. — 0.044** (Table 5, col Task-Oriented, row Human-AI)
- E33_main: In Ad creation task, Human-AI versus Human-Human on Interpersonal messages, for Did not recognize partner. — -0.066*** (Table 5, col Interpersonal, row Human-AI)
- E34_main: In Ad creation task, Human-AI versus Human-Human on Interpersonal messages, for Correctly recognized partner vs Did not recognize partner. — -0.059** (Table 5, col Interpersonal, row Human-AI×Recognition)
- E35_main: In Ad creation task, Human-AI versus Human-Human on Copy edits, for Did not recognize partner. — -1155.053*** (Table 5, col Copy Edits, row Human-AI)
- E36_main: In Ad creation task, Human-AI versus Human-Human on Copy edits, for Correctly recognized partner vs Did not recognize partner. — 150.632* (Table 5, col Copy Edits, row Human-AI×Recognition)
- E37_main: In Ad creation task, Human-AI versus Human-Human on Delegation, for Did not recognize partner. — 0.043* (Table 5, col Delegation, row Human-AI)
- E39_main: In Ad creation task, Human-Human on Individual submissions, for Higher vs lower task-oriented communication. — -4.187 *** (Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented)
- E40_main: In Ad creation task, Human-AI versus Human-Human on Individual submissions, for Higher vs lower task-oriented communication. — 4.693 *** (Table 6, panel Panel A: Communication, col Productivity, row Task-Oriented×H-AI)
- E41_1: In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower task-oriented communication. — -0.416∗ (Table 6, panel Panel A: Communication, col Text, row Task-Oriented)
- E43_1: In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower task-oriented communication. — -0.267∗ (Table 6, panel Panel A: Communication, col Image, row Task-Oriented)
- E45_1: In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower task-oriented communication. — -0.286∗ (Table 6, panel Panel A: Communication, col Click, row Task-Oriented)
- E47_1: In Ad creation task, Human-Human on Output diversity, for Higher vs lower task-oriented communication. — 0.011 (Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented)
- E48_1: In Ad creation task, Human-AI versus Human-Human on Output diversity, for Higher vs lower task-oriented communication. — -0.035 (Table 6, panel Panel A: Communication, col Output Diversity, row Task-Oriented×H-AI)
- E49_1: In Ad creation task, Human-Human on Individual submissions, for Higher vs lower interpersonal communication. — 4.247∗∗∗ (Table 6, panel Panel A: Communication, col Productivity, row Interpersonal)
- E50_1: In Ad creation task, Human-AI versus Human-Human on Individual submissions, for Higher vs lower interpersonal communication. — -4.799∗∗∗ (Table 6, panel Panel A: Communication, col Productivity, row Interpersonal×H-AI)
- E51_1: In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower interpersonal communication. — 0.269 (Table 6, panel Panel A: Communication, col Text, row Interpersonal)
- E53_1: In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower interpersonal communication. — 0.211 (Table 6, panel Panel A: Communication, col Image, row Interpersonal)
- E55_1: In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower interpersonal communication. — 0.194 (Table 6, panel Panel A: Communication, col Click, row Interpersonal)
- E57_1: In Ad creation task, Human-Human on Output diversity, for Higher vs lower interpersonal communication. — 0.014 (Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal)
- E58_1: In Ad creation task, Human-AI versus Human-Human on Output diversity, for Higher vs lower interpersonal communication. — 0.030 (Table 6, panel Panel A: Communication, col Output Diversity, row Interpersonal×H-AI)
- E59_1: In Ad creation task, Human-AI on Individual submissions, for Higher vs lower delegation. — -1.382∗ (Table 6, panel Panel B: Task Execution, col Productivity, row Delegation)
- E62_1: In Ad creation task, Human-AI on Human rating of estimated click likelihood, for Higher vs lower delegation. — 0.178∗∗ (Table 6, panel Panel B: Task Execution, col Click, row Delegation)
- E66_1: In Ad creation task, Human-Human on Click-through rate, for Higher vs lower image quality. — 0.002 (Table 3, col CTR (%), row Image)
- E67_1: In Ad creation task, Human-Human on View-through duration, for Higher vs lower image quality. — -0.002 (Table 3, col VTD (log-sec), row Image)
- E68_1: In Ad creation task, Human-Human on View-through rate, for Higher vs lower image quality. — -0.003 (Table I, col VTR, row Image)
- E69_1: In Ad creation task, Human-Human on Cost-per-click, for Higher vs lower text quality. — -0.149 (Table 3, col CPC ($), row Text)
- E73_1: In Ad creation task, Human-Human on Cost-per-click, for Higher vs lower estimated click likelihood. — 0.209 (Table 3, col CPC ($), row Click)
- E74_1: In Ad creation task, Human-Human on Click-through rate, for Higher vs lower estimated click likelihood. — -0.002 (Table 3, col CTR (%), row Click)
- E75_1: In Ad creation task, Human-Human on View-through duration, for Higher vs lower estimated click likelihood. — -0.008 (Table 3, col VTD (log-sec), row Click)
- E76_1: In Ad creation task, Human-Human on View-through rate, for Higher vs lower estimated click likelihood. — -0.000 (Table I, col VTR, row Click)
- E77_1: In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower human copy edits. — 0.140∗∗∗ (Table G, col Text, row # Human Copy Edits)
- E78_1: In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower human copy edits. — -0.032 (Table G, col Text, row # Human Copy Edits×(H-AI))
- E79_1: In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower human copy edits. — 0.042∗∗ (Table G, col Image, row # Human Copy Edits)
- E80_1: In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower human copy edits. — -0.001 (Table G, col Image, row # Human Copy Edits×(H-AI))
- E81_1: In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower human copy edits. — 0.080∗∗∗ (Table G, col Click, row # Human Copy Edits)
- E82_1: In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower human copy edits. — -0.019 (Table G, col Click, row # Human Copy Edits×(H-AI))
- E83_1: In Ad creation task, Human-Human on Human rating of text quality, for Higher vs lower human image edits. — -2.165 ∗ (Table G, col Text, row # Human Image Edits)
- E84_1: In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower human image edits. — 2.255 ∗ (Table G, col Text, row # Human Image Edits×(H-AI))
- E85_1: In Ad creation task, Human-Human on Human rating of image quality, for Higher vs lower human image edits. — -1.054 (Table G, col Image, row # Human Image Edits)
- E86_1: In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower human image edits. — 2.072∗ (Table G, col Image, row # Human Image Edits×(H-AI))
- E87_1: In Ad creation task, Human-Human on Human rating of estimated click likelihood, for Higher vs lower human image edits. — -0.664 (Table G, col Click, row # Human Image Edits)
- E88_1: In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower human image edits. — 1.832∗ (Table G, col Click, row # Human Image Edits×(H-AI))
- E89_1: In Ad creation task, Human-Human on AI rating of text quality, for Higher vs lower human copy edits. — -0.004 (Table H, col Text, row # Human Copy Edits)
- E90_1: In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, for Higher vs lower human copy edits. — -0.038 ∗ (Table H, col Text, row # Human Copy Edits×(H-AI))
- E91_1: In Ad creation task, Human-Human on AI rating of image quality, for Higher vs lower human copy edits. — -0.005 (Table H, col Image, row # Human Copy Edits)
- E92_1: In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, for Higher vs lower human copy edits. — 0.004 (Table H, col Image, row # Human Copy Edits×(H-AI))
- E93_1: In Ad creation task, Human-Human on AI rating of estimated click likelihood, for Higher vs lower human copy edits. — -0.025 ∗ (Table H, col Click, row # Human Copy Edits)
- E94_1: In Ad creation task, Human-AI versus Human-Human on AI rating of estimated click likelihood, for Higher vs lower human copy edits. — -0.061 ∗∗∗ (Table H, col Click, row # Human Copy Edits×(H-AI))
- E95_1: In Ad creation task, Human-Human on AI rating of text quality, for Higher vs lower human image edits. — -1.460 ∗∗ (Table H, col Text, row # Human Image Edits)
- E96_1: In Ad creation task, Human-AI versus Human-Human on AI rating of text quality, for Higher vs lower human image edits. — 0.342 (Table H, col Text, row # Human Image Edits×(H-AI))
- E97_1: In Ad creation task, Human-Human on AI rating of image quality, for Higher vs lower human image edits. — -1.909∗∗∗ (Table H, col Image, row # Human Image Edits)
- E98_1: In Ad creation task, Human-AI versus Human-Human on AI rating of image quality, for Higher vs lower human image edits. — 2.381 ∗∗∗ (Table H, col Image, row # Human Image Edits×(H-AI))
- E99_1: In Ad creation task, Human-Human on AI rating of estimated click likelihood, for Higher vs lower human image edits. — -1.259∗∗ (Table H, col Click, row # Human Image Edits)
- E100_1: In Ad creation task, Human-AI versus Human-Human on AI rating of estimated click likelihood, for Higher vs lower human image edits. — 0.999∗ (Table H, col Click, row # Human Image Edits×(H-AI))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E2_main | main | In Ad creation task, Human-AI versus Human-Human on Individual submissions. | 1.954 *** | A4 |
| E2_supporting | supporting | In Ad creation task, Human-AI versus Human-Human on Individual submissions. | 1.925*** | A4 |
| E3_main | main | In Ad creation task, Human-AI versus Human-Human on Human rating of text quality. | 0.327*** | A4 |
| E4_main | main | In Ad creation task, Human-AI versus Human-Human on Human rating of image quality. | -0.133*** | A4 |
| E6_main | main | In Ad creation task, Human-AI versus Human-Human on Output diversity. | -0.094 *** | A5 |
| E65_1 | main | In Ad creation task, Human-Human on Cost-per-click, for Higher vs lower image quality. | -0.290∗ | A6 |
| E70_1 | main | In Ad creation task, Human-Human on Click-through rate, for Higher vs lower text quality. | 0.007∗∗∗ | A6 |
| E71_1 | main | In Ad creation task, Human-Human on View-through duration, for Higher vs lower text quality. | 0.037† | A6 |
| E72_1 | main | In Ad creation task, Human-Human on View-through rate, for Higher vs lower text quality. | 0.002 | A6 |
| E12_main | main | In Ad creation task, Human-AI versus Human-Human on Task-oriented messages. | 0.090*** | A8 |
| E13_main | main | In Ad creation task, Human-AI versus Human-Human on Interpersonal messages. | -0.107*** | A8 |
| E19_main | main | In Ad creation task, Human-AI versus Human-Human on Copy edits. | -1032.406*** | A9 |
| E20_main | main | In Ad creation task, Human-AI versus Human-Human on Delegation. | 0.083*** | A9 |
| E32_main | main | In Ad creation task, Human-AI versus Human-Human on Task-oriented messages, for Correctly recognized partner vs Did not  | 0.061*** | A10 |
| E38_main | main | In Ad creation task, Human-AI versus Human-Human on Delegation, for Correctly recognized partner vs Did not recognize pa | 0.056* | A10 |
| E42_1 | main | In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower task-oriented comm | 0.746∗∗∗ | A11 |
| E44_1 | main | In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower task-oriented com | 0.506∗∗ | A11 |
| E46_1 | main | In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower task | 0.584∗∗∗ | A11 |
| E52_1 | main | In Ad creation task, Human-AI versus Human-Human on Human rating of text quality, for Higher vs lower interpersonal comm | -0.685∗∗∗ | A11 |
| E54_1 | main | In Ad creation task, Human-AI versus Human-Human on Human rating of image quality, for Higher vs lower interpersonal com | -0.581∗∗∗ | A11 |
| E56_1 | main | In Ad creation task, Human-AI versus Human-Human on Human rating of estimated click likelihood, for Higher vs lower inte | -0.599∗∗∗ | A11 |
| E60_1 | main | In Ad creation task, Human-AI on Human rating of text quality, for Higher vs lower delegation. | 0.302∗∗∗ | A11 |
| E61_1 | main | In Ad creation task, Human-AI on Human rating of image quality, for Higher vs lower delegation. | 0.132 | A11 |
| E63_1 | main | In Ad creation task, Human-AI on Output diversity, for Higher vs lower delegation. | -0.083∗∗∗ | A11 |
