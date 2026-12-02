# Split extraction, a trial — Who Needs What Explanation? How User Traits Affect Explanation Effectiveness in AI-Assisted Decision-Making (3357dbbc74ac)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 244,315 input and 123,320 output tokens, about $1.97. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Sentiment Analysis | Participants judge whether the sentiment of movie reviews is positive or negative. | 400 participants from Prolific | p. 2 ✓ “In the frst experiment, we examined a standard sentiment analysis task.” |
| T2 | Geography Guessing | Participants guess the continent from which a given photo originates. | 400 participants from Prolific | p. 2 ✓ “In our second experiment, we developed a geography-guessing task adapted from the popular game Geoguessr, in which participants guessed the continent where a photo was taken.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No AI | No AI assistance | US workers on Prolific | 100 | p. 4 ✓ “We rounded this number up and recruited 100 participants per group.” | p. 3 ✓ “No AI (Control Group): Participants received no AI assistance.” |
| C2 | T1 | yes | other_ai | Unexplained AI | AI recommendations without explanations | US workers on Prolific | 100 | p. 4 ✓ “We rounded this number up and recruited 100 participants per group.” | p. 3 ✓ “Unexplained AI: Participants received AI recommendations without explanations.” |
| T1 | T1 |  |  | Sparse Explanation | AI recommendations with sparse LIME explanations | US workers on Prolific | 100 | p. 4 ✓ “We rounded this number up and recruited 100 participants per group.” | p. 3 ✓ “Sparse Explanation: Participants received AI recommendations with sparse explanations.” |
| T2 | T1 |  |  | Dense Explanation | AI recommendations with dense LIME explanations | US workers on Prolific | 100 | p. 4 ✓ “We rounded this number up and recruited 100 participants per group.” | p. 3 ✓ “Dense Explanation: Participants received AI recommendations with dense explanations.” |
| C3 | T2 | yes | no_ai_concurrent | No AI | No AI assistance | US workers on Prolific | 100 | p. 8 ✓ “with 100 participants assigned to each of the four groups.” | p. 7 ✓ “No AI (Control Group): Participants received no AI assistance.” |
| C4 | T2 | yes | other_ai | Unexplained AI | AI recommendations without explanations | US workers on Prolific | 100 | p. 8 ✓ “with 100 participants assigned to each of the four groups.” | p. 7 ✓ “Unexplained AI: Participants received AI recommendations without explanations.” |
| T3 | T2 |  |  | Text-Based Explanation | AI recommendations with textual explanations | US workers on Prolific | 100 | p. 8 ✓ “with 100 participants assigned to each of the four groups.” | p. 7 ✓ “Text-Based Explanation: Participants received AI recommendations with text-based explanations.” |
| T4 | T2 |  |  | Visual-Based Explanation | AI recommendations with visual explanations (blue circles) | US workers on Prolific | 100 | p. 8 ✓ “with 100 participants assigned to each of the four groups.” | p. 7 ✓ “Visual-Based Explanation: Participants received AI recommendations with visual-based explanations.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out1 | Accuracy | proportion | up | performance | pass_rate | productivity_quality | output | Predicting positive or negative sentiment correctly | p. 3 ✓ “predict whether the associated rating is positive or negative” |
| out2 | Accuracy | proportion | up | performance | pass_rate | productivity_quality | output | Guessing the correct continent | p. 7 ✓ “asked to guess what continent the photo was taken in.” |
| out3 | Reliance | proportion | neutral | behaviour |  | adoption_usage | worker | Ratio of answers matching the AI prediction | p. 17 ✓ “measured the ratio of participant answers aligning with the AI assistance.” |
| out4 | Subjective trust | 5-point scale | up | subjective |  | secondary_outcome | worker | Self-reported trust on a 1 to 5 scale | p. 17 ✓ “rate their trust in the AI using a 5-point Likert scale” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est1 | T1 | C2 vs C | out1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Sentiment Analysis, Unexplained AI versus No AI on Accuracy. | p. 5 ✓ “Results by explanation density for the sentiment analysis task without diferentiating based on user characteristics.” |
| est2 | T1 | T1 vs C | out1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy. | p. 5 ✓ “Results by explanation density for the sentiment analysis task without diferentiating based on user characteristics.” |
| est3 | T1 | T2 vs C | out1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Sentiment Analysis, Dense Explanation versus No AI on Accuracy. | p. 5 ✓ “Results by explanation density for the sentiment analysis task without diferentiating based on user characteristics.” |
| est4 | T1 | T2 vs T1 | out1 | full sample |  | ai_variant |  | Figure 3 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy. | p. 5 ✓ “Results by explanation density for the sentiment analysis task without diferentiating based on user characteristics.” |
| est5 | T1 | C2 vs C | out1 | Low openness |  | ai_vs_no_ai |  | Figure 9 | In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Low openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est6 | T1 | T1 vs C | out1 | Low openness |  | ai_vs_no_ai |  | Figure 9 | In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Low openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est7 | T1 | T2 vs C | out1 | Low openness |  | ai_vs_no_ai |  | Figure 9 | In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Low openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est8 | T1 | T2 vs T1 | out1 | Low openness |  | ai_variant |  | Figure 4, Figure 9 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Low openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est9 | T1 | C2 vs C | out1 | Medium openness |  | ai_vs_no_ai |  | Figure 9 | In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Medium openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est10 | T1 | T1 vs C | out1 | Medium openness |  | ai_vs_no_ai |  | Figure 9 | In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Medium openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est11 | T1 | T2 vs C | out1 | Medium openness |  | ai_vs_no_ai |  | Figure 9 | In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Medium openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est12 | T1 | T2 vs T1 | out1 | Medium openness |  | ai_variant |  | Figure 4, Figure 9 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Medium openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est13 | T1 | C2 vs C | out1 | High openness |  | ai_vs_no_ai |  | Figure 9 | In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for High openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est14 | T1 | T1 vs C | out1 | High openness |  | ai_vs_no_ai |  | Figure 9 | In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for High openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est15 | T1 | T2 vs C | out1 | High openness |  | ai_vs_no_ai |  | Figure 9 | In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for High openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est16 | T1 | T2 vs T1 | out1 | High openness |  | ai_variant |  | Figure 4, Figure 9 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for High openness. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Openness.” |
| est17 | T1 | C2 vs C | out1 | Low NFC |  | ai_vs_no_ai |  | Figure 10 | In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Low NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est18 | T1 | T1 vs C | out1 | Low NFC |  | ai_vs_no_ai |  | Figure 10 | In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Low NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est19 | T1 | T2 vs C | out1 | Low NFC |  | ai_vs_no_ai |  | Figure 10 | In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Low NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est20 | T1 | T2 vs T1 | out1 | Low NFC |  | ai_variant |  | Figure 4, Figure 10 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Low NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est21 | T1 | C2 vs C | out1 | Medium NFC |  | ai_vs_no_ai |  | Figure 10 | In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Medium NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est22 | T1 | T1 vs C | out1 | Medium NFC |  | ai_vs_no_ai |  | Figure 10 | In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Medium NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est23 | T1 | T2 vs C | out1 | Medium NFC |  | ai_vs_no_ai |  | Figure 10 | In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Medium NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est24 | T1 | T2 vs T1 | out1 | Medium NFC |  | ai_variant |  | Figure 4, Figure 10 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Medium NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est25 | T1 | C2 vs C | out1 | High NFC |  | ai_vs_no_ai |  | Figure 10 | In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for High NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est26 | T1 | T1 vs C | out1 | High NFC |  | ai_vs_no_ai |  | Figure 10 | In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for High NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est27 | T1 | T2 vs C | out1 | High NFC |  | ai_vs_no_ai |  | Figure 10 | In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for High NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est28 | T1 | T2 vs T1 | out1 | High NFC |  | ai_variant |  | Figure 4, Figure 10 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for High NFC. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by NFC score.” |
| est29 | T1 | C2 vs C | out1 | Low experience |  | ai_vs_no_ai |  | Figure 11 | In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Low experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est30 | T1 | T1 vs C | out1 | Low experience |  | ai_vs_no_ai |  | Figure 11 | In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Low experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est31 | T1 | T2 vs C | out1 | Low experience |  | ai_vs_no_ai |  | Figure 11 | In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Low experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est32 | T1 | T2 vs T1 | out1 | Low experience |  | ai_variant |  | Figure 4, Figure 11 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Low experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est33 | T1 | C2 vs C | out1 | Medium experience |  | ai_vs_no_ai |  | Figure 11 | In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Medium experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est34 | T1 | T1 vs C | out1 | Medium experience |  | ai_vs_no_ai |  | Figure 11 | In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Medium experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est35 | T1 | T2 vs C | out1 | Medium experience |  | ai_vs_no_ai |  | Figure 11 | In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Medium experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est36 | T1 | T2 vs T1 | out1 | Medium experience |  | ai_variant |  | Figure 4, Figure 11 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Medium experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est37 | T1 | C2 vs C | out1 | High experience |  | ai_vs_no_ai |  | Figure 11 | In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for High experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est38 | T1 | T1 vs C | out1 | High experience |  | ai_vs_no_ai |  | Figure 11 | In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for High experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est39 | T1 | T2 vs C | out1 | High experience |  | ai_vs_no_ai |  | Figure 11 | In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for High experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est40 | T1 | T2 vs T1 | out1 | High experience |  | ai_variant |  | Figure 4, Figure 11 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for High experience. | p. 15 ✓ “Results for all four experimental groups in the sentiment analysis task, broken down by Experience score.” |
| est41 | T1 | T2 vs T1 | out1 | by Openness score |  | interaction |  | Table 1, Table 7 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for by Openness score. | p. 14 ✓ “Multiple Linear Regression Extended Results for Openness (m3) in the sentiment analysis task.” |
| est42 | T1 | T2 vs T1 | out1 | by NFC score |  | interaction |  | Table 2, Table 8 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for by NFC score. | p. 14 ✓ “Multiple Linear Regression Extended Results for NFC (1003) in the sentiment analysis task.” |
| est43 | T1 | T2 vs T1 | out1 | by Experience score |  | interaction |  | Table 3, Table 9 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for by Experience score. | p. 14 ✓ “Multiple Linear Regression Extended Results for Experience (m1) in the sentiment analysis task.” |
| est44 | T1 | T2 vs T1 | out1 | High experience vs not-high experience |  | interaction |  | Table 10 | In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for High experience vs not-high experience. | p. 14 ✓ “Multiple Linear Regression Extended Results for Experience (m1_high) in the sentiment analysis task” |
| est45 | T2 | C4 vs C3 | out2 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Geography Guessing, Unexplained AI versus No AI on Accuracy. | p. 8 ✓ “Results by explanation format for the geography-guessing task without diferentiating based on user characteristics.” |
| est46 | T2 | T3 vs C3 | out2 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Geography Guessing, Text-Based Explanation versus No AI on Accuracy. | p. 8 ✓ “Results by explanation format for the geography-guessing task without diferentiating based on user characteristics.” |
| est47 | T2 | T4 vs C3 | out2 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy. | p. 8 ✓ “Results by explanation format for the geography-guessing task without diferentiating based on user characteristics.” |
| est48 | T2 | T4 vs T3 | out2 | full sample |  | ai_variant |  | Figure 7 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy. | p. 8 ✓ “Results by explanation format for the geography-guessing task without diferentiating based on user characteristics.” |
| est49 | T2 | C4 vs C3 | out2 | Low openness |  | ai_vs_no_ai |  | Figure 12 | In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Low openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est50 | T2 | T3 vs C3 | out2 | Low openness |  | ai_vs_no_ai |  | Figure 12 | In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Low openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est51 | T2 | T4 vs C3 | out2 | Low openness |  | ai_vs_no_ai |  | Figure 12 | In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Low openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est52 | T2 | T4 vs T3 | out2 | Low openness |  | ai_variant |  | Figure 8, Figure 12 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Low openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est53 | T2 | C4 vs C3 | out2 | Medium openness |  | ai_vs_no_ai |  | Figure 12 | In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Medium openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est54 | T2 | T3 vs C3 | out2 | Medium openness |  | ai_vs_no_ai |  | Figure 12 | In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Medium openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est55 | T2 | T4 vs C3 | out2 | Medium openness |  | ai_vs_no_ai |  | Figure 12 | In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Medium openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est56 | T2 | T4 vs T3 | out2 | Medium openness |  | ai_variant |  | Figure 8, Figure 12 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Medium openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est57 | T2 | C4 vs C3 | out2 | High openness |  | ai_vs_no_ai |  | Figure 12 | In Geography Guessing, Unexplained AI versus No AI on Accuracy, for High openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est58 | T2 | T3 vs C3 | out2 | High openness |  | ai_vs_no_ai |  | Figure 12 | In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for High openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est59 | T2 | T4 vs C3 | out2 | High openness |  | ai_vs_no_ai |  | Figure 12 | In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for High openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est60 | T2 | T4 vs T3 | out2 | High openness |  | ai_variant |  | Figure 8, Figure 12 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for High openness. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Openness.” |
| est61 | T2 | C4 vs C3 | out2 | Low NFC |  | ai_vs_no_ai |  | Figure 13 | In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Low NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est62 | T2 | T3 vs C3 | out2 | Low NFC |  | ai_vs_no_ai |  | Figure 13 | In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Low NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est63 | T2 | T4 vs C3 | out2 | Low NFC |  | ai_vs_no_ai |  | Figure 13 | In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Low NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est64 | T2 | T4 vs T3 | out2 | Low NFC |  | ai_variant |  | Figure 8, Figure 13 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Low NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est65 | T2 | C4 vs C3 | out2 | Medium NFC |  | ai_vs_no_ai |  | Figure 13 | In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Medium NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est66 | T2 | T3 vs C3 | out2 | Medium NFC |  | ai_vs_no_ai |  | Figure 13 | In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Medium NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est67 | T2 | T4 vs C3 | out2 | Medium NFC |  | ai_vs_no_ai |  | Figure 13 | In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Medium NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est68 | T2 | T4 vs T3 | out2 | Medium NFC |  | ai_variant |  | Figure 8, Figure 13 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Medium NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est69 | T2 | C4 vs C3 | out2 | High NFC |  | ai_vs_no_ai |  | Figure 13 | In Geography Guessing, Unexplained AI versus No AI on Accuracy, for High NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est70 | T2 | T3 vs C3 | out2 | High NFC |  | ai_vs_no_ai |  | Figure 13 | In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for High NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est71 | T2 | T4 vs C3 | out2 | High NFC |  | ai_vs_no_ai |  | Figure 13 | In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for High NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est72 | T2 | T4 vs T3 | out2 | High NFC |  | ai_variant |  | Figure 8, Figure 13 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for High NFC. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by NFC score.” |
| est73 | T2 | C4 vs C3 | out2 | Low experience |  | ai_vs_no_ai |  | Figure 14 | In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Low experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est74 | T2 | T3 vs C3 | out2 | Low experience |  | ai_vs_no_ai |  | Figure 14 | In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Low experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est75 | T2 | T4 vs C3 | out2 | Low experience |  | ai_vs_no_ai |  | Figure 14 | In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Low experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est76 | T2 | T4 vs T3 | out2 | Low experience |  | ai_variant |  | Figure 8, Figure 14 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Low experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est77 | T2 | C4 vs C3 | out2 | Medium experience |  | ai_vs_no_ai |  | Figure 14 | In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Medium experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est78 | T2 | T3 vs C3 | out2 | Medium experience |  | ai_vs_no_ai |  | Figure 14 | In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Medium experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est79 | T2 | T4 vs C3 | out2 | Medium experience |  | ai_vs_no_ai |  | Figure 14 | In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Medium experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est80 | T2 | T4 vs T3 | out2 | Medium experience |  | ai_variant |  | Figure 8, Figure 14 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Medium experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est81 | T2 | C4 vs C3 | out2 | High experience |  | ai_vs_no_ai |  | Figure 14 | In Geography Guessing, Unexplained AI versus No AI on Accuracy, for High experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est82 | T2 | T3 vs C3 | out2 | High experience |  | ai_vs_no_ai |  | Figure 14 | In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for High experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est83 | T2 | T4 vs C3 | out2 | High experience |  | ai_vs_no_ai |  | Figure 14 | In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for High experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est84 | T2 | T4 vs T3 | out2 | High experience |  | ai_variant |  | Figure 8, Figure 14 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for High experience. | p. 16 ✓ “Results for all four experimental groups in the geography-guessing task, broken down by Experience score.” |
| est85 | T2 | T4 vs T3 | out2 | by Openness score |  | interaction |  | Table 4, Table 11 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for by Openness score. | p. 14 ✓ “Multiple Linear Regression Extended Results for Openness in the geography-guessing task.” |
| est86 | T2 | T4 vs T3 | out2 | by NFC score |  | interaction |  | Table 5, Table 12 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for by NFC score. | p. 14 ✓ “Multiple Linear Regression Extended Results for NFC in the geography-guessing task.” |
| est87 | T2 | T4 vs T3 | out2 | by Experience score |  | interaction |  | Table 6, Table 13 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for by Experience score. | p. 14 ✓ “Multiple Linear Regression Extended Results for Experience in the geography-guessing task.” |
| est88 | T2 | T4 vs T3 | out2 | High experience vs not-high experience |  | interaction |  | Table 14 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for High experience vs not-high experience. | p. 15 ✓ “Multiple Linear Regression Extended Results for Experience in the geography-guessing task with thresholding” |
| est89 | T2 | T3 vs C4 | out3 | full sample |  | ai_variant |  | Figure 15, Figure 21 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance. | p. 17 ✓ “Participant reliance by AI explanation type.” |
| est90 | T2 | T4 vs C4 | out3 | full sample |  | ai_variant |  | Figure 15, Figure 21 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance. | p. 17 ✓ “Participant reliance by AI explanation type.” |
| est91 | T2 | T4 vs T3 | out3 | full sample |  | ai_variant |  | Figure 15, Figure 21 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance. | p. 17 ✓ “Participant reliance by AI explanation type.” |
| est92 | T2 | T3 vs C4 | out3 | Low openness |  | ai_variant |  | Figure 22 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Low openness. | p. 19 ✓ “Reliance in the AI by explanation type and Openals given unexplained” |
| est93 | T2 | T4 vs C4 | out3 | Low openness |  | ai_variant |  | Figure 22 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Low openness. | p. 19 ✓ “Reliance in the AI by explanation type and Openals given unexplained” |
| est94 | T2 | T4 vs T3 | out3 | Low openness |  | ai_variant |  | Figure 22 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Low openness. | p. 19 ✓ “Reliance in the AI by explanation type and Openals given unexplained” |
| est95 | T2 | T3 vs C4 | out3 | Medium openness |  | ai_variant |  | Figure 22 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Medium openness. | p. 19 ✓ “Reliance in the AI by explanation type and Openals given unexplained” |
| est96 | T2 | T4 vs C4 | out3 | Medium openness |  | ai_variant |  | Figure 22 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium openness. | p. 19 ✓ “Reliance in the AI by explanation type and Openals given unexplained” |
| est97 | T2 | T4 vs T3 | out3 | Medium openness |  | ai_variant |  | Figure 22 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Medium openness. | p. 19 ✓ “Reliance in the AI by explanation type and Openals given unexplained” |
| est98 | T2 | T3 vs C4 | out3 | High openness |  | ai_variant |  | Figure 22 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for High openness. | p. 19 ✓ “Reliance in the AI by explanation type and Openals given unexplained” |
| est99 | T2 | T4 vs C4 | out3 | High openness |  | ai_variant |  | Figure 22 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for High openness. | p. 19 ✓ “Reliance in the AI by explanation type and Openals given unexplained” |
| est100 | T2 | T4 vs T3 | out3 | High openness |  | ai_variant |  | Figure 22 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for High openness. | p. 19 ✓ “Reliance in the AI by explanation type and Openals given unexplained” |
| est101 | T2 | T3 vs C4 | out3 | Low NFC |  | ai_variant |  | Figure 24 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Low NFC. | p. 19 ✓ “Reliance in the AI by explanation type and NFC level.” |
| est102 | T2 | T4 vs C4 | out3 | Low NFC |  | ai_variant |  | Figure 24 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Low NFC. | p. 19 ✓ “Reliance in the AI by explanation type and NFC level.” |
| est103 | T2 | T4 vs T3 | out3 | Low NFC |  | ai_variant |  | Figure 24 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Low NFC. | p. 19 ✓ “Reliance in the AI by explanation type and NFC level.” |
| est104 | T2 | T3 vs C4 | out3 | Medium NFC |  | ai_variant |  | Figure 24 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Medium NFC. | p. 19 ✓ “Reliance in the AI by explanation type and NFC level.” |
| est105 | T2 | T4 vs C4 | out3 | Medium NFC |  | ai_variant |  | Figure 24 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium NFC. | p. 19 ✓ “Reliance in the AI by explanation type and NFC level.” |
| est106 | T2 | T4 vs T3 | out3 | Medium NFC |  | ai_variant |  | Figure 24 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Medium NFC. | p. 19 ✓ “Reliance in the AI by explanation type and NFC level.” |
| est107 | T2 | T3 vs C4 | out3 | High NFC |  | ai_variant |  | Figure 24 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for High NFC. | p. 19 ✓ “Reliance in the AI by explanation type and NFC level.” |
| est108 | T2 | T4 vs C4 | out3 | High NFC |  | ai_variant |  | Figure 24 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for High NFC. | p. 19 ✓ “Reliance in the AI by explanation type and NFC level.” |
| est109 | T2 | T4 vs T3 | out3 | High NFC |  | ai_variant |  | Figure 24 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for High NFC. | p. 19 ✓ “Reliance in the AI by explanation type and NFC level.” |
| est110 | T2 | T3 vs C4 | out3 | Low experience |  | ai_variant |  | Figure 23 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Low experience. | p. 19 ✓ “Reliance in the AI by explanation type and Experience level.” |
| est111 | T2 | T4 vs C4 | out3 | Low experience |  | ai_variant |  | Figure 23 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Low experience. | p. 19 ✓ “Reliance in the AI by explanation type and Experience level.” |
| est112 | T2 | T4 vs T3 | out3 | Low experience |  | ai_variant |  | Figure 23 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Low experience. | p. 19 ✓ “Reliance in the AI by explanation type and Experience level.” |
| est113 | T2 | T3 vs C4 | out3 | Medium experience |  | ai_variant |  | Figure 23 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Medium experience. | p. 19 ✓ “Reliance in the AI by explanation type and Experience level.” |
| est114 | T2 | T4 vs C4 | out3 | Medium experience |  | ai_variant |  | Figure 23 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium experience. | p. 19 ✓ “Reliance in the AI by explanation type and Experience level.” |
| est115 | T2 | T4 vs T3 | out3 | Medium experience |  | ai_variant |  | Figure 23 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Medium experience. | p. 19 ✓ “Reliance in the AI by explanation type and Experience level.” |
| est116 | T2 | T3 vs C4 | out3 | High experience |  | ai_variant |  | Figure 23 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for High experience. | p. 19 ✓ “Reliance in the AI by explanation type and Experience level.” |
| est117 | T2 | T4 vs C4 | out3 | High experience |  | ai_variant |  | Figure 23 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for High experience. | p. 19 ✓ “Reliance in the AI by explanation type and Experience level.” |
| est118 | T2 | T4 vs T3 | out3 | High experience |  | ai_variant |  | Figure 23 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for High experience. | p. 19 ✓ “Reliance in the AI by explanation type and Experience level.” |
| est119 | T2 | T3 vs C4 | out4 | full sample |  | ai_variant |  | Figure 17 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust. | p. 18 ✓ “Subjective trust in the AI by explanation type.” |
| est120 | T2 | T4 vs C4 | out4 | full sample |  | ai_variant |  | Figure 17 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust. | p. 18 ✓ “Subjective trust in the AI by explanation type.” |
| est121 | T2 | T4 vs T3 | out4 | full sample |  | ai_variant |  | Figure 17 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust. | p. 18 ✓ “Subjective trust in the AI by explanation type.” |
| est122 | T2 | T3 vs C4 | out4 | Low openness |  | ai_variant |  | Figure 16, Figure 18 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Low openness. | p. 18 ✓ “Subjective trust in the AI by explanation type and Openness level.” |
| est123 | T2 | T4 vs C4 | out4 | Low openness |  | ai_variant |  | Figure 16, Figure 18 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Low openness. | p. 18 ✓ “Subjective trust in the AI by explanation type and Openness level.” |
| est124 | T2 | T4 vs T3 | out4 | Low openness |  | ai_variant |  | Figure 16, Figure 18 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Low openness. | p. 18 ✓ “Subjective trust in the AI by explanation type and Openness level.” |
| est125 | T2 | T3 vs C4 | out4 | Medium openness |  | ai_variant |  | Figure 16, Figure 18 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Medium openness. | p. 18 ✓ “Subjective trust in the AI by explanation type and Openness level.” |
| est126 | T2 | T4 vs C4 | out4 | Medium openness |  | ai_variant |  | Figure 16, Figure 18 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Medium openness. | p. 18 ✓ “Subjective trust in the AI by explanation type and Openness level.” |
| est127 | T2 | T4 vs T3 | out4 | Medium openness |  | ai_variant |  | Figure 16, Figure 18 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Medium openness. | p. 18 ✓ “Subjective trust in the AI by explanation type and Openness level.” |
| est128 | T2 | T3 vs C4 | out4 | High openness |  | ai_variant |  | Figure 16, Figure 18 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for High openness. | p. 18 ✓ “Subjective trust in the AI by explanation type and Openness level.” |
| est129 | T2 | T4 vs C4 | out4 | High openness |  | ai_variant |  | Figure 16, Figure 18 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for High openness. | p. 18 ✓ “Subjective trust in the AI by explanation type and Openness level.” |
| est130 | T2 | T4 vs T3 | out4 | High openness |  | ai_variant |  | Figure 16, Figure 18 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for High openness. | p. 18 ✓ “Subjective trust in the AI by explanation type and Openness level.” |
| est131 | T2 | T3 vs C4 | out4 | Low NFC |  | ai_variant |  | Figure 16, Figure 20 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Low NFC. | p. 18 ✓ “Subjective trust in the AI by explanation type and NFC level.” |
| est132 | T2 | T4 vs C4 | out4 | Low NFC |  | ai_variant |  | Figure 16, Figure 20 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Low NFC. | p. 18 ✓ “Subjective trust in the AI by explanation type and NFC level.” |
| est133 | T2 | T4 vs T3 | out4 | Low NFC |  | ai_variant |  | Figure 16, Figure 20 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Low NFC. | p. 18 ✓ “Subjective trust in the AI by explanation type and NFC level.” |
| est134 | T2 | T3 vs C4 | out4 | Medium NFC |  | ai_variant |  | Figure 16, Figure 20 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Medium NFC. | p. 18 ✓ “Subjective trust in the AI by explanation type and NFC level.” |
| est135 | T2 | T4 vs C4 | out4 | Medium NFC |  | ai_variant |  | Figure 16, Figure 20 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Medium NFC. | p. 18 ✓ “Subjective trust in the AI by explanation type and NFC level.” |
| est136 | T2 | T4 vs T3 | out4 | Medium NFC |  | ai_variant |  | Figure 16, Figure 20 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Medium NFC. | p. 18 ✓ “Subjective trust in the AI by explanation type and NFC level.” |
| est137 | T2 | T3 vs C4 | out4 | High NFC |  | ai_variant |  | Figure 16, Figure 20 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for High NFC. | p. 18 ✓ “Subjective trust in the AI by explanation type and NFC level.” |
| est138 | T2 | T4 vs C4 | out4 | High NFC |  | ai_variant |  | Figure 16, Figure 20 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for High NFC. | p. 18 ✓ “Subjective trust in the AI by explanation type and NFC level.” |
| est139 | T2 | T4 vs T3 | out4 | High NFC |  | ai_variant |  | Figure 16, Figure 20 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for High NFC. | p. 18 ✓ “Subjective trust in the AI by explanation type and NFC level.” |
| est140 | T2 | T3 vs C4 | out4 | Low experience |  | ai_variant |  | Figure 16, Figure 19 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Low experience. | p. 18 ✓ “Subjective trust in the AI by explanation type and Experience level.” |
| est141 | T2 | T4 vs C4 | out4 | Low experience |  | ai_variant |  | Figure 16, Figure 19 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Low experience. | p. 18 ✓ “Subjective trust in the AI by explanation type and Experience level.” |
| est142 | T2 | T4 vs T3 | out4 | Low experience |  | ai_variant |  | Figure 16, Figure 19 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Low experience. | p. 18 ✓ “Subjective trust in the AI by explanation type and Experience level.” |
| est143 | T2 | T3 vs C4 | out4 | Medium experience |  | ai_variant |  | Figure 16, Figure 19 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Medium experience. | p. 18 ✓ “Subjective trust in the AI by explanation type and Experience level.” |
| est144 | T2 | T4 vs C4 | out4 | Medium experience |  | ai_variant |  | Figure 16, Figure 19 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Medium experience. | p. 18 ✓ “Subjective trust in the AI by explanation type and Experience level.” |
| est145 | T2 | T4 vs T3 | out4 | Medium experience |  | ai_variant |  | Figure 16, Figure 19 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Medium experience. | p. 18 ✓ “Subjective trust in the AI by explanation type and Experience level.” |
| est146 | T2 | T3 vs C4 | out4 | High experience |  | ai_variant |  | Figure 16, Figure 19 | In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for High experience. | p. 18 ✓ “Subjective trust in the AI by explanation type and Experience level.” |
| est147 | T2 | T4 vs C4 | out4 | High experience |  | ai_variant |  | Figure 16, Figure 19 | In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for High experience. | p. 18 ✓ “Subjective trust in the AI by explanation type and Experience level.” |
| est148 | T2 | T4 vs T3 | out4 | High experience |  | ai_variant |  | Figure 16, Figure 19 | In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for High experience. | p. 18 ✓ “Subjective trust in the AI by explanation type and Experience level.” |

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
- p. 17 ✓ “First, as shown in Figure 15, we found that participants given visual-based explanations had signifcantly higher reliance on the AI as a whole compared to participants not given explanations at all (? = .0232 after correction for multiple comparisons).” — Statistical significance of reliance for visual-based explanations

