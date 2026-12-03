# The abstract's claims — From Planning to Revision: How AI Writing Support at Different Stages Alters Ownership (nd5ceb8bcbbf)

Two calls run 2026-12-03 16:01 with gemini-3.1-pro-preview, prompt version de773e57b5; 13,300 input and 10,081 output tokens, about $0.15. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (6,697 characters, ending at heading: 2 Related Work), 36 sentences.

8 sentences, 4 results: 0 with a number, 4 without (1 given one by the introduction); 4 restated in the introduction. Against the record: 0 exact, 0 consistent, 4 partial, 0 none; 3/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Although AI assistance can improve writing quality, it can also decrease feelings of ownership. |  |  |  |  |  |  |
| A2 | background | Ownership in writing has important implications for attribution, rights, norms, and cognitive engagement, and designers of AI support systems may want to consider how system features may impact ownership. |  |  |  |  |  |  |
| A3 | background | We investigate how the stage at which AI support for writing is provided (planning, drafting, or revising) changes ownership. |  |  |  |  |  |  |
| A4 | result | In a study of short essay writing (between subjects, n = 253) we find that while any AI assistance decreased ownership, planning support only minimally decreased ownership, while drafting support saw the largest decrease. |  | I25 (p. 2): “We find that ownership is highest with no AI support, lower for planning support, lower again for revision support, and lowest for AI-generated draft.” | E28_main, E29_main, E30_main | partial |  | The direction and relative magnitude of ownership decreases are supported by the estimates, but the stated total sample size (n = 253) is not printed in the estimates. (note: The sample size '253' is not extracted as a quantity since the prompt instructs to exclude sample sizes for result sentences.) |
| A5 | result | This variation maps onto the amount of text and ideas contributed by AI, where more text and ideas from AI decreased ownership. |  | I26 (p. 2): “Participants’ ownership feelings map cleanly on their perception of AI attribution, where higher attribution of text and ideas to the AI results in decreased feelings of ownership.” | E28_main, E29_main, E30_main, E34_main, E35_main, E36_main, E40_main, E41_main, E42_main | partial |  | The record provides condition means that exhibit this pattern, but it lacks a direct estimate of the mapping or correlation between feelings of ownership and the amount of text and ideas contributed by AI. |
| A6 | result | Notably, an AI-generated draft based on participants’ own outline resulted in significantly more AI-contributed ideas than AI support for planning. |  | I28 (p. 2): “Notably, even though the AI-generated draft is based on participants’ own outline, and participants edited the AI draft more than in the other conditions, this still resulted in the highest amount of ideas attributed to the AI (27% for ai draft , compared to 16% for ai revision and 11% for ai plan ), contrary to our expectations that the AI draft would contribute much text but fewer ideas.” | E34_main, E35_main, E36_main | partial | 27% (I28): rounded in E35_main.mean_treat; 16% (I28): rounded in E34_main.quote; 11% (I28): rounded in E34_main.mean_treat | The introduction states the percentages rounded to 27%, 16%, and 11%, whereas the record prints 26.9, 16.1, and 11.4. Moreover, the direct comparison of ideas attributed to AI between the ai-draft and ai-plan arms is not estimated as such. ⚑ every stated number printed, but not called exact |
| A7 | result | At the same time, more AI contributions improved essay quality. |  | I31 (p. 2): “We find that essay quality is negatively correlated with ownership, with the highest essay quality for ai draft and lowest for no ai .” | E28_main, E29_main, E30_main, E46_main, E47_main, E48_main | partial |  | The record shows that ai-draft has the highest essay quality and lowest ownership via group means, but the negative correlation between essay quality and ownership is a computed quantity not estimated as such. |
| A8 | implication | We propose that writers, educators, and designers consider writing stage when introducing AI assistance. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “In a study of short essay writing (between subjects, n = 253) we find that while any AI assistance decreased ownership, planning support only minimally decreased ownership, while drafting support saw the largest decrease.” — The direction and relative magnitude of ownership decreases are supported by the estimates, but the stated total sample size (n = 253) is not printed in the estimates.
- **A5** (partial): “This variation maps onto the amount of text and ideas contributed by AI, where more text and ideas from AI decreased ownership.” — The record provides condition means that exhibit this pattern, but it lacks a direct estimate of the mapping or correlation between feelings of ownership and the amount of text and ideas contributed by AI.
- **A6** (partial): “Notably, an AI-generated draft based on participants’ own outline resulted in significantly more AI-contributed ideas than AI support for planning.” — The introduction states the percentages rounded to 27%, 16%, and 11%, whereas the record prints 26.9, 16.1, and 11.4. Moreover, the direct comparison of ideas attributed to AI between the ai-draft and ai-plan arms is not estimated as such.
- **A7** (partial): “At the same time, more AI contributions improved essay quality.” — The record shows that ai-draft has the highest essay quality and lowest ownership via group means, but the negative correlation between essay quality and ownership is a computed quantity not estimated as such.

