# Split extraction, a trial — Who Needs What Explanation? How User Traits Affect Explanation Effectiveness in AI-Assisted Decision-Making (3357dbbc74ac)

Four passes run 2026-11-17 07:39 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 132,867 input and 101,485 output tokens, about $1.48. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Sentiment Analysis Task | Participants judge the sentiment of movie reviews, predicting whether the reviewer's rating is high or low over 20 rounds. | 400 U.S. workers from Prolific | p. 2 ✓ “In the frst experiment, we examined a standard sentiment analysis task [1, 40, 53]. We recruited 400 participants from Prolifc to judge the sentiment of movie reviews” |
| T2 | Geography Guessing Task | Participants guess the continent where a Google Street View photo was taken over 20 rounds. | 400 U.S. workers from Prolific | p. 2 ✓ “In our second experiment, we developed a geography-guessing task adapted from the popular game Geoguessr1 , in which participants guessed the continent where a photo was taken” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No AI (Control Group) | Participants received no AI assistance. | U.S. workers on Prolific | 100 | p. 4 ✓ “We rounded this number up and recruited 100 participants per group.” | p. 3 ✓ “Participants were randomly assigned to one of four conditions: • No AI (Control Group): Participants received no AI assistance.” |
| T1 | T1 |  |  | Unexplained AI | Participants received AI recommendations without explanations. | U.S. workers on Prolific | 100 | p. 4 ✓ “We rounded this number up and recruited 100 participants per group.” | p. 3 ✓ “• Unexplained AI: Participants received AI recommendations without explanations.” |
| C2 | T1 | yes | other_ai | Sparse Explanation | Participants received AI recommendations with sparse feature-based explanations. | U.S. workers on Prolific | 100 | p. 4 ✓ “We rounded this number up and recruited 100 participants per group.” | p. 3 ✓ “• Sparse Explanation: Participants received AI recommendations with sparse explanations.” |
| T2 | T1 |  |  | Dense Explanation | Participants received AI recommendations with dense feature-based explanations. | U.S. workers on Prolific | 100 | p. 4 ✓ “We rounded this number up and recruited 100 participants per group.” | p. 3 ✓ “• Dense Explanation: Participants received AI recommendations with dense explanations.” |
| C3 | T2 | yes | no_ai_concurrent | No AI (Control Group) | Participants received no AI assistance. | U.S. workers on Prolific | 100 | p. 8 ✓ “with 100 participants assigned to each of the four groups.” | p. 7 ✓ “Participants were randomly assigned to one of four conditions: • No AI (Control Group): Participants received no AI assistance.” |
| C4 | T2 | yes | other_ai | Unexplained AI | Participants received AI recommendations without explanations. | U.S. workers on Prolific | 100 | p. 8 ✓ “with 100 participants assigned to each of the four groups.” | p. 7 ✓ “• Unexplained AI: Participants received AI recommendations without explanations.” |
| T3 | T2 |  |  | Text-Based Explanation | Participants received AI recommendations with text-based explanations. | U.S. workers on Prolific | 100 | p. 8 ✓ “with 100 participants assigned to each of the four groups.” | p. 7 ✓ “• Text-Based Explanation: Participants received AI recommendations with text-based explanations.” |
| C5 | T2 | yes | other_ai | Visual-Based Explanation | Participants received AI recommendations with visual-based explanations. | U.S. workers on Prolific | 100 | p. 8 ✓ “with 100 participants assigned to each of the four groups.” | p. 7 ✓ “• Visual-Based Explanation: Participants received AI recommendations with visual-based explanations.” |
| C6 | T2 | yes | ai_alone | AI Alone | The AI model predicting without a human. | AI output |  |  | p. 9 ✓ “The AI alone achieved 70% accuracy, signifcantly outperforming users with no AI assistance” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Acc1 | Task Accuracy | percentage | up | performance | pass_rate | productivity_quality | worker | compared to ground truth | p. 5 ✓ “examine whether user characteristics moderate the efectiveness of AI explanations on task performance” |
| O_Acc2 | Task Accuracy | percentage | up | performance | pass_rate | productivity_quality | worker | compared to ground truth | p. 8 ✓ “we conduct a multiple linear regression for each participant characteristic that includes explanation type, characteristic score, an interaction term” |
| O_Trust | Subjective Trust | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | self-report questionnaire | p. 17 ✓ “For subjective trust, we asked participants at the end of the experiment to rate their trust in the AI using a 5-point Likert scale” |
| O_Reliance | Reliance | ratio | neutral | behaviour |  | adoption_usage | worker | ratio of participant answers aligning with the AI assistance | p. 17 ✓ “For reliance, we measured the ratio of participant answers aligning with the AI assistance.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_Acc1 | Full sample |  | ai_vs_no_ai |  | Figure 3 | In Task 1, Unexplained AI versus No AI on Task Accuracy, for Full sample | p. 5 ✓ “We frst examine the overall performance across the four experimental conditions. As shown in Figure 3, at the group level, user performance is at a comparable level” |
| E2 | T1 | C2 vs C | O_Acc1 | Full sample |  | ai_vs_no_ai |  | Figure 3 | In Task 1, Sparse Explanation versus No AI on Task Accuracy, for Full sample | p. 5 ✓ “We frst examine the overall performance across the four experimental conditions. As shown in Figure 3, at the group level, user performance is at a comparable level” |
| E3 | T1 | T2 vs C | O_Acc1 | Full sample |  | ai_vs_no_ai |  | Figure 3 | In Task 1, Dense Explanation versus No AI on Task Accuracy, for Full sample | p. 5 ✓ “We frst examine the overall performance across the four experimental conditions. As shown in Figure 3, at the group level, user performance is at a comparable level” |
| E4 | T1 | T2 vs C2 | O_Acc1 | Full sample |  | ai_variant |  | Figure 3 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Full sample | p. 5 ✓ “We frst examine the overall performance across the four experimental conditions. As shown in Figure 3, at the group level, user performance is at a comparable level” |
| E5 | T1 | T2 vs C2 | O_Acc1 | Openness (Continuous) |  | interaction |  | Table 1, Table 7 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Openness (Continuous) | p. 5 ✓ “Table 1: H1A: Openness and AI Explanation Modalities’ Efect on Accuracy” |
| E6 | T1 | T2 vs C2 | O_Acc1 | Low Openness |  | ai_variant |  | Figure 4, Figure 9 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Low Openness | p. 5 ✓ “To more efectively visualize our data, we also group participants into low, medium, and high "score groups" based on score tercile” |
| E7 | T1 | T2 vs C2 | O_Acc1 | Medium Openness |  | ai_variant |  | Figure 4, Figure 9 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Medium Openness | p. 5 ✓ “To more efectively visualize our data, we also group participants into low, medium, and high "score groups" based on score tercile” |
| E8 | T1 | T2 vs C2 | O_Acc1 | High Openness |  | ai_variant |  | Figure 4, Figure 9 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for High Openness | p. 5 ✓ “To more efectively visualize our data, we also group participants into low, medium, and high "score groups" based on score tercile” |
| E9 | T1 | T2 vs C2 | O_Acc1 | NFC (Continuous) |  | interaction |  | Table 2, Table 8 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for NFC (Continuous) | p. 5 ✓ “Table 2: H1B: Need for Cognition and AI Explanation Modalities’ Efect on Accuracy” |
| E10 | T1 | T2 vs C2 | O_Acc1 | Low NFC |  | ai_variant |  | Figure 4, Figure 10 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Low NFC | p. 5 ✓ “To more efectively visualize our data, we also group participants into low, medium, and high "score groups" based on score tercile” |
| E11 | T1 | T2 vs C2 | O_Acc1 | Medium NFC |  | ai_variant |  | Figure 4, Figure 10 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Medium NFC | p. 5 ✓ “To more efectively visualize our data, we also group participants into low, medium, and high "score groups" based on score tercile” |
| E12 | T1 | T2 vs C2 | O_Acc1 | High NFC |  | ai_variant |  | Figure 4, Figure 10 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for High NFC | p. 5 ✓ “To more efectively visualize our data, we also group participants into low, medium, and high "score groups" based on score tercile” |
| E13 | T1 | T2 vs C2 | O_Acc1 | Experience (Continuous) |  | interaction |  | Table 3, Table 9 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Experience (Continuous) | p. 5 ✓ “Table 3: H1C: Experience and AI Explanation Modalities’ Efect on Accuracy” |
| E14 | T1 | T2 vs C2 | O_Acc1 | High vs Not High Experience |  | interaction |  | Table 10 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for High vs Not High Experience | p. 6 ✓ “we conducted an exploratory analysis treating experience as a binary variable. When grouping participants into two categories” |
| E15 | T1 | T2 vs C2 | O_Acc1 | Low Experience |  | ai_variant |  | Figure 4, Figure 11 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Low Experience | p. 5 ✓ “To more efectively visualize our data, we also group participants into low, medium, and high "score groups" based on score tercile” |
| E16 | T1 | T2 vs C2 | O_Acc1 | Medium Experience |  | ai_variant |  | Figure 4, Figure 11 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Medium Experience | p. 5 ✓ “To more efectively visualize our data, we also group participants into low, medium, and high "score groups" based on score tercile” |
| E17 | T1 | T2 vs C2 | O_Acc1 | High Experience |  | ai_variant |  | Figure 4, Figure 11 | In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for High Experience | p. 5 ✓ “To more efectively visualize our data, we also group participants into low, medium, and high "score groups" based on score tercile” |
| E18 | T2 | C4 vs C3 | O_Acc2 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task 2, Unexplained AI versus No AI on Task Accuracy, for Full sample | p. 8 ✓ “We examine the overall performance across the four experimental conditions. As shown in Figure 7” |
| E19 | T2 | T3 vs C3 | O_Acc2 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task 2, Text-Based Explanation versus No AI on Task Accuracy, for Full sample | p. 8 ✓ “We examine the overall performance across the four experimental conditions. As shown in Figure 7” |
| E20 | T2 | C5 vs C3 | O_Acc2 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task 2, Visual-Based Explanation versus No AI on Task Accuracy, for Full sample | p. 8 ✓ “We examine the overall performance across the four experimental conditions. As shown in Figure 7” |
| E21 | T2 | T3 vs C5 | O_Acc2 | Full sample |  | ai_variant |  | Figure 7 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Full sample | p. 8 ✓ “We examine the overall performance across the four experimental conditions. As shown in Figure 7” |
| E22 | T2 | C3 vs C6 | O_Acc2 | Full sample |  | human_ai_vs_ai |  | Figure 7 | In Task 2, No AI versus AI Alone on Task Accuracy, for Full sample | p. 9 ✓ “The AI alone achieved 70% accuracy, signifcantly outperforming users with no AI assistance” |
| E23 | T2 | C4 vs C6 | O_Acc2 | Full sample |  | human_ai_vs_ai |  | Figure 7 | In Task 2, Unexplained AI versus AI Alone on Task Accuracy, for Full sample | p. 9 ✓ “The AI alone achieved 70% accuracy, signifcantly outperforming users with no AI assistance” |
| E24 | T2 | T3 vs C6 | O_Acc2 | Full sample |  | human_ai_vs_ai |  | Figure 7 | In Task 2, Text-Based Explanation versus AI Alone on Task Accuracy, for Full sample | p. 9 ✓ “The AI alone achieved 70% accuracy, signifcantly outperforming users with no AI assistance” |
| E25 | T2 | C5 vs C6 | O_Acc2 | Full sample |  | human_ai_vs_ai |  | Figure 7 | In Task 2, Visual-Based Explanation versus AI Alone on Task Accuracy, for Full sample | p. 9 ✓ “The AI alone achieved 70% accuracy, signifcantly outperforming users with no AI assistance” |
| E26 | T2 | T3 vs C5 | O_Acc2 | Openness (Continuous) |  | interaction |  | Table 4, Table 11 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Openness (Continuous) | p. 9 ✓ “Table 4: H1A: Openness and AI Explanation Modalities’ Efect on Accuracy” |
| E27 | T2 | T3 vs C5 | O_Acc2 | Low Openness |  | ai_variant |  | Figure 8, Figure 12 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Low Openness | p. 16 ✓ “Figure 12: Results for all four experimental groups in the geography-guessing task, broken down by Openness” |
| E28 | T2 | T3 vs C5 | O_Acc2 | Medium Openness |  | ai_variant |  | Figure 8, Figure 12 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Medium Openness | p. 16 ✓ “Figure 12: Results for all four experimental groups in the geography-guessing task, broken down by Openness” |
| E29 | T2 | T3 vs C5 | O_Acc2 | High Openness |  | ai_variant |  | Figure 8, Figure 12 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for High Openness | p. 16 ✓ “Figure 12: Results for all four experimental groups in the geography-guessing task, broken down by Openness” |
| E30 | T2 | T3 vs C5 | O_Acc2 | NFC (Continuous) |  | interaction |  | Table 5, Table 12 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for NFC (Continuous) | p. 9 ✓ “Table 5: H1B: Need for Cognition and AI Explanation Modalities’ Efect on Accuracy” |
| E31 | T2 | T3 vs C5 | O_Acc2 | Low NFC |  | ai_variant |  | Figure 8, Figure 13 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Low NFC | p. 16 ✓ “Figure 13: Results for all four experimental groups in the geography-guessing task, broken down by NFC score” |
| E32 | T2 | T3 vs C5 | O_Acc2 | Medium NFC |  | ai_variant |  | Figure 8, Figure 13 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Medium NFC | p. 16 ✓ “Figure 13: Results for all four experimental groups in the geography-guessing task, broken down by NFC score” |
| E33 | T2 | T3 vs C5 | O_Acc2 | High NFC |  | ai_variant |  | Figure 8, Figure 13 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for High NFC | p. 16 ✓ “Figure 13: Results for all four experimental groups in the geography-guessing task, broken down by NFC score” |
| E34 | T2 | T3 vs C5 | O_Acc2 | Experience (Continuous) |  | interaction |  | Table 6, Table 13 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Experience (Continuous) | p. 9 ✓ “Table 4: H1A: Openness and AI Explanation Modalities’ Efect on Accuracy” |
| E35 | T2 | T3 vs C5 | O_Acc2 | High vs Not High Experience |  | interaction |  | Table 14 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for High vs Not High Experience | p. 9 ✓ “we conducted an exploratory analysis, similar to Experiment 1, by dividing users into high-experience (top tercile) and not-high-experience groups” |
| E36 | T2 | T3 vs C5 | O_Acc2 | Low Experience |  | ai_variant |  | Figure 8, Figure 14 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Low Experience | p. 16 ✓ “Figure 14: Results for all four experimental groups in the geography-guessing task, broken down by Experience score” |
| E37 | T2 | T3 vs C5 | O_Acc2 | Medium Experience |  | ai_variant |  | Figure 8, Figure 14 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Medium Experience | p. 16 ✓ “Figure 14: Results for all four experimental groups in the geography-guessing task, broken down by Experience score” |
| E38 | T2 | T3 vs C5 | O_Acc2 | High Experience |  | ai_variant |  | Figure 8, Figure 14 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for High Experience | p. 16 ✓ “Figure 14: Results for all four experimental groups in the geography-guessing task, broken down by Experience score” |
| E39 | T2 | T3 vs C4 | O_Trust | Full sample |  | ai_variant |  | Figure 17 | In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Full sample | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type” |
| E40 | T2 | C5 vs C4 | O_Trust | Full sample |  | ai_variant |  | Figure 17 | In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Full sample | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type” |
| E41 | T2 | T3 vs C5 | O_Trust | Full sample |  | ai_variant |  | Figure 17 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Full sample | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type” |
| E42 | T2 | T3 vs C4 | O_Trust | Low Openness |  | ai_variant |  | Figure 16, Figure 18 | In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Low Openness | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type and Openness level” |
| E43 | T2 | C5 vs C4 | O_Trust | Low Openness |  | ai_variant |  | Figure 16, Figure 18 | In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Low Openness | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type and Openness level” |
| E44 | T2 | T3 vs C5 | O_Trust | Low Openness |  | ai_variant |  | Figure 16, Figure 18 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Low Openness | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type and Openness level” |
| E45 | T2 | T3 vs C4 | O_Trust | Medium Openness |  | ai_variant |  | Figure 16, Figure 18 | In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Medium Openness | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type and Openness level” |
| E46 | T2 | C5 vs C4 | O_Trust | Medium Openness |  | ai_variant |  | Figure 16, Figure 18 | In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Medium Openness | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type and Openness level” |
| E47 | T2 | T3 vs C5 | O_Trust | Medium Openness |  | ai_variant |  | Figure 16, Figure 18 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Medium Openness | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type and Openness level” |
| E48 | T2 | T3 vs C4 | O_Trust | High Openness |  | ai_variant |  | Figure 16, Figure 18 | In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for High Openness | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type and Openness level” |
| E49 | T2 | C5 vs C4 | O_Trust | High Openness |  | ai_variant |  | Figure 16, Figure 18 | In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for High Openness | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type and Openness level” |
| E50 | T2 | T3 vs C5 | O_Trust | High Openness |  | ai_variant |  | Figure 16, Figure 18 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for High Openness | p. 18 ✓ “Figure 18: Subjective trust in the AI by explanation type and Openness level” |
| E51 | T2 | T3 vs C4 | O_Trust | Low NFC |  | ai_variant |  | Figure 16, Figure 20 | In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Low NFC | p. 18 ✓ “Figure 20: Subjective trust in the AI by explanation type and NFC level” |
| E52 | T2 | C5 vs C4 | O_Trust | Low NFC |  | ai_variant |  | Figure 16, Figure 20 | In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Low NFC | p. 18 ✓ “Figure 20: Subjective trust in the AI by explanation type and NFC level” |
| E53 | T2 | T3 vs C5 | O_Trust | Low NFC |  | ai_variant |  | Figure 16, Figure 20 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Low NFC | p. 18 ✓ “Figure 20: Subjective trust in the AI by explanation type and NFC level” |
| E54 | T2 | T3 vs C4 | O_Trust | Medium NFC |  | ai_variant |  | Figure 16, Figure 20 | In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Medium NFC | p. 18 ✓ “Figure 20: Subjective trust in the AI by explanation type and NFC level” |
| E55 | T2 | C5 vs C4 | O_Trust | Medium NFC |  | ai_variant |  | Figure 16, Figure 20 | In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Medium NFC | p. 18 ✓ “Figure 20: Subjective trust in the AI by explanation type and NFC level” |
| E56 | T2 | T3 vs C5 | O_Trust | Medium NFC |  | ai_variant |  | Figure 16, Figure 20 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Medium NFC | p. 18 ✓ “Figure 20: Subjective trust in the AI by explanation type and NFC level” |
| E57 | T2 | T3 vs C4 | O_Trust | High NFC |  | ai_variant |  | Figure 16, Figure 20 | In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for High NFC | p. 18 ✓ “Figure 20: Subjective trust in the AI by explanation type and NFC level” |
| E58 | T2 | C5 vs C4 | O_Trust | High NFC |  | ai_variant |  | Figure 16, Figure 20 | In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for High NFC | p. 18 ✓ “Figure 20: Subjective trust in the AI by explanation type and NFC level” |
| E59 | T2 | T3 vs C5 | O_Trust | High NFC |  | ai_variant |  | Figure 16, Figure 20 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for High NFC | p. 18 ✓ “Figure 20: Subjective trust in the AI by explanation type and NFC level” |
| E60 | T2 | T3 vs C4 | O_Trust | Low Experience |  | ai_variant |  | Figure 16, Figure 19 | In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Low Experience | p. 18 ✓ “Figure 19: Subjective trust in the AI by explanation type and Experience level” |
| E61 | T2 | C5 vs C4 | O_Trust | Low Experience |  | ai_variant |  | Figure 16, Figure 19 | In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Low Experience | p. 18 ✓ “Figure 19: Subjective trust in the AI by explanation type and Experience level” |
| E62 | T2 | T3 vs C5 | O_Trust | Low Experience |  | ai_variant |  | Figure 16, Figure 19 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Low Experience | p. 18 ✓ “Figure 19: Subjective trust in the AI by explanation type and Experience level” |
| E63 | T2 | T3 vs C4 | O_Trust | Medium Experience |  | ai_variant |  | Figure 16, Figure 19 | In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Medium Experience | p. 18 ✓ “Figure 19: Subjective trust in the AI by explanation type and Experience level” |
| E64 | T2 | C5 vs C4 | O_Trust | Medium Experience |  | ai_variant |  | Figure 16, Figure 19 | In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Medium Experience | p. 18 ✓ “Figure 19: Subjective trust in the AI by explanation type and Experience level” |
| E65 | T2 | T3 vs C5 | O_Trust | Medium Experience |  | ai_variant |  | Figure 16, Figure 19 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Medium Experience | p. 18 ✓ “Figure 19: Subjective trust in the AI by explanation type and Experience level” |
| E66 | T2 | T3 vs C4 | O_Trust | High Experience |  | ai_variant |  | Figure 16, Figure 19 | In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for High Experience | p. 18 ✓ “Figure 19: Subjective trust in the AI by explanation type and Experience level” |
| E67 | T2 | C5 vs C4 | O_Trust | High Experience |  | ai_variant |  | Figure 16, Figure 19 | In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for High Experience | p. 18 ✓ “Figure 19: Subjective trust in the AI by explanation type and Experience level” |
| E68 | T2 | T3 vs C5 | O_Trust | High Experience |  | ai_variant |  | Figure 16, Figure 19 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for High Experience | p. 18 ✓ “Figure 19: Subjective trust in the AI by explanation type and Experience level” |
| E69 | T2 | T3 vs C4 | O_Reliance | Full sample |  | ai_variant |  | Figure 15, Figure 21 | In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Full sample | p. 19 ✓ “Figure 21: Reliance in the AI by explanation type” |
| E70 | T2 | C5 vs C4 | O_Reliance | Full sample |  | ai_variant |  | Figure 15, Figure 21 | In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Full sample | p. 19 ✓ “Figure 21: Reliance in the AI by explanation type” |
| E71 | T2 | T3 vs C5 | O_Reliance | Full sample |  | ai_variant |  | Figure 15, Figure 21 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Full sample | p. 19 ✓ “Figure 21: Reliance in the AI by explanation type” |
| E72 | T2 | T3 vs C4 | O_Reliance | Low Openness |  | ai_variant |  | Figure 22 | In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Low Openness | p. 19 ✓ “Figure 22: Reliance in the AI by explanation type and Openals given unexplained” |
| E73 | T2 | C5 vs C4 | O_Reliance | Low Openness |  | ai_variant |  | Figure 22 | In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Low Openness | p. 19 ✓ “Figure 22: Reliance in the AI by explanation type and Openals given unexplained” |
| E74 | T2 | T3 vs C5 | O_Reliance | Low Openness |  | ai_variant |  | Figure 22 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Low Openness | p. 19 ✓ “Figure 22: Reliance in the AI by explanation type and Openals given unexplained” |
| E75 | T2 | T3 vs C4 | O_Reliance | Medium Openness |  | ai_variant |  | Figure 22 | In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Medium Openness | p. 19 ✓ “Figure 22: Reliance in the AI by explanation type and Openals given unexplained” |
| E76 | T2 | C5 vs C4 | O_Reliance | Medium Openness |  | ai_variant |  | Figure 22 | In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium Openness | p. 19 ✓ “Figure 22: Reliance in the AI by explanation type and Openals given unexplained” |
| E77 | T2 | T3 vs C5 | O_Reliance | Medium Openness |  | ai_variant |  | Figure 22 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Medium Openness | p. 19 ✓ “Figure 22: Reliance in the AI by explanation type and Openals given unexplained” |
| E78 | T2 | T3 vs C4 | O_Reliance | High Openness |  | ai_variant |  | Figure 22 | In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for High Openness | p. 19 ✓ “Figure 22: Reliance in the AI by explanation type and Openals given unexplained” |
| E79 | T2 | C5 vs C4 | O_Reliance | High Openness |  | ai_variant |  | Figure 22 | In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for High Openness | p. 19 ✓ “Figure 22: Reliance in the AI by explanation type and Openals given unexplained” |
| E80 | T2 | T3 vs C5 | O_Reliance | High Openness |  | ai_variant |  | Figure 22 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for High Openness | p. 19 ✓ “Figure 22: Reliance in the AI by explanation type and Openals given unexplained” |
| E81 | T2 | T3 vs C4 | O_Reliance | Low NFC |  | ai_variant |  | Figure 24 | In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Low NFC | p. 19 ✓ “Figure 24: Reliance in the AI by explanation type and NFC level” |
| E82 | T2 | C5 vs C4 | O_Reliance | Low NFC |  | ai_variant |  | Figure 24 | In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Low NFC | p. 19 ✓ “Figure 24: Reliance in the AI by explanation type and NFC level” |
| E83 | T2 | T3 vs C5 | O_Reliance | Low NFC |  | ai_variant |  | Figure 24 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Low NFC | p. 19 ✓ “Figure 24: Reliance in the AI by explanation type and NFC level” |
| E84 | T2 | T3 vs C4 | O_Reliance | Medium NFC |  | ai_variant |  | Figure 24 | In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Medium NFC | p. 19 ✓ “Figure 24: Reliance in the AI by explanation type and NFC level” |
| E85 | T2 | C5 vs C4 | O_Reliance | Medium NFC |  | ai_variant |  | Figure 24 | In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium NFC | p. 19 ✓ “Figure 24: Reliance in the AI by explanation type and NFC level” |
| E86 | T2 | T3 vs C5 | O_Reliance | Medium NFC |  | ai_variant |  | Figure 24 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Medium NFC | p. 19 ✓ “Figure 24: Reliance in the AI by explanation type and NFC level” |
| E87 | T2 | T3 vs C4 | O_Reliance | High NFC |  | ai_variant |  | Figure 24 | In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for High NFC | p. 19 ✓ “Figure 24: Reliance in the AI by explanation type and NFC level” |
| E88 | T2 | C5 vs C4 | O_Reliance | High NFC |  | ai_variant |  | Figure 24 | In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for High NFC | p. 19 ✓ “Figure 24: Reliance in the AI by explanation type and NFC level” |
| E89 | T2 | T3 vs C5 | O_Reliance | High NFC |  | ai_variant |  | Figure 24 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for High NFC | p. 19 ✓ “Figure 24: Reliance in the AI by explanation type and NFC level” |
| E90 | T2 | T3 vs C4 | O_Reliance | Low Experience |  | ai_variant |  | Figure 23 | In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Low Experience | p. 19 ✓ “Figure 23: Reliance in the AI by explanation type and Experience level” |
| E91 | T2 | C5 vs C4 | O_Reliance | Low Experience |  | ai_variant |  | Figure 23 | In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Low Experience | p. 19 ✓ “Figure 23: Reliance in the AI by explanation type and Experience level” |
| E92 | T2 | T3 vs C5 | O_Reliance | Low Experience |  | ai_variant |  | Figure 23 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Low Experience | p. 19 ✓ “Figure 23: Reliance in the AI by explanation type and Experience level” |
| E93 | T2 | T3 vs C4 | O_Reliance | Medium Experience |  | ai_variant |  | Figure 23 | In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Medium Experience | p. 19 ✓ “Figure 23: Reliance in the AI by explanation type and Experience level” |
| E94 | T2 | C5 vs C4 | O_Reliance | Medium Experience |  | ai_variant |  | Figure 23 | In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium Experience | p. 19 ✓ “Figure 23: Reliance in the AI by explanation type and Experience level” |
| E95 | T2 | T3 vs C5 | O_Reliance | Medium Experience |  | ai_variant |  | Figure 23 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Medium Experience | p. 19 ✓ “Figure 23: Reliance in the AI by explanation type and Experience level” |
| E96 | T2 | T3 vs C4 | O_Reliance | High Experience |  | ai_variant |  | Figure 23 | In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for High Experience | p. 19 ✓ “Figure 23: Reliance in the AI by explanation type and Experience level” |
| E97 | T2 | C5 vs C4 | O_Reliance | High Experience |  | ai_variant |  | Figure 23 | In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for High Experience | p. 19 ✓ “Figure 23: Reliance in the AI by explanation type and Experience level” |
| E98 | T2 | T3 vs C5 | O_Reliance | High Experience |  | ai_variant |  | Figure 23 | In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for High Experience | p. 19 ✓ “Figure 23: Reliance in the AI by explanation type and Experience level” |