## c. The estimates mapped to the estimands

### est1 — In Sentiment Analysis, Unexplained AI versus No AI on Accuracy.

*No estimate mapped.*

### est2 — In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy.

*No estimate mapped.*

### est3 — In Sentiment Analysis, Dense Explanation versus No AI on Accuracy.

*No estimate mapped.*

### est4 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy.

*No estimate mapped.*

### est5 — In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Low openness.

*No estimate mapped.*

### est6 — In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Low openness.

*No estimate mapped.*

### est7 — In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Low openness.

*No estimate mapped.*

### est8 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Low openness.

*No estimate mapped.*

### est9 — In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Medium openness.

*No estimate mapped.*

### est10 — In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Medium openness.

*No estimate mapped.*

### est11 — In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Medium openness.

*No estimate mapped.*

### est12 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Medium openness.

*No estimate mapped.*

### est13 — In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for High openness.

*No estimate mapped.*

### est14 — In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for High openness.

*No estimate mapped.*

### est15 — In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for High openness.

*No estimate mapped.*

### est16 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for High openness.

*No estimate mapped.*

### est17 — In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Low NFC.

*No estimate mapped.*

### est18 — In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Low NFC.

*No estimate mapped.*

### est19 — In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Low NFC.

*No estimate mapped.*

### est20 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Low NFC.

