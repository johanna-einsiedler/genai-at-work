# The abstract's claims — PromptHive: Demonstrating Collaborative, Human-Centered OER Creation with LLMs (nd526ab98c4b)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 3,522 input and 3,588 output tokens, about $0.05. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (4,515 characters, ending at heading: 3 Usage and Deployment), 25 sentences.

7 sentences, 3 results: 2 with a number, 1 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 1 exact, 0 consistent, 1 partial, 1 none; 3/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | PromptHive is an open-source platform that enables subject matter experts to guide LLM outputs, rapidly experiment, and collaboratively generate high-quality educational content—enhancing efficiency without replacing human expertise. |  |  |  |  |  |  |
| A2 | implication | This makes PromptHive a powerful tool for advancing scalable, high-quality content creation. |  |  |  |  |  |  |
| A3 | result | In validation experiments, PromptHive received an outstanding usability score of 89/100, significantly outperforming previous spreadsheet-based and graphical user interfaces. | 89/100 |  | est_E3, est_E4 | exact | 89 (abstract): exact in est_E3.mean_treat; 100 (abstract): exact in est_E3.quote | 89 for the usability score of PromptHive in est_E3 and est_E4 |
| A4 | result | It reduces cognitive load by 50% and cuts hint creation time from months to hours. | 50% |  | est_E1 | partial | 50% (abstract): exact in est_E1.effect_reported | The record contains the 50% reduction in cognitive load, but lacks an estimate for the reduction in hint creation time ⚑ every stated number printed, but not called exact |
| A5 | result | A learning gain study with 358 college students showed significant improvement from pre-test to post-test when using PromptHive-generated hints, with no statistically significant difference compared to human-authored hints. |  |  |  | none |  | The record lacks an estimate for learning gains because the paper prints no numbers for this outcome (note: 358 is a sample size and thus excluded from numbers.) |
| A6 | other | In this demo, we introduce PromptHive’s unique features, including the Prompt Scratchpad, which enables users to test and iterate on different prompts, and the Shared Prompt Library, which supports collaboration among subject matter experts. |  |  |  |  |  |  |
| A7 | other | Attendees will also participate in a hands-on activity to generate their own prompts and collaborate through a voting mechanism to identify and refine the most effective ones. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “It reduces cognitive load by 50% and cuts hint creation time from months to hours.” — The record contains the 50% reduction in cognitive load, but lacks an estimate for the reduction in hint creation time
- **A5** (none): “A learning gain study with 358 college students showed significant improvement from pre-test to post-test when using PromptHive-generated hints, with no statistically significant difference compared to human-authored hints.” — The record lacks an estimate for learning gains because the paper prints no numbers for this outcome

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E3 | main | In Usability and Cognitive Load Study, PromptHive authoring versus Spreadsheet-based tools on Usability score. |  | A3 |
| est_E4 | main | In Usability and Cognitive Load Study, PromptHive authoring versus Graphical interface-based tools on Usability score. |  | A3 |
| est_E1 | main | In Usability and Cognitive Load Study, PromptHive authoring versus Manual authoring on Cognitive load. | 50% | A4 |