## b. The exhibits as printed

### Table 1 (p. 5) — H1A: Openness and AI Explanation Modalities’ Efect on Accuracy

Cells found on the page: 13/13 (table_cells).

| Predictor | Coef. | Std. Error | T-statistic | p-value |
|---|---|---|---|---|
| Intercept | 0.6652 | 0.049 | 13.557 | – |
| Open. Score | 0.0030 | 0.006 | 0.490 | – |
| Exp. Type | 0.0497 | 0.064 | 0.782 | – |
| Interaction | -0.0040 | 0.008 | -0.509 | 0.694 |

### Table 2 (p. 5) — H1B: Need for Cognition and AI Explanation Modalities’ Efect on Accuracy

Cells found on the page: 13/13 (table_cells).

| Predictor | Coef. | Std. Error | T-statistic | p-value |
|---|---|---|---|---|
| Intercept | 0.6308 | 0.041 | 15.306 | – |
| NFC Score | 0.0151 | 0.010 | 1.446 | – |
| Exp. Type | 0.1407 | 0.059 | 2.391 | – |
| Interaction | -0.0316 | 0.015 | -2.141 | 0.017 |

### Table 3 (p. 5) — H1C: Experience and AI Explanation Modalities’ Efect on Accuracy

Cells found on the page: 13/13 (table_cells).