*No estimate mapped.*

### est21 — In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Medium NFC.

*No estimate mapped.*

### est22 — In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Medium NFC.

*No estimate mapped.*

### est23 — In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Medium NFC.

*No estimate mapped.*

### est24 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Medium NFC.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est24_text | main | text | Difference in means |  |  |  |  |  |  |  | 1.8 | 1.8 | mean_difference | percentage points |  |  |  |  |  |  | p. 5 ✓ “Medium-NFC participants only perform 1.8 percentage points better with denser explanations compared to sparser ones” |  |

*Why est24_text is the main estimate:* Only estimate available

### est25 — In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for High NFC.

*No estimate mapped.*

### est26 — In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for High NFC.

*No estimate mapped.*

### est27 — In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for High NFC.

*No estimate mapped.*

### est28 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for High NFC.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est28_text | main | text | Difference in means |  |  |  |  |  |  |  | 4 | 4 | mean_difference | percentage points |  |  |  |  |  |  | p. 5 ✓ “Medium-NFC participants only perform 1.8 percentage points better with denser explanations compared to sparser ones, and this efect fips to a gap of 4 percentage point for high NFC users in favor of sparser explanations.” |  |

*Why est28_text is the main estimate:* Only estimate available

### est29 — In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Low experience.

*No estimate mapped.*