## Main estimates no claim rests on

- E1_main: In T1, ai-plan versus no-ai on Word count, for full sample. — None (Table 1, col ai-plan, row Word count)
- E2_main: In T1, ai-draft versus no-ai on Word count, for full sample. — None (Table 1, col ai-draft, row Word count)
- E3_main: In T1, ai-revision versus no-ai on Word count, for full sample. — None (Table 1, col ai-revision, row Word count)
- E4_main: In T1, ai-plan versus no-ai on Keystrokes, for full sample. — None (Table 1, col ai-plan, row Keystrokes)
- E5_main: In T1, ai-draft versus no-ai on Keystrokes, for full sample. — None (Table 1, col ai-draft, row Keystrokes)
- E6_main: In T1, ai-revision versus no-ai on Keystrokes, for full sample. — None (Table 1, col ai-revision, row Keystrokes)
- E7_main: In T1, ai-plan versus no-ai on Time on task, for full sample. — None (Table 1, col ai-plan, row Time (mins))
- E8_main: In T1, ai-draft versus no-ai on Time on task, for full sample. — None (Table 1, col ai-draft, row Time (mins))
- E9_main: In T1, ai-revision versus no-ai on Time on task, for full sample. — None (Table 1, col ai-revision, row Time (mins))
- E10_main: In T1, ai-plan versus no-ai on Backspace %, for full sample. — None (Table 1, col ai-plan, row Backspace %)
- E11_main: In T1, ai-draft versus no-ai on Backspace %, for full sample. — None (Table 1, col ai-draft, row Backspace %)
- E12_main: In T1, ai-revision versus no-ai on Backspace %, for full sample. — None (Table 1, col ai-revision, row Backspace %)
- E13_main: In T1, ai-plan versus no-ai on Paste events, for full sample. — None (Table 1, col ai-plan, row Paste events)
- E14_main: In T1, ai-draft versus no-ai on Paste events, for full sample. — None (Table 1, col ai-draft, row Paste events)
- E15_main: In T1, ai-revision versus no-ai on Paste events, for full sample. — None (Table 1, col ai-revision, row Paste events)
- E16_main: In T1, ai-plan versus no-ai on Outline to Draft 5-gram retention, for full sample. — None (Table 2, panel Outline →Draft, col ai-plan, row 5-gram)
- E17_main: In T1, ai-draft versus no-ai on Outline to Draft 5-gram retention, for full sample. — None (Table 2, panel Outline →Draft, col ai-draft, row 5-gram)
- E18_main: In T1, ai-revision versus no-ai on Outline to Draft 5-gram retention, for full sample. — None (Table 2, panel Outline →Draft, col ai-revision, row 5-gram)
- E19_main: In T1, ai-plan versus no-ai on Outline to Draft 3-gram retention, for full sample. — None (Table 2, panel Outline →Draft, col ai-plan, row 3-gram)
- E20_main: In T1, ai-draft versus no-ai on Outline to Draft 3-gram retention, for full sample. — None (Table 2, panel Outline →Draft, col ai-draft, row 3-gram)
- E21_main: In T1, ai-revision versus no-ai on Outline to Draft 3-gram retention, for full sample. — None (Table 2, panel Outline →Draft, col ai-revision, row 3-gram)
- E22_main: In T1, ai-plan versus no-ai on Draft to Final 5-gram retention, for full sample. — None (Table 2, panel Draft →Final, col ai-plan, row 5-gram)
- E23_main: In T1, ai-draft versus no-ai on Draft to Final 5-gram retention, for full sample. — None (Table 2, panel Draft →Final, col ai-draft, row 5-gram)
- E24_main: In T1, ai-revision versus no-ai on Draft to Final 5-gram retention, for full sample. — None (Table 2, panel Draft →Final, col ai-revision, row 5-gram)
- E25_main: In T1, ai-plan versus no-ai on Draft to Final 3-gram retention, for full sample. — None (Table 2, panel Draft →Final, col ai-plan, row 3-gram)
- E26_main: In T1, ai-draft versus no-ai on Draft to Final 3-gram retention, for full sample. — None (Table 2, panel Draft →Final, col ai-draft, row 3-gram)
- E27_main: In T1, ai-revision versus no-ai on Draft to Final 3-gram retention, for full sample. — None (Table 2, panel Draft →Final, col ai-revision, row 3-gram)
- E31_main: In T1, AI average versus no-ai on Ownership, for full sample. — +1.36 (text)
- E32_main: In T1, ai-draft versus Interactive AI average on Ownership, for full sample. — -1.65 (text)
- E33_main: In T1, ai-plan versus ai-revision on Ownership, for full sample. — +0.73 (text)
- E37_main: In T1, AI average versus no-ai on Attribution to AI for ideas, for full sample. — +15.8% (text)
- E38_main: In T1, ai-draft versus Interactive AI average on Attribution to AI for ideas, for full sample. — +13.2% (text)
- E43_main: In T1, AI average versus no-ai on Attribution to AI for text, for full sample. — +26.2% (text)
- E44_main: In T1, ai-draft versus Interactive AI average on Attribution to AI for text, for full sample. — +39.9% (text)
- E45_main: In T1, ai-plan versus ai-revision on Attribution to AI for text, for full sample. — -14.7% (text)
- E49_main: In T1, AI average versus no-ai on Essay Quality, for full sample. — +0.62 (text)
- E50_main: In T1, ai-draft versus Interactive AI average on Essay Quality, for full sample. — +1.45 (text)
- E52_main: In T1, ai-plan versus no-ai on Ownership, for active tool users. — None (Table 8, panel RQ1: Ownership (1–7 scale), col ai-plan (n=43), row Adjusted Mean)
- E53_main: In T1, ai-draft versus no-ai on Ownership, for active tool users. — None (Table 8, panel RQ1: Ownership (1–7 scale), col ai-draft (n=66), row Adjusted Mean)
- E54_main: In T1, ai-revision versus no-ai on Ownership, for active tool users. — None (Table 8, panel RQ1: Ownership (1–7 scale), col ai-revision (n=51), row Adjusted Mean)
- E57_main: In T1, ai-plan versus ai-revision on Ownership, for active tool users. — +0.76 (text)
- E58_main: In T1, ai-plan versus no-ai on Attribution to AI for ideas, for active tool users. — None (Table 8, panel RQ2: Ideas attributed to AI (%), col ai-plan (n=43), row Adjusted Mean)
- E59_main: In T1, ai-draft versus no-ai on Attribution to AI for ideas, for active tool users. — None (Table 8, panel RQ2: Ideas attributed to AI (%), col ai-draft (n=66), row Adjusted Mean)
- E60_main: In T1, ai-revision versus no-ai on Attribution to AI for ideas, for active tool users. — None (Table 8, panel RQ2: Ideas attributed to AI (%), col ai-revision (n=51), row Adjusted Mean)
- E64_main: In T1, ai-plan versus no-ai on Attribution to AI for text, for active tool users. — None (Table 8, panel RQ2: Text attributed to AI (%), col ai-plan (n=43), row Adjusted Mean)
- E65_main: In T1, ai-draft versus no-ai on Attribution to AI for text, for active tool users. — None (Table 8, panel RQ2: Text attributed to AI (%), col ai-draft (n=66), row Adjusted Mean)
- E66_main: In T1, ai-revision versus no-ai on Attribution to AI for text, for active tool users. — None (Table 8, panel RQ2: Text attributed to AI (%), col ai-revision (n=51), row Adjusted Mean)
- E70_main: In T1, ai-plan versus no-ai on Essay Quality, for active tool users. — None (Table 8, panel RQ3: Essay Quality (0–9 scale), col ai-plan (n=43), row Adjusted Mean)
- E71_main: In T1, ai-draft versus no-ai on Essay Quality, for active tool users. — None (Table 8, panel RQ3: Essay Quality (0–9 scale), col ai-draft (n=66), row Adjusted Mean)
- E72_main: In T1, ai-revision versus no-ai on Essay Quality, for active tool users. — None (Table 8, panel RQ3: Essay Quality (0–9 scale), col ai-revision (n=51), row Adjusted Mean)
- E82_main: In T1, ai-plan versus no-ai on Self-reported effort, for full sample. — None (text)
- E83_main: In T1, ai-draft versus no-ai on Self-reported effort, for full sample. — None (text)
- E84_main: In T1, ai-revision versus no-ai on Self-reported effort, for full sample. — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E28_main | main | In T1, ai-plan versus no-ai on Ownership, for full sample. |  | A4, A5, A7 |
| E29_main | main | In T1, ai-draft versus no-ai on Ownership, for full sample. |  | A4, A5, A7 |
| E30_main | main | In T1, ai-revision versus no-ai on Ownership, for full sample. |  | A4, A5, A7 |
| E34_main | main | In T1, ai-plan versus no-ai on Attribution to AI for ideas, for full sample. |  | A5, A6 |
| E35_main | main | In T1, ai-draft versus no-ai on Attribution to AI for ideas, for full sample. |  | A5, A6 |
| E36_main | main | In T1, ai-revision versus no-ai on Attribution to AI for ideas, for full sample. |  | A5, A6 |
| E40_main | main | In T1, ai-plan versus no-ai on Attribution to AI for text, for full sample. |  | A5 |
| E41_main | main | In T1, ai-draft versus no-ai on Attribution to AI for text, for full sample. |  | A5 |
| E42_main | main | In T1, ai-revision versus no-ai on Attribution to AI for text, for full sample. |  | A5 |
| E46_main | main | In T1, ai-plan versus no-ai on Essay Quality, for full sample. |  | A7 |
| E47_main | main | In T1, ai-draft versus no-ai on Essay Quality, for full sample. |  | A7 |
| E48_main | main | In T1, ai-revision versus no-ai on Essay Quality, for full sample. |  | A7 |