| Predictor | Coef. | Std. Error | T-statistic | p-value |
|---|---|---|---|---|
| Intercept | 0.6255 | 0.057 | 11.012 | – |
| Exp. Score | 0.0080 | 0.007 | 1.131 | – |
| Exp. Type | 0.1098 | 0.073 | 1.498 | – |
| Interaction | -0.0116 | 0.009 | -1.272 | 0.103 |

### Table 4 (p. 9) — H1A: Openness and AI Explanation Modalities’ Efect on Accuracy

Cells found on the page: 13/13 (table_cells).

| Predictor | Coef. | Std. Error | T-statistic | p-value |
|---|---|---|---|---|
| Intercept | 0.6674 | 0.048 | 13.881 | – |
| Open. Score | 0.0182 | 0.012 | 1.489 | – |
| Exp. Type | 0.1002 | 0.073 | 1.374 | – |
| Interaction | -0.0346 | 0.019 | -1.863 | 0.0313 |

### Table 5 (p. 9) — H1B: Need for Cognition and AI Explanation Modalities’ Efect on Accuracy

Cells found on the page: 13/13 (table_cells).

| Predictor | Coef. | Std. Error | T-statistic | p-value |
|---|---|---|---|---|
| Intercept | 0.7005 | 0.054 | 13.054 | – |
| NFC Score | 0.0093 | 0.013 | 0.701 | – |
| Exp. Type | -0.0341 | 0.081 | -0.419 | – |
| Interaction | 0.0006 | 0.020 | 0.027 | 0.4892 |