### est30 — In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Low experience.

*No estimate mapped.*

### est31 — In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Low experience.

*No estimate mapped.*

### est32 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Low experience.

*No estimate mapped.*

### est33 — In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for Medium experience.

*No estimate mapped.*

### est34 — In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for Medium experience.

*No estimate mapped.*

### est35 — In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for Medium experience.

*No estimate mapped.*

### est36 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for Medium experience.

*No estimate mapped.*

### est37 — In Sentiment Analysis, Unexplained AI versus No AI on Accuracy, for High experience.

*No estimate mapped.*

### est38 — In Sentiment Analysis, Sparse Explanation versus No AI on Accuracy, for High experience.

*No estimate mapped.*

### est39 — In Sentiment Analysis, Dense Explanation versus No AI on Accuracy, for High experience.

*No estimate mapped.*

### est40 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for High experience.

*No estimate mapped.*

### est41 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for by Openness score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est41_tab1 | main | Table 1, col Coef., row Interaction | Linear regression of accuracy on openness score, explanation type, and their interaction |  |  |  |  |  |  |  | -0.0040 | -0.004 | interaction | outcome_units | 0.008 |  | 0.694 |  | -0.509 |  | p. 14 ✓ “Interaction −0.004 0.008 −0.020 0.012 .612” | p. 5 ✓ “which show no signifcant interaction efect between openness and explanation density on performance (? = .694).” |
| est41_tab7 | robustness | Table 7, col Estimate, row Interaction | Linear regression of accuracy on openness score, explanation type, and their interaction (extended results) |  |  |  |  |  |  | 186 | −0.004 | -0.004 | interaction | outcome_units | 0.008 | [-0.02, 0.012] | 0.612 | .612 |  |  | p. 14 ✓ “Interaction \| −0.004 \| 0.008 \| −0.020 \| 0.012 \| .612” |  |