### Table 6 (p. 9) — H1C: Experience and AI Explanation Modalities’ Efect on Accuracy

Cells found on the page: 13/13 (table_cells).

| Predictor | Coef. | Std. Error | T-statistic | p-value |
|---|---|---|---|---|
| Intercept | 0.7884 | 0.026 | 30.416 | – |
| Exp. Score | -0.0219 | 0.010 | -2.143 | – |
| Exp. Type | -0.0810 | 0.037 | -2.175 | – |
| Interaction | 0.0208 | 0.014 | 1.481 | 0.0693 |

### Table 7 (p. 14) — Multiple Linear Regression Extended Results for Openness (m3) in the sentiment analysis task.

Cells found on the page: 20/20 (table_cells).

| Efect | Estimate | SE | LL | UL | p |
|---|---|---|---|---|---|
| Intercept | 0.665 | 0.049 | 0.568 | 0.762 | < .001 |
| Openness | 0.003 | 0.006 | −0.009 | 0.015 | .624 |
| Long Explanation | 0.050 | 0.064 | −0.076 | 0.175 | .435 |
| Interaction | −0.004 | 0.008 | −0.020 | 0.012 | .612 |

*Notes:* Note. ? = 186. CI = Confdence Interval; LL = Lower Limit; UL = Upper Limit.

### Table 8 (p. 14) — Multiple Linear Regression Extended Results for NFC (1003) in the sentiment analysis task.

Cells found on the page: 20/20 (table_cells).

| Efect | Estimate | SE | LL | UL | p |
|---|---|---|---|---|---|
| Intercept | 0.631 | 0.041 | 0.550 | 0.712 | < .001 |
| Need for Cognition | 0.015 | 0.010 | −0.006 | 0.036 | .150 |
| Long Explanation | 0.141 | 0.059 | 0.025 | 0.257 | .018 |
| Interaction | −0.032 | 0.015 | −0.061 | −0.002 | .034 |

*Notes:* Note. ? = 186. CI = Confdence Interval; LL = Lower Limit; UL = Upper Limit.

### Table 9 (p. 14) — Multiple Linear Regression Extended Results for Experience (m1) in the sentiment analysis task.

Cells found on the page: 20/20 (table_cells).

| Efect | Estimate | SE | LL | UL | p |
|---|---|---|---|---|---|
| Intercept | 0.626 | 0.057 | 0.513 | 0.738 | < .001 |
| Experience | 0.008 | 0.007 | −0.006 | 0.022 | .260 |
| Long Explanation | 0.110 | 0.073 | −0.035 | 0.255 | .136 |
| Interaction | −0.012 | 0.009 | −0.030 | 0.006 | .205 |

*Notes:* Note. ? = 186. CI = Confdence Interval; LL = Lower Limit; UL = Upper Limit.

### Table 10 (p. 14) — Multiple Linear Regression Extended Results for Experience (m1_high) in the sentiment analysis task with thresholding into bins of (1,2,3) and (4,5). (Exploratory.)

Cells found on the page: 20/20 (table_cells).

| Efect | Estimate | SE | LL | UL | p |
|---|---|---|---|---|---|
| Intercept | 0.676 | 0.012 | 0.652 | 0.699 | < .001 |
| Experience (High) | 0.037 | 0.020 | −0.003 | 0.077 | .068 |
| Long Explanation | 0.038 | 0.016 | 0.006 | 0.070 | .021 |
| Interaction | −0.060 | 0.028 | −0.116 | −0.004 | .036 |

*Notes:* Note. ? = 186. CI = Confdence Interval; LL = Lower Limit; UL = Upper Limit.

### Table 11 (p. 14) — Multiple Linear Regression Extended Results for Openness in the geography-guessing task.

Cells found on the page: 20/20 (table_cells).

| Efect | Estimate | SE | LL | UL | p |
|---|---|---|---|---|---|
| Intercept | 0.667 | 0.048 | 0.573 | 0.762 | < .001 |
| Openness | 0.018 | 0.012 | −0.006 | 0.042 | .137 |
| Treatment | 0.100 | 0.073 | −0.043 | 0.243 | .169 |
| Interaction | −0.035 | 0.019 | −0.071 | 0.002 | .063 |

*Notes:* Note. ? = 3448. CI = Confdence Interval; LL = Lower Limit; UL = Upper Limit.

### Table 12 (p. 14) — Multiple Linear Regression Extended Results for NFC in the geography-guessing task.

Cells found on the page: 20/20 (table_cells).

| Efect | Estimate | SE | LL | UL | p |
|---|---|---|---|---|---|
| Intercept | 0.701 | 0.054 | 0.595 | 0.806 | < .001 |
| Need for Cognition | 0.009 | 0.013 | −0.017 | 0.035 | .483 |
| Treatment | −0.034 | 0.081 | −0.193 | 0.125 | .675 |
| Interaction | 0.001 | 0.020 | −0.039 | 0.041 | .978 |

*Notes:* Note. ? = 3448. CI = Confdence Interval; LL = Lower Limit; UL = Upper Limit.

### Table 13 (p. 14) — Multiple Linear Regression Extended Results for Experience in the geography-guessing task.

Cells found on the page: 20/20 (table_cells).

| Efect | Estimate | SE | LL | UL | p |
|---|---|---|---|---|---|
| Intercept | 0.788 | 0.026 | 0.738 | 0.839 | < .001 |
| Experience | −0.022 | 0.010 | −0.042 | −0.002 | .032 |
| Treatment | −0.081 | 0.037 | −0.154 | −0.008 | .030 |
| Interaction | 0.021 | 0.014 | −0.007 | 0.048 | .139 |

*Notes:* Note. ? = 3448. CI = Confdence Interval; LL = Lower Limit; UL = Upper Limit.

### Table 14 (p. 15) — Multiple Linear Regression Extended Results for Experience in the geography-guessing task with thresholding into bins of (1,2,3) and (4,5). (Exploratory.)

Cells found on the page: 20/20 (table_cells).

| Efect | Estimate | SE | LL | UL | p |
|---|---|---|---|---|---|
| Intercept | 0.748 | 0.011 | 0.726 | 0.770 | < .001 |
| Experience (Binned) | −0.062 | 0.027 | −0.114 | −0.009 | .022 |
| Treatment | −0.049 | 0.017 | −0.083 | −0.015 | .005 |
| Interaction | 0.084 | 0.037 | 0.010 | 0.157 | .026 |

*Notes:* Note. ? = 3448. CI = Confdence Interval; LL = Lower Limit; UL = Upper Limit.

### Figure 1 (p. 4) — A sample explanation in the sentiment analysis task. This is a sparse explanation containing 3 words.

Bar chart visualization of LIME word importances.

### Figure 2 (p. 4) — A sample explanation in the sentiment analysis task. This is a dense explanation containing 8 words.

Bar chart visualization of LIME word importances.

### Figure 3 (p. 5) — Results by explanation density for the sentiment analysis task without diferentiating based on user characteristics.

Bar chart showing performance results by explanation density.

### Figure 4 (p. 6) — Performance by user trait and explanation modality in the sentiment analysis task. The error bars represent standard errors. The red line represents the threshold for complementarity, corresponding to the higher of the human or AI performance when each acts alone.

Three bar charts showing task performance across openness, NFC, and experience subgroups by explanation modality.

### Figure 5 (p. 8) — A sample round from the geography guessing task with text-based explanations. The red box indicates the area seen by the AI in making its prediction. In this case, the AI provides its explanation through a sentence, as textual description on the bottom left corner.

Task interface showing image and text-based explanation.

### Figure 6 (p. 8) — A sample round from the geography guessing task with visual-based explanations. The red box indicates the area seen by the AI in making its prediction. In this case, the AI provides its explanation through drawing blue circles on the relevant parts of the image.

Task interface showing image and visual-based explanation with circles.

### Figure 7 (p. 8) — Results by explanation format for the geography-guessing task without diferentiating based on user characteristics. Participants receiving text-based explanations signifcantly outperformed the other participants and defnitively achieved complementarity.

Bar chart showing performance results by explanation format.

### Figure 8 (p. 9) — Performance by user trait and explanation modality in the geography-guessing task. The error bars represent standard errors. The red line represents the threshold for complementarity, corresponding to the higher of the human or AI performance when each acts alone.

Three bar charts showing task performance across openness, NFC, and experience subgroups by explanation modality.

### Figure 9 (p. 15) — Results for all four experimental groups in the sentiment analysis task, broken down by Openness.

Bar chart with results by openness score across all groups.

### Figure 10 (p. 15) — Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.

Bar chart with results by NFC score across all groups.

### Figure 11 (p. 15) — Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.

Bar chart with results by experience score across all groups.

### Figure 12 (p. 16) — Results for all four experimental groups in the geography-guessing task, broken down by Openness.

Bar chart with results by openness score across all groups.

### Figure 13 (p. 16) — Results for all four experimental groups in the geography-guessing task, broken down by NFC score.

Bar chart with results by NFC score across all groups.

### Figure 14 (p. 16) — Results for all four experimental groups in the geography-guessing task, broken down by Experience score.

Bar chart with results by experience score across all groups.

### Figure 15 (p. 17) — Participant reliance by AI explanation type.

Bar chart showing participant reliance by condition.

### Figure 16 (p. 18) — Subjective trust by user trait and explanation modality for the geography-guessing task.

Three bar charts showing subjective trust scores across subgroups.

### Figure 17 (p. 18) — Subjective trust in the AI by explanation type. No group has statistically higher or lower subjective trust than the overall average trust.

Bar chart showing subjective trust.