*Why est41_tab1 is the main estimate:* Main text table presenting the primary regression for this hypothesis.

### est42 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for by NFC score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est42_tab2 | main | Table 2, col Coef., row Interaction | Linear regression of accuracy on NFC score, explanation type, and their interaction |  |  |  |  |  |  |  | -0.0316 | -0.0316 | interaction | outcome_units | 0.015 |  | 0.017 | 0.017 | -2.141 |  | p. 5 ✓ “Interaction \| -0.0316 \| 0.015 \| -2.141 \| 0.017” | p. 5 ✓ “there is a statistical signifcant interaction between need for cognition and explanation (? = 0.017).” |
| est42_tab8 | robustness | Table 8, col Estimate, row Interaction | Linear regression of accuracy on NFC score, explanation type, and their interaction (extended results) |  |  |  |  |  |  | 186 | −0.032 | -0.032 | interaction | outcome_units | 0.015 | [-0.061, -0.002] | 0.034 | .034 |  |  | p. 14 ✓ “Interaction \| −0.032 \| 0.015 \| −0.061 \| −0.002 \| .034” |  |

*Why est42_tab2 is the main estimate:* Main text table presenting the primary regression for this hypothesis.

### est43 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for by Experience score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est43_tab3 | main | Table 3, col Coef., row Interaction | Linear regression of accuracy on experience score, explanation type, and their interaction |  |  |  |  |  |  |  | -0.0116 | -0.0116 | interaction | outcome_units | 0.009 |  | 0.103 | 0.103 | -1.272 |  | p. 5 ✓ “Interaction \| -0.0116 \| 0.009 \| -1.272 \| 0.103” | p. 5 ✓ “our test shown in Table 3 does not reveal a statistically signifcant efect for the interaction terms between experience and explanation types (? = 0.103).” |
| est43_tab9 | robustness | Table 9, col Estimate, row Interaction | Linear regression of accuracy on experience score, explanation type, and their interaction (extended results) |  |  |  |  |  |  | 186 | −0.012 | -0.012 | interaction | outcome_units | 0.009 | [-0.03, 0.006] | 0.205 | .205 |  |  | p. 14 ✓ “Interaction \| −0.012 \| 0.009 \| −0.030 \| 0.006 \| .205” |  |

*Why est43_tab3 is the main estimate:* Main text table presenting the primary regression for this hypothesis.

### est44 — In Sentiment Analysis, Dense Explanation versus Sparse Explanation on Accuracy, for High experience vs not-high experience.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est44_tab10 | main | Table 10, col Estimate, row Interaction | Exploratory linear regression of accuracy on binary thresholded experience, explanation type, and their interaction |  |  |  |  |  |  | 186 | −0.060 | -0.06 | interaction | outcome_units | 0.028 | [-0.116, -0.004] | 0.036 | .036 |  |  | p. 14 ✓ “Interaction \| −0.060 \| 0.028 \| −0.116 \| −0.004 \| .036” | p. 6 ✓ “When grouping participants into two categories—high-experience (top tercile) and not-high-experience—we observed a statistically signifcant interaction efect (? = 0.018).” |

*Why est44_tab10 is the main estimate:* The only table presenting the regression for this exploratory estimand.

### est45 — In Geography Guessing, Unexplained AI versus No AI on Accuracy.

*No estimate mapped.*

### est46 — In Geography Guessing, Text-Based Explanation versus No AI on Accuracy.

*No estimate mapped.*

### est47 — In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy.

*No estimate mapped.*

### est48 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est48_text | main | text | Per-arm mean accuracy |  | 73.7 |  |  | 70.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “those given visual-based explanations achieved 70.5% accuracy, and those given text-based explanations achieved 73.7% accuracy.” |  |

*Why est48_text is the main estimate:* The only estimate for this estimand, derived from per-arm levels reported in the text.

### est49 — In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Low openness.

*No estimate mapped.*

### est50 — In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Low openness.

*No estimate mapped.*

### est51 — In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Low openness.

*No estimate mapped.*

### est52 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Low openness.

*No estimate mapped.*

### est53 — In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Medium openness.

*No estimate mapped.*

### est54 — In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Medium openness.

*No estimate mapped.*

### est55 — In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Medium openness.

*No estimate mapped.*

### est56 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Medium openness.

*No estimate mapped.*

### est57 — In Geography Guessing, Unexplained AI versus No AI on Accuracy, for High openness.

*No estimate mapped.*

### est58 — In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for High openness.

*No estimate mapped.*

### est59 — In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for High openness.

*No estimate mapped.*

### est60 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for High openness.

*No estimate mapped.*

### est61 — In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Low NFC.

*No estimate mapped.*

### est62 — In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Low NFC.

*No estimate mapped.*

### est63 — In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Low NFC.

*No estimate mapped.*

### est64 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Low NFC.

*No estimate mapped.*

### est65 — In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Medium NFC.

*No estimate mapped.*

### est66 — In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Medium NFC.

*No estimate mapped.*

### est67 — In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Medium NFC.

*No estimate mapped.*

### est68 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Medium NFC.

*No estimate mapped.*

### est69 — In Geography Guessing, Unexplained AI versus No AI on Accuracy, for High NFC.

*No estimate mapped.*

### est70 — In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for High NFC.

*No estimate mapped.*

### est71 — In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for High NFC.

*No estimate mapped.*

### est72 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for High NFC.

*No estimate mapped.*

### est73 — In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Low experience.

*No estimate mapped.*

### est74 — In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Low experience.

*No estimate mapped.*

### est75 — In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Low experience.

*No estimate mapped.*

### est76 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Low experience.

*No estimate mapped.*

### est77 — In Geography Guessing, Unexplained AI versus No AI on Accuracy, for Medium experience.

*No estimate mapped.*

### est78 — In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for Medium experience.

*No estimate mapped.*

### est79 — In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for Medium experience.

*No estimate mapped.*

### est80 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for Medium experience.

*No estimate mapped.*

### est81 — In Geography Guessing, Unexplained AI versus No AI on Accuracy, for High experience.

*No estimate mapped.*

### est82 — In Geography Guessing, Text-Based Explanation versus No AI on Accuracy, for High experience.

*No estimate mapped.*

### est83 — In Geography Guessing, Visual-Based Explanation versus No AI on Accuracy, for High experience.

*No estimate mapped.*

### est84 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for High experience.

*No estimate mapped.*

### est85 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for by Openness score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est85_tab4 | main | Table 4, col Coef., row Interaction | Multiple linear regression with interaction |  | 0.6674 |  |  |  |  |  | -0.0346 | -0.0346 | interaction | proportion | 0.019 |  | 0.0313 | 0.0313 | -1.863 |  | p. 9 ✓ “Interaction \| -0.0346 \| 0.019 \| -1.863 \| 0.0313” | p. 9 ✓ “This observation is confrmed by a linear regression analysis as show in Table 4, which reveals a signifcant interaction efect between openness and explanation type on performance (? = .0313).” |
| est85_tab11 | robustness | Table 11, col Estimate, row Interaction | Multiple linear regression extended results |  | 0.667 |  |  |  |  | 3448 | −0.035 | -0.035 | interaction | proportion | 0.019 | [-0.071, 0.002] | 0.063 | .063 |  |  | p. 14 ✓ “Interaction \| −0.035 \| 0.019 \| −0.071 \| 0.002 \| .063” |  |

*Why est85_tab4 is the main estimate:* Main results table reported in the text for this interaction.

### est86 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for by NFC score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est86_tab5 | main | Table 5, col Coef., row Interaction | Multiple linear regression with interaction |  | 0.7005 |  |  |  |  |  | 0.0006 | 0.0006 | interaction | proportion | 0.02 |  | 0.4892 | 0.4892 | 0.027 |  | p. 9 ✓ “Interaction \| 0.0006 \| 0.020 \| 0.027 \| 0.4892” | p. 10 ✓ “the interaction term in our multiple linear regression shown in Table 5 is not statistically signifcant (? = 0.4892).” |
| est86_tab12 | robustness | Table 12, col Estimate, row Interaction | Multiple linear regression extended results |  | 0.701 |  |  |  |  | 3448 | 0.001 | 0.001 | interaction | proportion | 0.02 | [-0.039, 0.041] | 0.978 | .978 |  |  | p. 14 ✓ “Interaction \| 0.001 \| 0.020 \| −0.039 \| 0.041 \| .978” |  |

*Why est86_tab5 is the main estimate:* Main results table reported in the text for this interaction.

### est87 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for by Experience score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est87_tab6 | main | Table 6, col Coef., row Interaction | Multiple linear regression with interaction |  | 0.7884 |  |  |  |  |  | 0.0208 | 0.0208 | interaction | proportion | 0.014 |  | 0.0693 | 0.0693 | 1.481 |  | p. 9 ✓ “Interaction \| 0.0208 \| 0.014 \| 1.481 \| 0.0693” | p. 10 ✓ “our test shown in Table 6 does not reveal a statistically signifcant efect for the interaction terms between experience and explanation types (? = 0.0693).” |
| est87_tab13 | robustness | Table 13, col Estimate, row Interaction | Multiple linear regression extended results |  | 0.788 |  |  |  |  | 3448 | 0.021 | 0.021 | interaction | proportion | 0.014 | [-0.007, 0.048] | 0.139 | .139 |  |  | p. 14 ✓ “Interaction \| 0.021 \| 0.014 \| −0.007 \| 0.048 \| .139” |  |

*Why est87_tab6 is the main estimate:* Main results table reported in the text for this interaction.

### est88 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Accuracy, for High experience vs not-high experience.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est88_tab14 | main | Table 14, col Estimate, row Interaction | Multiple linear regression with thresholding into experience bins |  | 0.748 |  |  |  |  | 3448 | 0.084 | 0.084 | interaction | proportion | 0.037 | [0.01, 0.157] | 0.026 | .026 |  |  | p. 15 ✓ “Interaction \| 0.084 \| 0.037 \| 0.010 \| 0.157 \| .026” | p. 10 ✓ “We found a statistically signifcant interaction efect in this regression ( ? = 0.0128).” |

*Why est88_tab14 is the main estimate:* Only estimate reported for the thresholded analysis.

### est89 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance.

*No estimate mapped.*

### est90 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est90_text | main | text | Difference in means (post hoc test) |  |  |  |  |  |  |  |  |  | mean_difference | proportion |  |  | 0.0232 | .0232 |  |  | p. 17 ✓ “First, as shown in Figure 15, we found that participants given visual-based explanations had signifcantly higher reliance on the AI as a whole compared to participants not given explanations at all (? = .0232 after correction for multiple comparisons).” |  |

*Why est90_text is the main estimate:* Only statistical estimate reported for this comparison.

### est91 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance.

*No estimate mapped.*

### est92 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Low openness.

*No estimate mapped.*

### est93 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Low openness.

*No estimate mapped.*

### est94 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Low openness.

*No estimate mapped.*

### est95 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Medium openness.

*No estimate mapped.*

### est96 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium openness.

*No estimate mapped.*

### est97 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Medium openness.

*No estimate mapped.*

### est98 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for High openness.

*No estimate mapped.*

### est99 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for High openness.

*No estimate mapped.*

### est100 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for High openness.

*No estimate mapped.*

### est101 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Low NFC.

*No estimate mapped.*

### est102 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Low NFC.

*No estimate mapped.*

### est103 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Low NFC.

*No estimate mapped.*

### est104 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Medium NFC.

*No estimate mapped.*

### est105 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium NFC.

*No estimate mapped.*

### est106 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Medium NFC.

*No estimate mapped.*

### est107 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for High NFC.

*No estimate mapped.*

### est108 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for High NFC.

*No estimate mapped.*

### est109 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for High NFC.

*No estimate mapped.*

### est110 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Low experience.

*No estimate mapped.*

### est111 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Low experience.

*No estimate mapped.*

### est112 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Low experience.

*No estimate mapped.*

### est113 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for Medium experience.

*No estimate mapped.*

### est114 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for Medium experience.

*No estimate mapped.*

### est115 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for Medium experience.

*No estimate mapped.*

### est116 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Reliance, for High experience.

*No estimate mapped.*

### est117 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Reliance, for High experience.

*No estimate mapped.*

### est118 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Reliance, for High experience.

*No estimate mapped.*

### est119 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust.

*No estimate mapped.*

### est120 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust.

*No estimate mapped.*

### est121 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust.

*No estimate mapped.*

### est122 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Low openness.

*No estimate mapped.*

### est123 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Low openness.

*No estimate mapped.*

### est124 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Low openness.

*No estimate mapped.*

### est125 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Medium openness.

*No estimate mapped.*

### est126 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Medium openness.

*No estimate mapped.*

### est127 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Medium openness.

*No estimate mapped.*

### est128 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for High openness.

*No estimate mapped.*

### est129 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for High openness.

*No estimate mapped.*

### est130 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for High openness.

*No estimate mapped.*

### est131 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Low NFC.

*No estimate mapped.*

### est132 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Low NFC.

*No estimate mapped.*

### est133 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Low NFC.

*No estimate mapped.*

### est134 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Medium NFC.

*No estimate mapped.*

### est135 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Medium NFC.

*No estimate mapped.*

### est136 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Medium NFC.

*No estimate mapped.*

### est137 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for High NFC.

*No estimate mapped.*

### est138 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for High NFC.

*No estimate mapped.*

### est139 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for High NFC.

*No estimate mapped.*

### est140 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Low experience.

*No estimate mapped.*

### est141 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Low experience.

*No estimate mapped.*

### est142 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Low experience.

*No estimate mapped.*

### est143 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for Medium experience.

*No estimate mapped.*

### est144 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for Medium experience.

*No estimate mapped.*

### est145 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for Medium experience.

*No estimate mapped.*

### est146 — In Geography Guessing, Text-Based Explanation versus Unexplained AI on Subjective trust, for High experience.