### Figure 18 (p. 18) — Subjective trust in the AI by explanation type and Openness level. No group has statistically higher or lower subjective trust than the overall average.

Bar chart showing subjective trust grouped by openness.

### Figure 19 (p. 18) — Subjective trust in the AI by explanation type and Experience level. High-experience individuals receiving text-based explanations subjectively trusted AI more when explanations were provided, particularly text-based explanations (? = 0.02268)

Bar chart showing subjective trust grouped by experience.

### Figure 20 (p. 18) — Subjective trust in the AI by explanation type and NFC level. Low-NFC individuals receiving text-based explanations subjectively trusted AI more when explanations were provided, particularly text-based explanations (? = .0144)

Bar chart showing subjective trust grouped by NFC.

### Figure 21 (p. 19) — Reliance in the AI by explanation type. Individuals given unexplained AI recommendations were less likely overall to rely on the AI than those given explanations.

Bar chart showing reliance by explanation type.

### Figure 22 (p. 19) — Reliance in the AI by explanation type and Openness level.

Bar chart showing reliance grouped by openness.

### Figure 23 (p. 19) — Reliance in the AI by explanation type and Experience level.

Bar chart showing reliance grouped by experience.

### Figure 24 (p. 19) — Reliance in the AI by explanation type and NFC level.

Bar chart showing reliance grouped by NFC.

### Numbers stated in the text