*No estimate mapped.*

### est147 — In Geography Guessing, Visual-Based Explanation versus Unexplained AI on Subjective trust, for High experience.

*No estimate mapped.*

### est148 — In Geography Guessing, Visual-Based Explanation versus Text-Based Explanation on Subjective trust, for High experience.

*No estimate mapped.*

### Estimands without a number

- est1: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est2: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est3: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est4: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est5: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est6: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est7: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est8: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est9: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est10: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est11: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est12: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est13: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est14: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est15: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est16: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est17: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est18: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est19: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est20: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est21: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est22: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est23: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est25: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est26: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est27: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est29: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est30: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est31: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est32: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est33: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est34: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est35: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est36: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est37: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est38: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est39: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est40: The exhibit is a bar chart with no numbers printed and the text provides no exact estimates.
- est45: Figure 7 is a bar chart with no printed numbers, and the text does not supply the No AI reference arm accuracy needed to form an estimate.
- est46: Figure 7 is a bar chart with no printed numbers, and the text does not supply the No AI reference arm accuracy needed to form an estimate.
- est47: Figure 7 is a bar chart with no printed numbers, and the text does not supply the No AI reference arm accuracy needed to form an estimate.
- est49: Figure 12 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est50: Figure 12 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est51: Figure 12 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est52: Figures 8 and 12 are bar charts with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est53: Figure 12 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est54: Figure 12 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est55: Figure 12 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est56: Figures 8 and 12 are bar charts with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est57: Figure 12 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est58: Figure 12 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est59: Figure 12 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est60: Figures 8 and 12 are bar charts with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est61: Figure 13 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est62: Figure 13 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est63: Figure 13 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est64: Figures 8 and 13 are bar charts with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est65: Figure 13 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est66: Figure 13 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est67: Figure 13 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est68: Figures 8 and 13 are bar charts with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est69: Figure 13 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est70: Figure 13 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est71: Figure 13 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est72: Figures 8 and 13 are bar charts with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est73: Figure 14 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est74: Figure 14 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est75: Figure 14 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est76: Figures 8 and 14 are bar charts with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est77: Figure 14 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est78: Figure 14 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est79: Figure 14 is a bar chart with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est80: Figures 8 and 14 are bar charts with no printed numbers, and the text provides no numerical estimates for this subgroup.
- est81: Figure 14 is a bar chart without printed numbers.
- est82: Figure 14 is a bar chart without printed numbers.
- est83: Figure 14 is a bar chart without printed numbers.
- est84: Figure 14 and Figure 8 are bar charts without printed numbers.
- est89: Figure 15 and Figure 21 are bar charts without printed numbers.
- est91: Figure 15 and Figure 21 are bar charts without printed numbers.
- est92: Figure 22 is a bar chart without printed numbers.
- est93: Figure 22 is a bar chart without printed numbers.
- est94: Figure 22 is a bar chart without printed numbers.
- est95: Figure 22 is a bar chart without printed numbers.
- est96: Figure 22 is a bar chart without printed numbers.
- est97: Figure 22 is a bar chart without printed numbers.
- est98: Figure 22 is a bar chart without printed numbers.
- est99: Figure 22 is a bar chart without printed numbers.
- est100: Figure 22 is a bar chart without printed numbers.
- est101: Figure 24 is a bar chart without printed numbers.
- est102: Figure 24 is a bar chart without printed numbers.
- est103: Figure 24 is a bar chart without printed numbers.
- est104: Figure 24 is a bar chart without printed numbers.
- est105: Figure 24 is a bar chart without printed numbers.
- est106: Figure 24 is a bar chart without printed numbers.
- est107: Figure 24 is a bar chart without printed numbers.
- est108: Figure 24 is a bar chart without printed numbers.
- est109: Figure 24 is a bar chart without printed numbers.
- est110: Figure 23 is a bar chart without printed numbers.
- est111: Figure 23 is a bar chart without printed numbers.
- est112: Figure 23 is a bar chart without printed numbers.
- est113: Figure 23 is a bar chart without printed numbers.
- est114: Figure 23 is a bar chart without printed numbers.
- est115: Figure 23 is a bar chart without printed numbers.
- est116: Figure 23 is a bar chart without printed numbers.
- est117: Figure 23 is a bar chart without printed numbers.
- est118: Figure 23 is a bar chart without printed numbers.
- est119: Figure 17 is a bar chart without printed numbers.
- est120: Figure 17 is a bar chart without printed numbers.
- est121: Figure 17 is a bar chart with no numbers printed.
- est122: Figures 16 and 18 are bar charts with no numbers printed.
- est123: Figures 16 and 18 are bar charts with no numbers printed.
- est124: Figures 16 and 18 are bar charts with no numbers printed.
- est125: Figures 16 and 18 are bar charts with no numbers printed.
- est126: Figures 16 and 18 are bar charts with no numbers printed.
- est127: Figures 16 and 18 are bar charts with no numbers printed.
- est128: Figures 16 and 18 are bar charts with no numbers printed.
- est129: Figures 16 and 18 are bar charts with no numbers printed.
- est130: Figures 16 and 18 are bar charts with no numbers printed.
- est131: The text reports a p-value for the comparison but no effect size or means.
- est132: Figures 16 and 20 are bar charts with no numbers printed.
- est133: Figures 16 and 20 are bar charts with no numbers printed.
- est134: Figures 16 and 20 are bar charts with no numbers printed.
- est135: Figures 16 and 20 are bar charts with no numbers printed.
- est136: Figures 16 and 20 are bar charts with no numbers printed.
- est137: Figures 16 and 20 are bar charts with no numbers printed.
- est138: Figures 16 and 20 are bar charts with no numbers printed.
- est139: Figures 16 and 20 are bar charts with no numbers printed.
- est140: Figures 16 and 19 are bar charts with no numbers printed.
- est141: Figures 16 and 19 are bar charts with no numbers printed.
- est142: Figures 16 and 19 are bar charts with no numbers printed.
- est143: Figures 16 and 19 are bar charts with no numbers printed.
- est144: Figures 16 and 19 are bar charts with no numbers printed.
- est145: Figures 16 and 19 are bar charts with no numbers printed.
- est146: The text reports a p-value for the comparison but no effect size or means.
- est147: The text describes the comparison but reports no numbers for it.
- est148: Figures 16 and 19 are bar charts with no numbers printed.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, row Exp. Type, column Coef.: effect of dense vs sparse explanation for openness=0
- Table 2, row Exp. Type, column Coef.: effect of dense vs sparse explanation for NFC=0
- Table 3, row Exp. Type, column Coef.: effect of dense vs sparse explanation for experience=0
- Table 4, row Exp. Type, column Coef.: effect of visual vs text explanation for openness=0
- Table 5, row Exp. Type, column Coef.: effect of visual vs text explanation for NFC=0
- Table 6, row Exp. Type, column Coef.: effect of visual vs text explanation for experience=0
- Table 7, row Long Explanation, column Estimate: effect of dense vs sparse explanation for openness=0
- Table 8, row Long Explanation, column Estimate: effect of dense vs sparse explanation for NFC=0
- Table 9, row Long Explanation, column Estimate: effect of dense vs sparse explanation for experience=0
- Table 10, row Long Explanation, column Estimate: effect of dense vs sparse explanation for not-high experience
- Table 11, row Treatment, column Estimate: effect of visual vs text explanation for openness=0
- Table 12, row Treatment, column Estimate: effect of visual vs text explanation for NFC=0
- Table 13, row Treatment, column Estimate: effect of visual vs text explanation for experience=0
- Table 14, row Treatment, column Estimate: effect of visual vs text explanation for not-high experience
- text, page 9: effect of any explanation vs no AI on geography guessing accuracy

*Pass c was asked in 4 request(s) of 40, 40, 40, 28 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 400 (p. 2 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| preregistration_id | "https://osf.io/4j5cd/?view_only=55e3c35e986b483caf8421c4dad8b1b3" (p. 3 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 5 ✗) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "Two pre-registered experiments with N=400 participants each (Sentiment Analysis and Geography-guessing)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Sentiment Analysis" |
| task_label | "evaluating_classifying" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "IMDB dataset sentiment classification task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "participants from Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 100 (p. 4 ✓) |
| arm_description | "No AI assistance" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Unexplained AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 3 ✓) |
| sample_population | "participants from Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 100 (p. 4 ✓) |
| arm_description | "AI recommendations without explanations" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "BERT" (p. 4 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Sparse Explanation" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "participants from Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 100 (p. 4 ✓) |
| arm_description | "AI recommendations with sparse LIME explanations" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "BERT" (p. 4 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Dense Explanation" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "participants from Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 100 (p. 4 ✓) |
| arm_description | "AI recommendations with dense LIME explanations" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "BERT" (p. 4 ✓) |
| ai_role | "ai_advice" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Geography Guessing" |
| task_label | "evaluating_classifying" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 8 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Adapted from Geoguessr" |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "participants from Prolific" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 100 (p. 8 ✓) |
| arm_description | "No AI assistance" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Unexplained AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "participants from Prolific" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 100 (p. 8 ✓) |
| arm_description | "AI recommendations without explanations" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 7 ✓) |
| ai_role | "ai_advice" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Text-Based Explanation" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants from Prolific" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 100 (p. 8 ✓) |
| arm_description | "AI recommendations with textual explanations" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 7 ✓) |
| ai_role | "ai_advice" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Visual-Based Explanation" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants from Prolific" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 100 (p. 8 ✓) |
| arm_description | "AI recommendations with visual explanations (blue circles)" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 7 ✓) |
| ai_role | "ai_advice" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

2 task(s), 8 arm(s), 30 result row(s) (12 reference-arm rows, 24 marked main). Quotes found: 171/172.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 |  | Accuracy | Medium NFC |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Accuracy | Medium NFC |  | main | ✓ |  |  |  | 1.8 |  |  | text |
| T1 | T1 |  | Accuracy | High NFC |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Accuracy | High NFC |  | main | ✓ |  |  |  | 4 |  |  | text |
| T1 | T1 |  | Accuracy | by Openness score |  | reference | ✓ |  |  |  |  |  |  | Table 1, col Coef., row Interaction |
| T1 | T2 | T1 | Accuracy | by Openness score |  | main | ✓ |  |  |  | -0.0040 | 0.008 | 0.694 | Table 1, col Coef., row Interaction |
| T1 | T2 | T1 | Accuracy | by Openness score |  | robustness |  |  |  |  | −0.004 | 0.008 | 0.612 | Table 7, col Estimate, row Interaction |
| T1 | T1 |  | Accuracy | by NFC score |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Coef., row Interaction |
| T1 | T2 | T1 | Accuracy | by NFC score |  | main | ✓ |  |  |  | -0.0316 | 0.015 | 0.017 | Table 2, col Coef., row Interaction |
| T1 | T2 | T1 | Accuracy | by NFC score |  | robustness |  |  |  |  | −0.032 | 0.015 | 0.034 | Table 8, col Estimate, row Interaction |
| T1 | T1 |  | Accuracy | by Experience score |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Coef., row Interaction |
| T1 | T2 | T1 | Accuracy | by Experience score |  | main | ✓ |  |  |  | -0.0116 | 0.009 | 0.103 | Table 3, col Coef., row Interaction |
| T1 | T2 | T1 | Accuracy | by Experience score |  | robustness |  |  |  |  | −0.012 | 0.009 | 0.205 | Table 9, col Estimate, row Interaction |
| T1 | T1 |  | Accuracy | High experience vs not-high experience |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Estimate, row Interaction |
| T1 | T2 | T1 | Accuracy | High experience vs not-high experience |  | main | ✓ |  |  |  | −0.060 | 0.028 | 0.036 | Table 10, col Estimate, row Interaction |
| T2 | T3 |  | Accuracy | full sample |  | reference | ✓ |  | 73.7 |  |  |  |  | text |
| T2 | T4 | T3 | Accuracy | full sample |  | main | ✓ |  | 70.5 |  |  |  |  | text |
| T2 | T3 |  | Accuracy | by Openness score |  | reference | ✓ |  | 0.6674 |  |  |  |  | Table 4, col Coef., row Interaction |
| T2 | T4 | T3 | Accuracy | by Openness score |  | main | ✓ |  |  |  | -0.0346 | 0.019 | 0.0313 | Table 4, col Coef., row Interaction |
| T2 | T4 | T3 | Accuracy | by Openness score |  | robustness |  |  |  |  | −0.035 | 0.019 | 0.063 | Table 11, col Estimate, row Interaction |
| T2 | T3 |  | Accuracy | by NFC score |  | reference | ✓ |  | 0.7005 |  |  |  |  | Table 5, col Coef., row Interaction |
| T2 | T4 | T3 | Accuracy | by NFC score |  | main | ✓ |  |  |  | 0.0006 | 0.02 | 0.4892 | Table 5, col Coef., row Interaction |
| T2 | T4 | T3 | Accuracy | by NFC score |  | robustness |  |  |  |  | 0.001 | 0.02 | 0.978 | Table 12, col Estimate, row Interaction |
| T2 | T3 |  | Accuracy | by Experience score |  | reference | ✓ |  | 0.7884 |  |  |  |  | Table 6, col Coef., row Interaction |
| T2 | T4 | T3 | Accuracy | by Experience score |  | main | ✓ |  |  |  | 0.0208 | 0.014 | 0.0693 | Table 6, col Coef., row Interaction |
| T2 | T4 | T3 | Accuracy | by Experience score |  | robustness |  |  |  |  | 0.021 | 0.014 | 0.139 | Table 13, col Estimate, row Interaction |
| T2 | T3 |  | Accuracy | High experience vs not-high experience |  | reference | ✓ |  | 0.748 |  |  |  |  | Table 14, col Estimate, row Interaction |
| T2 | T4 | T3 | Accuracy | High experience vs not-high experience |  | main | ✓ |  |  |  | 0.084 | 0.037 | 0.026 | Table 14, col Estimate, row Interaction |
| T2 | C4 |  | Reliance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T4 | C4 | Reliance | full sample |  | main | ✓ |  |  |  |  |  | 0.0232 | text |

### Checks: 5 failing, 79 warnings

- **fail** `study.incentivized` quote_not_found: quote not found in the PDF text (p. 5): "At the conclusion of the 20 rounds, participants were paid a flat $1.70 for completing the task, plus $0.05 per correct "
- **fail** `tasks[1].results[2].stats:mean` number_not_in_quote: mean = 0.6674 does not appear in its quote
- **fail** `tasks[1].results[5].stats:mean` number_not_in_quote: mean = 0.7005 does not appear in its quote
- **fail** `tasks[1].results[8].stats:mean` number_not_in_quote: mean = 0.7884 does not appear in its quote
- **fail** `tasks[1].results[11].stats:mean` number_not_in_quote: mean = 0.748 does not appear in its quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 186 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 186 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 186 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 186 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 3448 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 3448 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 3448 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 3448 is on the cited page but not in the quote
- **warn** `tasks[0].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T1']
- **warn** `tasks[1].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T3']
- **warn** `estimates[est85_tab4]` number_not_in_source_row: mean_ref = 0.6674 is not in the cited row “Interaction” nor its SE row
- **warn** `estimates[est85_tab11]` number_not_in_source_row: mean_ref = 0.667 is not in the cited row “Interaction” nor its SE row
- **warn** `estimates[est86_tab5]` number_not_in_source_row: mean_ref = 0.7005 is not in the cited row “Interaction” nor its SE row
- **warn** `estimates[est86_tab12]` number_not_in_source_row: mean_ref = 0.701 is not in the cited row “Interaction” nor its SE row
- **warn** `estimates[est87_tab6]` number_not_in_source_row: mean_ref = 0.7884 is not in the cited row “Interaction” nor its SE row
- **warn** `estimates[est87_tab13]` number_not_in_source_row: mean_ref = 0.788 is not in the cited row “Interaction” nor its SE row
- **warn** `estimates[est88_tab14]` number_not_in_source_row: mean_ref = 0.748 is not in the cited row “Interaction” nor its SE row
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
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 8 of 8; outcomes 4 of 4
- estimands: 148 in both runs, 0 only here, 0 only in r2
- estimates: 18 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 8/8, arms 64/64
- design cells over 0 runs and the primary: 84 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also substitute_complement (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