- p. 2 ✓ “We recruited 400 participants from Prolifc to judge the sentiment of movie reviews, deciding whether each review’s associated rating was positive or negative.” — Participants recruited for Experiment 1
- p. 2 ✓ “We again recruited 400 participants from Prolifc and found a signifcant interaction efect between openness and explanation modality on performance, as well as evidence for an interaction between travel experience and modality on performance.” — Participants recruited for Experiment 2
- p. 3 ✓ “Sparse explanations display the top three words in LIME’s output, while dense explanations include all words with non-zero infuence (up to a maximum of ten).” — Number of words in explanation types
- p. 4 ✓ “We determined that a sample size of N = 98 participants per group would be required to achieve a power of .80 at a signifcance criterion ? = .05 for the least statistically signifcant interaction efect observed in the pilot (need for cognition).” — Power analysis sample size requirement
- p. 4 ✓ “We rounded this number up and recruited 100 participants per group.” — Final participant group size
- p. 5 ✓ “Medium-NFC participants only perform 1.8 percentage points better with denser explanations compared to sparser ones, and this efect fips to a gap of 4 percentage point for high NFC users in favor of sparser explanations.” — Performance gap by explanation type for NFC users
- p. 6 ✓ “When comparing the overall performance of the AI to the overall performance of the users, the bar for complementarity in this task, indicated by the red line in Figure 4, was 71.8%.” — Baseline complementarity performance threshold
- p. 8 ✓ “We recruited 400 participants from Prolifc, restricting the study to U.S. workers, with 100 participants assigned to each of the four groups.” — Participants recruited and group sizes for geography-guessing
- p. 8 ✓ “The payment structure of the geography-guessing experiment is also identical to sentiment analysis: $1.70 for completion plus $0.05 per correct answer.” — Payment structure for participants
- p. 9 ✓ “Among the three sets of participants receiving AI assistance, those receiving unexplained AI assistance achieved 71.0% accuracy, those given visual-based explanations achieved 70.5% accuracy, and those given text-based explanations achieved 73.7% accuracy.” — Average accuracy achieved by each AI-assisted group
- p. 9 ✓ “The AI alone achieved 70% accuracy, signifcantly outperforming users with no AI assistance, meaning that the baseline for complementarity was 70%.” — Baseline AI accuracy without assistance
- p. 9 ✓ “Overall, users given explanations achieved 72.1% accuracy, which is statistically signifcantly higher than the baseline (? = .0017).” — Overall accuracy of users receiving explanations
- p. 17 ✓ “in the control. in Figure 15, we found that participants given visual-based explanations had signifcantly higher reliance on the AI as a whole compared to participants not given explanations at all (? = .0232 after correction for multiple comparisons” — Statistical significance of reliance for visual-based explanations

## c. The estimates mapped to the estimands

### E1 — In Task 1, Unexplained AI versus No AI on Task Accuracy, for Full sample

*No estimate mapped.*

### E2 — In Task 1, Sparse Explanation versus No AI on Task Accuracy, for Full sample

*No estimate mapped.*

### E3 — In Task 1, Dense Explanation versus No AI on Task Accuracy, for Full sample

*No estimate mapped.*

### E4 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Full sample

*No estimate mapped.*

### E5 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Openness (Continuous)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 1, col Coef., row Interaction | Linear regression with interaction term |  |  |  |  |  |  |  | -0.0040 | -0.004 | interaction |  | 0.008 |  | 0.694 | 0.694 | -0.509 |  | p. 14 ✓ “Interaction −0.004 0.008 −0.020 0.012 .612” |  |
| E5_2 | robustness | Table 7, col Estimate, row Interaction | Linear regression with interaction term (extended results) |  |  |  |  |  |  |  | −0.004 | -0.004 | interaction |  | 0.008 | [-0.02, 0.012] | 0.612 | .612 |  |  | p. 14 ✓ “Interaction \| −0.004 \| 0.008 \| −0.020 \| 0.012 \| .612” |  |

*Why E5_1 is the main estimate:* This is the primary regression table in the main text evaluating the interaction effect.

### E6 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Low Openness

*No estimate mapped.*

### E7 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Medium Openness

*No estimate mapped.*

### E8 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for High Openness

*No estimate mapped.*

### E9 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for NFC (Continuous)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 2, col Coef., row Interaction | Linear regression with interaction term |  |  |  |  |  |  |  | -0.0316 | -0.0316 | interaction |  | 0.015 |  | 0.017 | 0.017 | -2.141 |  | p. 5 ✓ “Interaction \| -0.0316 \| 0.015 \| -2.141 \| 0.017” |  |
| E9_2 | robustness | Table 8, col Estimate, row Interaction | Linear regression with interaction term (extended results) |  |  |  |  |  |  |  | −0.032 | -0.032 | interaction |  | 0.015 | [-0.061, -0.002] | 0.034 | .034 |  |  | p. 14 ✓ “Interaction \| −0.032 \| 0.015 \| −0.061 \| −0.002 \| .034” |  |

*Why E9_1 is the main estimate:* This is the primary regression table in the main text evaluating the interaction effect.

### E10 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Low NFC

*No estimate mapped.*

### E11 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Medium NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | text | Raw difference in accuracy |  |  |  |  |  |  |  | 1.8 | 1.8 | mean_difference | percentage points |  |  |  |  |  |  | p. 5 ✓ “Medium-NFC participants only perform 1.8 percentage points better with denser explanations compared to sparser ones” | p. 5 ✓ “Medium-NFC participants only perform 1.8 percentage points better with denser explanations compared to sparser ones” |

*Why E11_1 is the main estimate:* The main text explicitly quantifies this effect for the subgroup, identifying it as the main finding here.

### E12 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for High NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | text | Raw difference in accuracy |  |  |  |  |  |  |  | 4 | -4 | mean_difference | percentage points |  |  |  |  |  |  | p. 5 ✓ “and this efect fips to a gap of 4 percentage point for high NFC users in favor of sparser explanations.” | p. 5 ✓ “and this efect fips to a gap of 4 percentage point for high NFC users in favor of sparser explanations.” |

*Why E12_1 is the main estimate:* The main text explicitly quantifies this effect for the subgroup, identifying it as the main finding here.

### E13 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Experience (Continuous)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 3, col Coef., row Interaction | Linear regression with interaction term |  |  |  |  |  |  |  | -0.0116 | -0.0116 | interaction |  | 0.009 |  | 0.103 | 0.103 | -1.272 |  | p. 5 ✓ “Interaction \| -0.0116 \| 0.009 \| -1.272 \| 0.103” |  |
| E13_2 | robustness | Table 9, col Estimate, row Interaction | Linear regression with interaction term (extended results) |  |  |  |  |  |  |  | −0.012 | -0.012 | interaction |  | 0.009 | [-0.03, 0.006] | 0.205 | .205 |  |  | p. 14 ✓ “Interaction \| −0.012 \| 0.009 \| −0.030 \| 0.006 \| .205” |  |

*Why E13_1 is the main estimate:* This is the primary regression table in the main text evaluating the interaction effect.

### E14 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for High vs Not High Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 10, col Estimate, row Interaction | Exploratory linear regression with binned thresholding |  |  |  |  |  |  |  | −0.060 | -0.06 | interaction |  | 0.028 | [-0.116, -0.004] | 0.036 | .036 |  |  | p. 14 ✓ “Interaction \| −0.060 \| 0.028 \| −0.116 \| −0.004 \| .036” |  |

*Why E14_1 is the main estimate:* The only table presenting this specific exploratory thresholding analysis.

### E15 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Low Experience

*No estimate mapped.*

### E16 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for Medium Experience

*No estimate mapped.*

### E17 — In Task 1, Dense Explanation versus Sparse Explanation on Task Accuracy, for High Experience

*No estimate mapped.*

### E18 — In Task 2, Unexplained AI versus No AI on Task Accuracy, for Full sample

*No estimate mapped.*

### E19 — In Task 2, Text-Based Explanation versus No AI on Task Accuracy, for Full sample

*No estimate mapped.*

### E20 — In Task 2, Visual-Based Explanation versus No AI on Task Accuracy, for Full sample

*No estimate mapped.*

### E21 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Full sample

*No estimate mapped.*

### E22 — In Task 2, No AI versus AI Alone on Task Accuracy, for Full sample

*No estimate mapped.*

### E23 — In Task 2, Unexplained AI versus AI Alone on Task Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | text | Unadjusted sample means |  | 70.0 |  |  | 71.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Among the three sets of participants receiving AI assistance, those receiving unexplained AI assistance achieved 71.0% accuracy... The AI alone achieved 70% accuracy” | p. 9 ✓ “Among the three sets of participants receiving AI assistance, those receiving unexplained AI assistance achieved 71.0% accuracy... The AI alone achieved 70% accuracy” |

*Why E23_1 is the main estimate:* Reported in text as the main descriptive performance means to measure complementarity against.

### E24 — In Task 2, Text-Based Explanation versus AI Alone on Task Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | text | Unadjusted sample means |  | 70.0 |  |  | 73.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “...those given text-based explanations achieved 73.7% accuracy. The AI alone achieved 70% accuracy...” | p. 9 ✓ “...those given text-based explanations achieved 73.7% accuracy. The AI alone achieved 70% accuracy...” |

*Why E24_1 is the main estimate:* Reported in text as the main descriptive performance means to measure complementarity against.

### E25 — In Task 2, Visual-Based Explanation versus AI Alone on Task Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | text | Unadjusted sample means |  | 70.0 |  |  | 70.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “...those given visual-based explanations achieved 70.5% accuracy... The AI alone achieved 70% accuracy...” | p. 9 ✓ “...those given visual-based explanations achieved 70.5% accuracy... The AI alone achieved 70% accuracy...” |

*Why E25_1 is the main estimate:* Reported in text as the main descriptive performance means to measure complementarity against.

### E26 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Openness (Continuous)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table 4, col Coef., row Interaction | Linear regression with interaction term |  |  |  |  |  |  |  | -0.0346 | -0.0346 | interaction |  | 0.019 |  | 0.0313 | 0.0313 | -1.863 |  | p. 9 ✓ “Interaction \| -0.0346 \| 0.019 \| -1.863 \| 0.0313” |  |
| E26_2 | robustness | Table 11, col Estimate, row Interaction | Linear regression with interaction term (extended results) |  |  |  |  |  |  |  | −0.035 | -0.035 | interaction |  | 0.019 | [-0.071, 0.002] | 0.063 | .063 |  |  | p. 14 ✓ “Interaction \| −0.035 \| 0.019 \| −0.071 \| 0.002 \| .063” |  |

*Why E26_1 is the main estimate:* This is the primary regression table in the main text evaluating the interaction effect.

### E27 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Low Openness

*No estimate mapped.*

### E28 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Medium Openness

*No estimate mapped.*

### E29 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for High Openness

*No estimate mapped.*

### E30 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for NFC (Continuous)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table 5, col Coef., row Interaction | Linear regression with interaction term |  |  |  |  |  |  |  | 0.0006 | 0.0006 | interaction |  | 0.02 |  | 0.4892 | 0.4892 | 0.027 |  | p. 9 ✓ “Interaction \| 0.0006 \| 0.020 \| 0.027 \| 0.4892” |  |
| E30_2 | robustness | Table 12, col Estimate, row Interaction | Linear regression with interaction term (extended results) |  |  |  |  |  |  |  | 0.001 | 0.001 | interaction |  | 0.02 | [-0.039, 0.041] | 0.978 | .978 |  |  | p. 14 ✓ “Interaction \| 0.001 \| 0.020 \| −0.039 \| 0.041 \| .978” |  |

*Why E30_1 is the main estimate:* This is the primary regression table in the main text evaluating the interaction effect.

### E31 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Low NFC

*No estimate mapped.*

### E32 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Medium NFC

*No estimate mapped.*

### E33 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for High NFC

*No estimate mapped.*

### E34 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Experience (Continuous)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table 6, col Coef., row Interaction | Linear regression with interaction term |  |  |  |  |  |  |  | 0.0208 | 0.0208 | interaction |  | 0.014 |  | 0.0693 | 0.0693 | 1.481 |  | p. 9 ✓ “Interaction \| 0.0208 \| 0.014 \| 1.481 \| 0.0693” |  |
| E34_2 | robustness | Table 13, col Estimate, row Interaction | Linear regression with interaction term (extended results) |  |  |  |  |  |  |  | 0.021 | 0.021 | interaction |  | 0.014 | [-0.007, 0.048] | 0.139 | .139 |  |  | p. 14 ✓ “Interaction \| 0.021 \| 0.014 \| −0.007 \| 0.048 \| .139” |  |

*Why E34_1 is the main estimate:* This is the primary regression table in the main text evaluating the interaction effect.

### E35 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for High vs Not High Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table 14, col Estimate, row Interaction | Exploratory linear regression with binned thresholding |  |  |  |  |  |  |  | 0.084 | 0.084 | interaction |  | 0.037 | [0.01, 0.157] | 0.026 | .026 |  |  | p. 15 ✓ “Interaction \| 0.084 \| 0.037 \| 0.010 \| 0.157 \| .026” |  |

*Why E35_1 is the main estimate:* The only table presenting this specific exploratory thresholding analysis.

### E36 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Low Experience

*No estimate mapped.*

### E37 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for Medium Experience

*No estimate mapped.*

### E38 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Task Accuracy, for High Experience

*No estimate mapped.*

### E39 — In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Full sample

*No estimate mapped.*

### E40 — In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Full sample

*No estimate mapped.*

### E41 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Full sample

*No estimate mapped.*

### E42 — In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Low Openness

*No estimate mapped.*

### E43 — In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Low Openness

*No estimate mapped.*

### E44 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Low Openness

*No estimate mapped.*

### E45 — In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Medium Openness

*No estimate mapped.*

### E46 — In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Medium Openness

*No estimate mapped.*

### E47 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Medium Openness

*No estimate mapped.*

### E48 — In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for High Openness

*No estimate mapped.*

### E49 — In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for High Openness

*No estimate mapped.*

### E50 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for High Openness

*No estimate mapped.*

### E51 — In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Figure 20 | Two-sided t-test with Bonferroni correction |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.0144 | .0144 |  |  | p. 18 ✓ “Low-NFC individuals receiving text-based explanations subjectively trusted AI more when explanations were provided, particularly text-based explanations (? = .0144)” | p. 18 ✓ “Low-NFC individuals receiving text-based explanations subjectively trusted AI more when explanations were provided, particularly text-based explanations (? = .0144)” |

*Why E51_1 is the main estimate:* Listed in the caption of the figure that visualizes this comparison.

### E52 — In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Low NFC

*No estimate mapped.*

### E53 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Low NFC

*No estimate mapped.*

### E54 — In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Medium NFC

*No estimate mapped.*

### E55 — In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Medium NFC

*No estimate mapped.*

### E56 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Medium NFC

*No estimate mapped.*

### E57 — In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for High NFC

*No estimate mapped.*

### E58 — In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for High NFC

*No estimate mapped.*

### E59 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for High NFC

*No estimate mapped.*

### E60 — In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Low Experience

*No estimate mapped.*

### E61 — In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Low Experience

*No estimate mapped.*

### E62 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Low Experience

*No estimate mapped.*

### E63 — In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for Medium Experience

*No estimate mapped.*

### E64 — In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for Medium Experience

*No estimate mapped.*

### E65 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for Medium Experience

*No estimate mapped.*

### E66 — In Task 2, Text-Based Explanation versus Unexplained AI on Subjective Trust, for High Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_1 | main | Figure 19 | Two-sided t-test with Bonferroni correction |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.02268 | 0.02268 |  |  | p. 18 ✓ “High-experience individuals receiving text-based explanations subjectively trusted AI more when explanations were provided, particularly text-based explanations (? = 0.02268)” | p. 18 ✓ “High-experience individuals receiving text-based explanations subjectively trusted AI more when explanations were provided, particularly text-based explanations (? = 0.02268)” |

*Why E66_1 is the main estimate:* Listed in the caption of the figure that visualizes this comparison.

### E67 — In Task 2, Visual-Based Explanation versus Unexplained AI on Subjective Trust, for High Experience

*No estimate mapped.*

### E68 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Subjective Trust, for High Experience

*No estimate mapped.*

### E69 — In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Full sample

*No estimate mapped.*

### E70 — In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_1 | main | text | Two-sided t-test with Bonferroni correction |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.0232 | .0232 |  |  | p. 17 ✓ “in Figure 15, we found that participants given visual-based explanations had signifcantly higher reliance on the AI as a whole compared to participants not given explanations at all (? = .0232 after correction for multiple comparisons” | p. 17 ✓ “in Figure 15, we found that participants given visual-based explanations had signifcantly higher reliance on the AI as a whole compared to participants not given explanations at all (? = .0232 after correction for multiple comparisons” |

*Why E70_1 is the main estimate:* Listed in the text explicitly quantifying the significance of the visual-based explanation effect.

### E71 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Full sample

*No estimate mapped.*

### E72 — In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Low Openness

*No estimate mapped.*

### E73 — In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Low Openness

*No estimate mapped.*

### E74 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Low Openness

*No estimate mapped.*

### E75 — In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Medium Openness

*No estimate mapped.*

### E76 — In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium Openness

*No estimate mapped.*

### E77 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Medium Openness

*No estimate mapped.*

### E78 — In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for High Openness

*No estimate mapped.*

### E79 — In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for High Openness

*No estimate mapped.*

### E80 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for High Openness

*No estimate mapped.*

### E81 — In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Low NFC

*No estimate mapped.*

### E82 — In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Low NFC

*No estimate mapped.*

### E83 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Low NFC

*No estimate mapped.*

### E84 — In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Medium NFC

*No estimate mapped.*

### E85 — In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium NFC

*No estimate mapped.*

### E86 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Medium NFC

*No estimate mapped.*

### E87 — In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for High NFC

*No estimate mapped.*

### E88 — In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for High NFC

*No estimate mapped.*

### E89 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for High NFC

*No estimate mapped.*

### E90 — In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Low Experience

*No estimate mapped.*

### E91 — In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Low Experience

*No estimate mapped.*

### E92 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Low Experience

*No estimate mapped.*

### E93 — In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for Medium Experience

*No estimate mapped.*

### E94 — In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium Experience

*No estimate mapped.*

### E95 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for Medium Experience

*No estimate mapped.*

### E96 — In Task 2, Text-Based Explanation versus Unexplained AI on Reliance, for High Experience

*No estimate mapped.*

### E97 — In Task 2, Visual-Based Explanation versus Unexplained AI on Reliance, for High Experience

*No estimate mapped.*

### E98 — In Task 2, Text-Based Explanation versus Visual-Based Explanation on Reliance, for High Experience

*No estimate mapped.*

### Estimands without a number

- E1: Results are presented strictly visually in a bar chart without printed values.
- E2: Results are presented strictly visually in a bar chart without printed values.
- E3: Results are presented strictly visually in a bar chart without printed values.
- E4: Results are presented strictly visually in a bar chart without printed values.
- E6: Results are presented strictly visually in a bar chart without printed values.
- E7: Results are presented strictly visually in a bar chart without printed values.
- E8: Results are presented strictly visually in a bar chart without printed values.
- E10: Results are presented strictly visually in a bar chart without printed values.
- E15: Results are presented strictly visually in a bar chart without printed values.
- E16: Results are presented strictly visually in a bar chart without printed values.
- E17: Results are presented strictly visually in a bar chart without printed values.
- E18: The text lists mean performance of the Unexplained AI group but provides no comparison against the C2 baseline in the text or numbers in the corresponding figure.
- E19: The text lists mean performance of the Text-based explanation group but provides no comparison against the C2 baseline.
- E20: The text lists mean performance of the Visual-based explanation group but provides no comparison against the C2 baseline.
- E21: Results are presented strictly visually in a bar chart without printed values.
- E22: Results are presented strictly visually in a bar chart without printed values.
- E27: Results are presented strictly visually in a bar chart without printed values.
- E28: Results are presented strictly visually in a bar chart without printed values.
- E29: Results are presented strictly visually in a bar chart without printed values.
- E31: Results are presented strictly visually in a bar chart without printed values.
- E32: Results are presented strictly visually in a bar chart without printed values.
- E33: Results are presented strictly visually in a bar chart without printed values.
- E36: Results are presented strictly visually in a bar chart without printed values.
- E37: Results are presented strictly visually in a bar chart without printed values.
- E38: Results are presented strictly visually in a bar chart without printed values.
- E39: Results are presented strictly visually in a bar chart without printed values.
- E40: Results are presented strictly visually in a bar chart without printed values.
- E41: Results are presented strictly visually in a bar chart without printed values.
- E42: Results are presented strictly visually in a bar chart without printed values.
- E43: Results are presented strictly visually in a bar chart without printed values.
- E44: Results are presented strictly visually in a bar chart without printed values.
- E45: Results are presented strictly visually in a bar chart without printed values.
- E46: Results are presented strictly visually in a bar chart without printed values.
- E47: Results are presented strictly visually in a bar chart without printed values.
- E48: Results are presented strictly visually in a bar chart without printed values.
- E49: Results are presented strictly visually in a bar chart without printed values.
- E50: Results are presented strictly visually in a bar chart without printed values.
- E52: Results are presented strictly visually in a bar chart without printed values.
- E53: Results are presented strictly visually in a bar chart without printed values.
- E54: Results are presented strictly visually in a bar chart without printed values.
- E55: Results are presented strictly visually in a bar chart without printed values.
- E56: Results are presented strictly visually in a bar chart without printed values.
- E57: Results are presented strictly visually in a bar chart without printed values.
- E58: Results are presented strictly visually in a bar chart without printed values.
- E59: Results are presented strictly visually in a bar chart without printed values.
- E60: Results are presented strictly visually in a bar chart without printed values.
- E61: Results are presented strictly visually in a bar chart without printed values.
- E62: Results are presented strictly visually in a bar chart without printed values.
- E63: Results are presented strictly visually in a bar chart without printed values.
- E64: Results are presented strictly visually in a bar chart without printed values.
- E65: Results are presented strictly visually in a bar chart without printed values.
- E67: Results are presented strictly visually in a bar chart without printed values.
- E68: Results are presented strictly visually in a bar chart without printed values.
- E69: Results are presented strictly visually in a bar chart without printed values.
- E71: Results are presented strictly visually in a bar chart without printed values.
- E72: Results are presented strictly visually in a bar chart without printed values.
- E73: Results are presented strictly visually in a bar chart without printed values.
- E74: Results are presented strictly visually in a bar chart without printed values.
- E75: Results are presented strictly visually in a bar chart without printed values.
- E76: Results are presented strictly visually in a bar chart without printed values.
- E77: Results are presented strictly visually in a bar chart without printed values.
- E78: Results are presented strictly visually in a bar chart without printed values.
- E79: Results are presented strictly visually in a bar chart without printed values.
- E80: Results are presented strictly visually in a bar chart without printed values.
- E81: Results are presented strictly visually in a bar chart without printed values.
- E82: Results are presented strictly visually in a bar chart without printed values.
- E83: Results are presented strictly visually in a bar chart without printed values.
- E84: Results are presented strictly visually in a bar chart without printed values.
- E85: Results are presented strictly visually in a bar chart without printed values.
- E86: Results are presented strictly visually in a bar chart without printed values.
- E87: Results are presented strictly visually in a bar chart without printed values.
- E88: Results are presented strictly visually in a bar chart without printed values.
- E89: Results are presented strictly visually in a bar chart without printed values.
- E90: Results are presented strictly visually in a bar chart without printed values.
- E91: Results are presented strictly visually in a bar chart without printed values.
- E92: Results are presented strictly visually in a bar chart without printed values.
- E93: Results are presented strictly visually in a bar chart without printed values.
- E94: Results are presented strictly visually in a bar chart without printed values.
- E95: Results are presented strictly visually in a bar chart without printed values.
- E96: Results are presented strictly visually in a bar chart without printed values.
- E97: Results are presented strictly visually in a bar chart without printed values.
- E98: Results are presented strictly visually in a bar chart without printed values.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, row Exp. Type: Treatment effect of Dense Explanation vs Sparse Explanation when Openness score is zero.
- Table 2, row Exp. Type: Treatment effect of Dense Explanation vs Sparse Explanation when NFC score is zero.
- Table 3, row Exp. Type: Treatment effect of Dense Explanation vs Sparse Explanation when Experience score is zero.
- Table 4, row Exp. Type: Treatment effect of Text-based Explanation vs Visual-based Explanation when Openness score is zero.
- Table 5, row Exp. Type: Treatment effect of Text-based Explanation vs Visual-based Explanation when NFC score is zero.
- Table 6, row Exp. Type: Treatment effect of Text-based Explanation vs Visual-based Explanation when Experience score is zero.
- Table 7, row Long Explanation: Treatment effect of Dense Explanation vs Sparse Explanation when Openness score is zero.
- Table 8, row Long Explanation: Treatment effect of Dense Explanation vs Sparse Explanation when NFC score is zero.
- Table 9, row Long Explanation: Treatment effect of Dense Explanation vs Sparse Explanation when Experience score is zero.
- Table 10, row Long Explanation: Treatment effect of Dense Explanation vs Sparse Explanation when Experience threshold variable is zero.
- Table 11, row Treatment: Treatment effect of Text-based Explanation vs Visual-based Explanation when Openness score is zero.
- Table 12, row Treatment: Treatment effect of Text-based Explanation vs Visual-based Explanation when NFC score is zero.
- Table 13, row Treatment: Treatment effect of Text-based Explanation vs Visual-based Explanation when Experience score is zero.
- Table 14, row Treatment: Treatment effect of Text-based Explanation vs Visual-based Explanation when Experience threshold variable is zero.
- text, page 9: Pooled effect of any explanation vs AI Alone on Task 2 accuracy.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["experimental_data", "worker_household_survey"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 400 (p. 4 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "yes" (p. 5 ✓) |
| focus_topic | "substitute_complement" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "Two online RCTs testing how user traits interact with explanation types." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Sentiment Analysis Task" |
| task_label | "classification_detection" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI (Control Group)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "U.S. workers" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 100 (p. 4 ✓) |
| arm_description | "Participants received no AI assistance." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Unexplained AI" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "U.S. workers" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 100 (p. 4 ✓) |
| arm_description | "Participants received AI recommendations without explanations." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "BERT" (p. 4 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Sparse Explanation" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "U.S. workers" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 100 (p. 4 ✓) |
| arm_description | "Participants received AI recommendations with sparse feature-based explanations." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "BERT" (p. 4 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Dense Explanation" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "U.S. workers" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 100 (p. 4 ✓) |
| arm_description | "Participants received AI recommendations with dense feature-based explanations." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "BERT" (p. 4 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Geography Guessing Task" |
| task_label | "classification_detection" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No AI (Control Group)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "U.S. workers" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 100 (p. 8 ✓) |
| arm_description | "Participants received no AI assistance." (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Unexplained AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "U.S. workers" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 100 (p. 8 ✓) |
| arm_description | "Participants received AI recommendations without explanations." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 7 ✓) |
| ai_role | "ai_advice" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Text-Based Explanation" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "U.S. workers" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 100 (p. 8 ✓) |
| arm_description | "Participants received AI recommendations with text-based explanations." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 7 ✓) |
| ai_role | "ai_advice" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Visual-Based Explanation" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "U.S. workers" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 100 (p. 8 ✓) |
| arm_description | "Participants received AI recommendations with visual-based explanations." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 7 ✓) |
| ai_role | "ai_advice" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "AI Alone" |
| is_baseline | true |
| control_type | "ai_alone" (p. 9 ✓) |
| sample_population | "AI alone" (p. 9 ✓) |
| sample_population_type | null (p. 9 ✓) |
| sample_expertise | "not_applicable" (p. 9 ✓) |
| sample_representativeness | null (p. 9 ✓) |
| countries | [] (p. 9 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "The AI model predicting without a human." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 7 ✓) |
| ai_role | "ai_only" (p. 9 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

## The assembled record and its checks

2 task(s), 9 arm(s), 36 result row(s) (14 reference-arm rows, 30 marked main). Quotes found: 193/193.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | Task Accuracy | Openness (Continuous) |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Coef., row Interaction |
| T1 | T2 | C2 | Task Accuracy | Openness (Continuous) |  | main | ✓ |  |  |  | -0.0040 | 0.008 | 0.694 | Table 1, col Coef., row Interaction |
| T1 | T2 | C2 | Task Accuracy | Openness (Continuous) |  | robustness |  |  |  |  | −0.004 | 0.008 | 0.612 | Table 7, col Estimate, row Interaction |
| T1 | C2 |  | Task Accuracy | NFC (Continuous) |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Coef., row Interaction |
| T1 | T2 | C2 | Task Accuracy | NFC (Continuous) |  | main | ✓ |  |  |  | -0.0316 | 0.015 | 0.017 | Table 2, col Coef., row Interaction |
| T1 | T2 | C2 | Task Accuracy | NFC (Continuous) |  | robustness |  |  |  |  | −0.032 | 0.015 | 0.034 | Table 8, col Estimate, row Interaction |
| T1 | C2 |  | Task Accuracy | Medium NFC |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Task Accuracy | Medium NFC |  | main | ✓ |  |  |  | 1.8 |  |  | text |
| T1 | C2 |  | Task Accuracy | High NFC |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Task Accuracy | High NFC |  | main | ✓ |  |  |  | 4 |  |  | text |
| T1 | C2 |  | Task Accuracy | Experience (Continuous) |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Coef., row Interaction |
| T1 | T2 | C2 | Task Accuracy | Experience (Continuous) |  | main | ✓ |  |  |  | -0.0116 | 0.009 | 0.103 | Table 3, col Coef., row Interaction |
| T1 | T2 | C2 | Task Accuracy | Experience (Continuous) |  | robustness |  |  |  |  | −0.012 | 0.009 | 0.205 | Table 9, col Estimate, row Interaction |
| T1 | C2 |  | Task Accuracy | High vs Not High Experience |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Estimate, row Interaction |
| T1 | T2 | C2 | Task Accuracy | High vs Not High Experience |  | main | ✓ |  |  |  | −0.060 | 0.028 | 0.036 | Table 10, col Estimate, row Interaction |
| T2 | C6 |  | Task Accuracy | Full sample |  | reference | ✓ |  | 70.0 |  |  |  |  | text |
| T2 | C4 | C6 | Task Accuracy | Full sample |  | main | ✓ |  | 71.0 |  |  |  |  | text |
| T2 | T3 | C6 | Task Accuracy | Full sample |  | main | ✓ |  | 73.7 |  |  |  |  | text |
| T2 | C5 | C6 | Task Accuracy | Full sample |  | main | ✓ |  | 70.5 |  |  |  |  | text |
| T2 | C5 |  | Task Accuracy | Openness (Continuous) |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Coef., row Interaction |
| T2 | T3 | C5 | Task Accuracy | Openness (Continuous) |  | main | ✓ |  |  |  | -0.0346 | 0.019 | 0.0313 | Table 4, col Coef., row Interaction |
| T2 | T3 | C5 | Task Accuracy | Openness (Continuous) |  | robustness |  |  |  |  | −0.035 | 0.019 | 0.063 | Table 11, col Estimate, row Interaction |
| T2 | C5 |  | Task Accuracy | NFC (Continuous) |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Coef., row Interaction |
| T2 | T3 | C5 | Task Accuracy | NFC (Continuous) |  | main | ✓ |  |  |  | 0.0006 | 0.02 | 0.4892 | Table 5, col Coef., row Interaction |
| T2 | T3 | C5 | Task Accuracy | NFC (Continuous) |  | robustness |  |  |  |  | 0.001 | 0.02 | 0.978 | Table 12, col Estimate, row Interaction |
| T2 | C5 |  | Task Accuracy | Experience (Continuous) |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Coef., row Interaction |
| T2 | T3 | C5 | Task Accuracy | Experience (Continuous) |  | main | ✓ |  |  |  | 0.0208 | 0.014 | 0.0693 | Table 6, col Coef., row Interaction |
| T2 | T3 | C5 | Task Accuracy | Experience (Continuous) |  | robustness |  |  |  |  | 0.021 | 0.014 | 0.139 | Table 13, col Estimate, row Interaction |
| T2 | C5 |  | Task Accuracy | High vs Not High Experience |  | reference | ✓ |  |  |  |  |  |  | Table 14, col Estimate, row Interaction |
| T2 | T3 | C5 | Task Accuracy | High vs Not High Experience |  | main | ✓ |  |  |  | 0.084 | 0.037 | 0.026 | Table 14, col Estimate, row Interaction |
| T2 | C4 |  | Subjective Trust | Low NFC |  | reference | ✓ |  |  |  |  |  |  | Figure 20 |
| T2 | T3 | C4 | Subjective Trust | Low NFC |  | main | ✓ |  |  |  |  |  | 0.0144 | Figure 20 |
| T2 | C4 |  | Subjective Trust | High Experience |  | reference | ✓ |  |  |  |  |  |  | Figure 19 |
| T2 | T3 | C4 | Subjective Trust | High Experience |  | main | ✓ |  |  |  |  |  | 0.02268 | Figure 19 |
| T2 | C4 |  | Reliance | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C5 | C4 | Reliance | Full sample |  | main | ✓ |  |  |  |  |  | 0.0232 | text |

### Checks: 0 failing, 52 warnings

- **warn** `tasks[0].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 0.694 is on the cited page but not in the quote
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Open. Score” of Table 1 carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “Exp. Type” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[1]` exhibit_row_unreferenced: row “NFC Score” of Table 2 carries coefficients but no estimate cites it
- **info** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Exp. Type” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[1]` exhibit_row_unreferenced: row “Exp. Score” of Table 3 carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[0].rows[2]` exhibit_row_unreferenced: row “Exp. Type” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[1]` exhibit_row_unreferenced: row “Open. Score” of Table 4 carries coefficients but no estimate cites it
- **info** `exhibits[Table 4].panels[0].rows[2]` exhibit_row_unreferenced: row “Exp. Type” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[1]` exhibit_row_unreferenced: row “NFC Score” of Table 5 carries coefficients but no estimate cites it
- **info** `exhibits[Table 5].panels[0].rows[2]` exhibit_row_unreferenced: row “Exp. Type” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[1]` exhibit_row_unreferenced: row “Exp. Score” of Table 6 carries coefficients but no estimate cites it
- **info** `exhibits[Table 6].panels[0].rows[2]` exhibit_row_unreferenced: row “Exp. Type” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[1]` exhibit_row_unreferenced: row “Openness” of Table 7 carries coefficients but no estimate cites it
- **info** `exhibits[Table 7].panels[0].rows[2]` exhibit_row_unreferenced: row “Long Explanation” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].header[3]` exhibit_column_unreferenced: column “LL” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[4]` exhibit_column_unreferenced: column “UL” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 8].panels[0].rows[1]` exhibit_row_unreferenced: row “Need for Cognition” of Table 8 carries coefficients but no estimate cites it
- **info** `exhibits[Table 8].panels[0].rows[2]` exhibit_row_unreferenced: row “Long Explanation” of Table 8 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 8].panels[0].header[3]` exhibit_column_unreferenced: column “LL” of Table 8 is never cited although the panel is in use
- **warn** `exhibits[Table 8].panels[0].header[4]` exhibit_column_unreferenced: column “UL” of Table 8 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].rows[1]` exhibit_row_unreferenced: row “Experience” of Table 9 carries coefficients but no estimate cites it
- **info** `exhibits[Table 9].panels[0].rows[2]` exhibit_row_unreferenced: row “Long Explanation” of Table 9 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 9].panels[0].header[3]` exhibit_column_unreferenced: column “LL” of Table 9 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[4]` exhibit_column_unreferenced: column “UL” of Table 9 is never cited although the panel is in use
- **warn** `exhibits[Table 10].panels[0].rows[1]` exhibit_row_unreferenced: row “Experience (High)” of Table 10 carries coefficients but no estimate cites it
- **info** `exhibits[Table 10].panels[0].rows[2]` exhibit_row_unreferenced: row “Long Explanation” of Table 10 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 10].panels[0].header[3]` exhibit_column_unreferenced: column “LL” of Table 10 is never cited although the panel is in use
- **warn** `exhibits[Table 10].panels[0].header[4]` exhibit_column_unreferenced: column “UL” of Table 10 is never cited although the panel is in use
- **warn** `exhibits[Table 11].panels[0].rows[1]` exhibit_row_unreferenced: row “Openness” of Table 11 carries coefficients but no estimate cites it
- **info** `exhibits[Table 11].panels[0].rows[2]` exhibit_row_unreferenced: row “Treatment” of Table 11 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 11].panels[0].header[3]` exhibit_column_unreferenced: column “LL” of Table 11 is never cited although the panel is in use
- **warn** `exhibits[Table 11].panels[0].header[4]` exhibit_column_unreferenced: column “UL” of Table 11 is never cited although the panel is in use
- **warn** `exhibits[Table 12].panels[0].rows[1]` exhibit_row_unreferenced: row “Need for Cognition” of Table 12 carries coefficients but no estimate cites it
- **info** `exhibits[Table 12].panels[0].rows[2]` exhibit_row_unreferenced: row “Treatment” of Table 12 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 12].panels[0].header[3]` exhibit_column_unreferenced: column “LL” of Table 12 is never cited although the panel is in use
- **warn** `exhibits[Table 12].panels[0].header[4]` exhibit_column_unreferenced: column “UL” of Table 12 is never cited although the panel is in use
- **warn** `exhibits[Table 13].panels[0].rows[1]` exhibit_row_unreferenced: row “Experience” of Table 13 carries coefficients but no estimate cites it
- **info** `exhibits[Table 13].panels[0].rows[2]` exhibit_row_unreferenced: row “Treatment” of Table 13 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 13].panels[0].header[3]` exhibit_column_unreferenced: column “LL” of Table 13 is never cited although the panel is in use
- **warn** `exhibits[Table 13].panels[0].header[4]` exhibit_column_unreferenced: column “UL” of Table 13 is never cited although the panel is in use
- **warn** `exhibits[Table 14].panels[0].rows[1]` exhibit_row_unreferenced: row “Experience (Binned)” of Table 14 carries coefficients but no estimate cites it
- **info** `exhibits[Table 14].panels[0].rows[2]` exhibit_row_unreferenced: row “Treatment” of Table 14 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 14].panels[0].header[3]` exhibit_column_unreferenced: column “LL” of Table 14 is never cited although the panel is in use
- **warn** `exhibits[Table 14].panels[0].header[4]` exhibit_column_unreferenced: column “UL” of Table 14 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Acc1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O_Trust
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O_Reliance
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C4 on O_Acc2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C6 on O_Trust
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C6 on O_Reliance
- **warn** `estimates[E34_1]` p_se_inconsistent: p = 0.0693 but effect/se implies p ≈ 0.137

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 9 of 9; outcomes 4 of 4
- estimands: 98 in both runs, 0 only here, 0 only in r2
- estimates: 22 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 8/8, arms 70/72
- design cells over 0 runs and the primary: 89 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[1].arms[4].sample_population_type`: 'other' by 2 of 3 readings; also None (1)
- `tasks[1].arms[4].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also None (1)
