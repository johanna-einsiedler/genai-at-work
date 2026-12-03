# Split extraction, a trial — Augmenting Minds or Automating Skills: The Differential Role of Human Capital in Generative AI's Impact on Creative Tasks (nd22dca3fb8a)

Four passes run 2026-12-03 05:43 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 179,441 input and 149,497 output tokens, about $2.15. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment 1: Flash Fiction Writing | Participants wrote a flash fiction story of under 500 characters, which was then evaluated by members of the public. | 162 individuals, comprising university students and professionals across various industries in China. | p. 16 ✓ “one group used generative AI (GPT-4) to compose a flash-fiction of under 500 Chinese characters, while the other group completed the task without AI assistance.” |
| T2 | Experiment 2: Song Lyric Composition | Participants wrote song lyrics for a provided vocal melody and accompaniment. The lyrics were evaluated alone, and then recorded by professional singers and evaluated as complete songs. | 299 participants ranging from novices to experienced lyricists. | p. 23 ✓ “The participants were tasked with writing song lyrics, a key component of a song alongside vocal melodies and instrumental accompaniments.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (Experiment 1) | completed the task without AI assistance | university students and professionals across various industries in China |  |  | p. 16 ✓ “the other group completed the task without AI assistance.” |
| T1 | T1 |  |  | AI Assistance (Experiment 1) | used generative AI (GPT-4) to compose a flash-fiction of under 500 Chinese characters | university students and professionals across various industries in China |  |  | p. 16 ✓ “one group used generative AI (GPT-4) to compose a flash-fiction of under 500 Chinese characters” |
| C2 | T2 | yes | no_ai_concurrent | Control (Experiment 2) | composed lyrics without AI support | novices to experienced lyricists |  |  | p. 23 ✓ “a control group that composed lyrics without AI support.” |
| T2 | T2 |  |  | AI Assistance (Experiment 2) | an AI-assisted group | novices to experienced lyricists |  |  | p. 23 ✓ “randomly assigned to either an AI-assisted group” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_T1_Nov | Novelty of flash fiction | 1-10 rating | up | performance | rating | productivity_quality | output | evaluated by an online panel of raters based on the extent to which the story presented novel and distinctive ideas | p. 17 ✓ “Novelty was defined as the extent to which the story presented novel and distinctive ideas, reflecting originality and uniqueness.” |
| O_T1_Use | Usefulness of flash fiction | 1-10 rating | up | performance | rating | productivity_quality | output | evaluated by an online panel of raters based on the degree to which the story provoked thought and conveyed meaningful insights or lessons | p. 17 ✓ “Usefulness was defined as the degree to which the story provoked thought and conveyed meaningful insights or lessons, recognizing that its value may vary based on the context of the task.” |
| O_T1_Imp | Overall impression of flash fiction | 1-10 rating | up | performance | rating | productivity_quality | output | evaluated by an online panel of raters for overall enjoyment | p. 17 ✓ “To assess the quality of each story, we included an overall enjoyment rating from raters (ICC₂ = .89–.91) as an additional dimension.” |
| O_T2_Nov_L | Novelty of lyrics (lyrics only) | 1-10 rating | up | performance | rating | productivity_quality | output | evaluated by an online panel of raters independently of musical performance based on originality and unique expression | p. 24 ✓ “These raters rated each lyric on three dimensions: novelty (ICC₂ = .35–.52), defined as the originality and unique expression within the lyrics, including innovative rhetorical techniques and perspectives” |
| O_T2_Use_L | Usefulness of lyrics (lyrics only) | 1-10 rating | up | performance | rating | productivity_quality | output | evaluated by an online panel of raters based on emotional expression | p. 24 ✓ “usefulness (emotional expression; ICC₂ = .26–.41), referring to the extent to which the emotional content resonates with and engages the audience” |
| O_T2_Imp_L | Overall impression of lyrics (lyrics only) | 1-10 rating | up | performance | rating | productivity_quality | output | evaluated by an online panel of raters based on overall quality and impact | p. 24 ✓ “and overall impression (ICC₂ = .42–.59), which pertains to the overall quality and impact of the lyrics themselves.” |
| O_T2_Nov_S | Novelty of lyrics (complete songs) | 1-10 rating | up | performance | rating | productivity_quality | output | evaluated by an online panel of raters within a musical context maintaining the same criteria as lyrics only | p. 25 ✓ “An online panel of raters assessed the lyrics on the same two dimensions of novelty (ICC₂ = .85–.87) and usefulness (emotional appeal; ICC₂ = .78–.81), maintaining the same criteria.” |
| O_T2_Use_S | Usefulness of lyrics (complete songs) | 1-10 rating | up | performance | rating | productivity_quality | output | evaluated by an online panel of raters based on emotional appeal within a musical context | p. 25 ✓ “An online panel of raters assessed the lyrics on the same two dimensions of novelty (ICC₂ = .85–.87) and usefulness (emotional appeal; ICC₂ = .78–.81), maintaining the same criteria.” |
| O_T2_Imp_S | Overall impression of lyrics (complete songs) | 1-10 rating | up | performance | rating | productivity_quality | output | evaluated by an online panel of raters based on listener liking within a musical context | p. 25 ✓ “Additionally, raters evaluated their overall impression of the songs based on their liking as listeners (ICC₂ = .83–.85), reflecting the audience’s reception of the complete musical piece.” |
| O_Sim | Output similarity | cosine and L2 distance | neutral | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | assessed using textual analysis techniques (embedding) | p. 21 ✓ “we employed textual analysis techniques (embedding) to assess the similarity of the creative products.” |
| O_Own | Psychological ownership |  | up | subjective |  | secondary_outcome | worker | self-reported via a post-experiment survey capturing subjective perceptions | p. 21 ✓ “Results revealed that using AI significantly reduced participants’ psychological ownership of their creative products (b = -1.239, p = .001).” |
| O_CSE | Creative self-efficacy |  | up | subjective |  | secondary_outcome | worker | self-reported in the follow-up questionnaire | p. 29 ✓ “Different from Experiment 1, AI use in the second study also increases participants’ creative self-efficacy (b = 0.284, p = .014).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_T1_Nov | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for full sample. | p. 19 ✓ “In supporting Hypothesis 1, AI use was positively and significantly related to novelty (b = 0.403, p = .035), usefulness (b = 0.352, p = .032), and overall impression (b = 0.370, p = .015).” |
| E2 | T1 | T1 vs C | O_T1_Nov | higher education vs lower education |  | interaction |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for higher education vs lower education. | p. 19 ✓ “The interaction between AI use and education was found to be positive and significant for novelty (b = 0.480, p = .015) and approaching significance for overall impression” |
| E3 | T1 | T1 vs C | O_T1_Nov | high education |  | ai_vs_no_ai |  | Figure 4 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for high education. | p. 19 ✓ “Simple slope analysis revealed that, for individuals with high education, the positive effect of AI use on novelty was significant (b = 0.774, t(149) = 3.25, p = .001).” |
| E4 | T1 | T1 vs C | O_T1_Nov | low education |  | ai_vs_no_ai |  | Figure 4 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for low education. | p. 19 ✓ “Conversely, this effect was not significant for those with low education (b = -0.010, t(149) = -0.04, p = .968), as illustrated in Figure 4.” |
| E5 | T1 | T1 vs C | O_T1_Nov | higher IQ vs lower IQ |  | interaction |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for higher IQ vs lower IQ. | p. 20 ✓ “Similarly, the interaction between AI use and IQ was positive and significant for both novelty (b = 0.193, p = .008) and overall impression (b = 0.140, p = .041), and approaching significance for usefulness (b = 0.106, p = .060).” |
| E6 | T1 | T1 vs C | O_T1_Nov | high IQ |  | ai_vs_no_ai |  | Figure 5 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for high IQ. | p. 20 ✓ “Simple slope analysis confirmed a significant positive effect on novelty when IQ was high (b = 0.869, t(149) = 3.04, p = .003), while the effect was not significant when IQ was low (b = -0.147, t(149) = -0.62, p = .537), as shown in Figure 5.” |
| E7 | T1 | T1 vs C | O_T1_Nov | low IQ |  | ai_vs_no_ai |  | Figure 5 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for low IQ. | p. 20 ✓ “Simple slope analysis confirmed a significant positive effect on novelty when IQ was high (b = 0.869, t(149) = 3.04, p = .003), while the effect was not significant when IQ was low (b = -0.147, t(149) = -0.62, p = .537), as shown in Figure 5.” |
| E8 | T1 | T1 vs C | O_T1_Nov | higher specific human capital (writing) vs lower specific human capital (writing) |  | interaction |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for higher specific human capital (writing) vs lower specific human capital (writing). | p. 20 ✓ “Although the moderation effect on novelty was negative, it was not significant (b = -0.341, p = .169).” |
| E9 | T1 | T1 vs C | O_T1_Nov | high specific human capital (writing) |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for high specific human capital (writing). | p. 20 ✓ “Similar patterns were observed for novelty and overall impression.” |
| E10 | T1 | T1 vs C | O_T1_Nov | low specific human capital (writing) |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for low specific human capital (writing). | p. 20 ✓ “Similar patterns were observed for novelty and overall impression.” |
| E11 | T1 | T1 vs C | O_T1_Use | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for full sample. | p. 19 ✓ “In supporting Hypothesis 1, AI use was positively and significantly related to novelty (b = 0.403, p = .035), usefulness (b = 0.352, p = .032), and overall impression (b = 0.370, p = .015).” |
| E12 | T1 | T1 vs C | O_T1_Use | higher education vs lower education |  | interaction |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for higher education vs lower education. | p. 19 ✓ “In contrast, the moderation effect on usefulness was positive but not significant (b = 0.295, p = .118).” |
| E13 | T1 | T1 vs C | O_T1_Use | high education |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for high education. | p. 19 ✓ “A similar pattern emerged from the simple slope analysis for the usefulness and overall impression dimensions, as shown in the figures in the Appendix F.” |
| E14 | T1 | T1 vs C | O_T1_Use | low education |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for low education. | p. 19 ✓ “A similar pattern emerged from the simple slope analysis for the usefulness and overall impression dimensions, as shown in the figures in the Appendix F.” |
| E15 | T1 | T1 vs C | O_T1_Use | higher IQ vs lower IQ |  | interaction |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for higher IQ vs lower IQ. | p. 20 ✓ “Similarly, the interaction between AI use and IQ was positive and significant for both novelty (b = 0.193, p = .008) and overall impression (b = 0.140, p = .041), and approaching significance for usefulness (b = 0.106, p = .060).” |
| E16 | T1 | T1 vs C | O_T1_Use | high IQ |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for high IQ. | p. 20 ✓ “Similar patterns were observed for the usefulness and overall impression dimensions, with detailed results available in the online Appendix F.” |
| E17 | T1 | T1 vs C | O_T1_Use | low IQ |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for low IQ. | p. 20 ✓ “Similar patterns were observed for the usefulness and overall impression dimensions, with detailed results available in the online Appendix F.” |
| E18 | T1 | T1 vs C | O_T1_Use | higher specific human capital (writing) vs lower specific human capital (writing) |  | interaction |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for higher specific human capital (writing) vs lower specific human capital (writing). | p. 20 ✓ “The interaction between AI use and specific human capital was negative and significant for usefulness (b = -0.600, p = .003) and overall impression (b = -0.404, p = .047)” |
| E19 | T1 | T1 vs C | O_T1_Use | high specific human capital (writing) |  | ai_vs_no_ai |  | Figure 6 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for high specific human capital (writing). | p. 20 ✓ “Further analysis revealed that for the usefulness dimension, the simple slope was positive and significantly when writing skills were low (b = 0.706, t(149) = 3.49, p = .001), but not significant when writing skills were high (b = -0.065, t(149) = -0.31, p = .758), as shown in Figure 6.” |
| E20 | T1 | T1 vs C | O_T1_Use | low specific human capital (writing) |  | ai_vs_no_ai |  | Figure 6 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for low specific human capital (writing). | p. 20 ✓ “Further analysis revealed that for the usefulness dimension, the simple slope was positive and significantly when writing skills were low (b = 0.706, t(149) = 3.49, p = .001), but not significant when writing skills were high (b = -0.065, t(149) = -0.31, p = .758), as shown in Figure 6.” |
| E21 | T1 | T1 vs C | O_T1_Imp | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for full sample. | p. 19 ✓ “In supporting Hypothesis 1, AI use was positively and significantly related to novelty (b = 0.403, p = .035), usefulness (b = 0.352, p = .032), and overall impression (b = 0.370, p = .015).” |
| E22 | T1 | T1 vs C | O_T1_Imp | higher education vs lower education |  | interaction |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for higher education vs lower education. | p. 19 ✓ “The interaction between AI use and education was found to be positive and significant for novelty (b = 0.480, p = .015) and approaching significance for overall impression (b = 0.309, p = .064)” |
| E23 | T1 | T1 vs C | O_T1_Imp | high education |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for high education. | p. 19 ✓ “A similar pattern emerged from the simple slope analysis for the usefulness and overall impression dimensions, as shown in the figures in the Appendix F.” |
| E24 | T1 | T1 vs C | O_T1_Imp | low education |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for low education. | p. 19 ✓ “A similar pattern emerged from the simple slope analysis for the usefulness and overall impression dimensions, as shown in the figures in the Appendix F.” |
| E25 | T1 | T1 vs C | O_T1_Imp | higher IQ vs lower IQ |  | interaction |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for higher IQ vs lower IQ. | p. 20 ✓ “Similarly, the interaction between AI use and IQ was positive and significant for both novelty (b = 0.193, p = .008) and overall impression (b = 0.140, p = .041), and approaching significance for usefulness (b = 0.106, p = .060).” |
| E26 | T1 | T1 vs C | O_T1_Imp | high IQ |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for high IQ. | p. 20 ✓ “Similar patterns were observed for the usefulness and overall impression dimensions, with detailed results available in the online Appendix F.” |
| E27 | T1 | T1 vs C | O_T1_Imp | low IQ |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for low IQ. | p. 20 ✓ “Similar patterns were observed for the usefulness and overall impression dimensions, with detailed results available in the online Appendix F.” |
| E28 | T1 | T1 vs C | O_T1_Imp | higher specific human capital (writing) vs lower specific human capital (writing) |  | interaction |  | Table 2 | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for higher specific human capital (writing) vs lower specific human capital (writing). | p. 20 ✓ “The interaction between AI use and specific human capital was negative and significant for usefulness (b = -0.600, p = .003) and overall impression (b = -0.404, p = .047)” |
| E29 | T1 | T1 vs C | O_T1_Imp | high specific human capital (writing) |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for high specific human capital (writing). | p. 20 ✓ “Similar patterns were observed for novelty and overall impression.” |
| E30 | T1 | T1 vs C | O_T1_Imp | low specific human capital (writing) |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for low specific human capital (writing). | p. 20 ✓ “Similar patterns were observed for novelty and overall impression.” |
| E31 | T1 | T1 vs C | O_Sim | full sample |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Output similarity, for full sample. | p. 21 ✓ “our findings showed no significant increase in similarity among AI-assisted outputs compared to those created independently” |
| E32 | T1 | T1 vs C | O_Own | full sample |  | ai_vs_no_ai |  |  | In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Psychological ownership, for full sample. | p. 21 ✓ “Results revealed that using AI significantly reduced participants’ psychological ownership of their creative products (b = -1.239, p = .001).” |
| E33 | T2 | T2 vs C2 | O_T2_Nov_L | full sample |  | ai_vs_no_ai |  | Table 4 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for full sample. | p. 26 ✓ “When evaluating lyrics alone, AI use did not significantly predict creativity.” |
| E34 | T2 | T2 vs C2 | O_T2_Nov_L | higher education vs lower education |  | interaction |  | Table 6 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for higher education vs lower education. | p. 26 ✓ “For lyrics ratings, the interaction between AI use and education was significant across all creativity dimensions: novelty (b = 0.407, p = .008)” |
| E35 | T2 | T2 vs C2 | O_T2_Nov_L | high education |  | ai_vs_no_ai |  | Figure 7 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for high education. | p. 26 ✓ “Simple slope analyses revealed that for individuals with high education, AI use positively influenced novelty (b = 0.389, t(308) = 2.49, p = .013; see Figure 7)” |
| E36 | T2 | T2 vs C2 | O_T2_Nov_L | low education |  | ai_vs_no_ai |  | Figure 7 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for low education. | p. 27 ✓ “For those with low education, the effects of AI use were negative but not significant across all dimensions.” |
| E37 | T2 | T2 vs C2 | O_T2_Nov_L | higher IQ vs lower IQ |  | interaction |  | Table 7 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for higher IQ vs lower IQ. | p. 27 ✓ “The interactions were not statistically significant for any creativity dimensions in either lyrics ratings or complete songs.” |
| E38 | T2 | T2 vs C2 | O_T2_Nov_L | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | interaction |  | Table 8 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for higher specific human capital (lyrics) vs lower specific human capital (lyrics). | p. 27 ✓ “For lyrics ratings, the interaction between AI use and specific human capital was significantly negative for novelty (b = -0.391, p = .017)” |
| E39 | T2 | T2 vs C2 | O_T2_Nov_L | high specific human capital (lyrics) |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for high specific human capital (lyrics). | p. 28 ✓ “Conversely, for those with high specific human capital, the effects of AI use on creativity were negative but not statistically significant across all dimensions.” |
| E40 | T2 | T2 vs C2 | O_T2_Nov_L | low specific human capital (lyrics) |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for low specific human capital (lyrics). | p. 27 ✓ “Simple slope analyses showed that for individuals with low specific human capital, AI use positively influenced creativity” |
| E41 | T2 | T2 vs C2 | O_T2_Use_L | full sample |  | ai_vs_no_ai |  | Table 4 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for full sample. | p. 26 ✓ “When evaluating lyrics alone, AI use did not significantly predict creativity.” |
| E42 | T2 | T2 vs C2 | O_T2_Use_L | higher education vs lower education |  | interaction |  | Table 6 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for higher education vs lower education. | p. 26 ✓ “For lyrics ratings, the interaction between AI use and education was significant across all creativity dimensions” |
| E43 | T2 | T2 vs C2 | O_T2_Use_L | high education |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for high education. | p. 27 ✓ “usefulness (b = 0.333, t(308) = 2.22, p = .027)” |
| E44 | T2 | T2 vs C2 | O_T2_Use_L | low education |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for low education. | p. 27 ✓ “For those with low education, the effects of AI use were negative but not significant across all dimensions.” |
| E45 | T2 | T2 vs C2 | O_T2_Use_L | higher IQ vs lower IQ |  | interaction |  | Table 7 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for higher IQ vs lower IQ. | p. 27 ✓ “The interactions were not statistically significant for any creativity dimensions in either lyrics ratings or complete songs.” |
| E46 | T2 | T2 vs C2 | O_T2_Use_L | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | interaction |  | Table 8 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for higher specific human capital (lyrics) vs lower specific human capital (lyrics). | p. 27 ✓ “and was approaching significance for usefulness (b = -0.327, p = .056)” |
| E47 | T2 | T2 vs C2 | O_T2_Use_L | high specific human capital (lyrics) |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for high specific human capital (lyrics). | p. 28 ✓ “Conversely, for those with high specific human capital, the effects of AI use on creativity were negative but not statistically significant across all dimensions.” |
| E48 | T2 | T2 vs C2 | O_T2_Use_L | low specific human capital (lyrics) |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for low specific human capital (lyrics). | p. 27 ✓ “Simple slope analyses showed that for individuals with low specific human capital, AI use positively influenced creativity” |
| E49 | T2 | T2 vs C2 | O_T2_Imp_L | full sample |  | ai_vs_no_ai |  | Table 4 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for full sample. | p. 26 ✓ “When evaluating lyrics alone, AI use did not significantly predict creativity.” |
| E50 | T2 | T2 vs C2 | O_T2_Imp_L | higher education vs lower education |  | interaction |  | Table 6 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for higher education vs lower education. | p. 26 ✓ “For lyrics ratings, the interaction between AI use and education was significant across all creativity dimensions” |
| E51 | T2 | T2 vs C2 | O_T2_Imp_L | high education |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for high education. | p. 27 ✓ “and overall impression (b = 0.461, t(308) = 2.93, p = .004).” |
| E52 | T2 | T2 vs C2 | O_T2_Imp_L | low education |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for low education. | p. 27 ✓ “For those with low education, the effects of AI use were negative but not significant across all dimensions.” |
| E53 | T2 | T2 vs C2 | O_T2_Imp_L | higher IQ vs lower IQ |  | interaction |  | Table 7 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for higher IQ vs lower IQ. | p. 27 ✓ “The interactions were not statistically significant for any creativity dimensions in either lyrics ratings or complete songs.” |
| E54 | T2 | T2 vs C2 | O_T2_Imp_L | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | interaction |  | Table 8 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for higher specific human capital (lyrics) vs lower specific human capital (lyrics). | p. 27 ✓ “and overall impression (b = -0.283, p = .091).” |
| E55 | T2 | T2 vs C2 | O_T2_Imp_L | high specific human capital (lyrics) |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for high specific human capital (lyrics). | p. 28 ✓ “Conversely, for those with high specific human capital, the effects of AI use on creativity were negative but not statistically significant across all dimensions.” |
| E56 | T2 | T2 vs C2 | O_T2_Imp_L | low specific human capital (lyrics) |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for low specific human capital (lyrics). | p. 27 ✓ “Simple slope analyses showed that for individuals with low specific human capital, AI use positively influenced creativity” |
| E57 | T2 | T2 vs C2 | O_T2_Nov_S | full sample |  | ai_vs_no_ai |  | Table 5 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for full sample. | p. 26 ✓ “In contrast, when assessing complete songs, AI use showed positive coefficients for novelty (b = 0.133, p = .061) and usefulness (b = 0.108, p = .075), though these effects did not reach statistical significance.” |
| E58 | T2 | T2 vs C2 | O_T2_Nov_S | higher education vs lower education |  | interaction |  | Table 6 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for higher education vs lower education. | p. 27 ✓ “In the context of complete songs, the interaction effects between AI use and education were positive but not statistically significant” |
| E59 | T2 | T2 vs C2 | O_T2_Nov_S | higher IQ vs lower IQ |  | interaction |  | Table 7 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for higher IQ vs lower IQ. | p. 27 ✓ “The interactions were not statistically significant for any creativity dimensions in either lyrics ratings or complete songs.” |
| E60 | T2 | T2 vs C2 | O_T2_Nov_S | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | interaction |  | Table 8 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for higher specific human capital (lyrics) vs lower specific human capital (lyrics). | p. 27 ✓ “Similarly, for complete songs, the interaction was significantly negative for novelty (b = -0.221, p = .029)” |
| E61 | T2 | T2 vs C2 | O_T2_Nov_S | high specific human capital (lyrics) |  | ai_vs_no_ai |  | Figure 8 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for high specific human capital (lyrics). | p. 28 ✓ “Conversely, for those with high specific human capital, the effects of AI use on creativity were negative but not statistically significant across all dimensions.” |
| E62 | T2 | T2 vs C2 | O_T2_Nov_S | low specific human capital (lyrics) |  | ai_vs_no_ai |  | Figure 8 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for low specific human capital (lyrics). | p. 27 ✓ “significantly for novelty (b = 0.264, t(308) = 2.76, p = .006; See Figure 8)” |
| E63 | T2 | T2 vs C2 | O_T2_Use_S | full sample |  | ai_vs_no_ai |  | Table 5 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for full sample. | p. 26 ✓ “In contrast, when assessing complete songs, AI use showed positive coefficients for novelty (b = 0.133, p = .061) and usefulness (b = 0.108, p = .075), though these effects did not reach statistical significance.” |
| E64 | T2 | T2 vs C2 | O_T2_Use_S | higher education vs lower education |  | interaction |  | Table 6 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for higher education vs lower education. | p. 27 ✓ “In the context of complete songs, the interaction effects between AI use and education were positive but not statistically significant” |
| E65 | T2 | T2 vs C2 | O_T2_Use_S | higher IQ vs lower IQ |  | interaction |  | Table 7 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for higher IQ vs lower IQ. | p. 27 ✓ “The interactions were not statistically significant for any creativity dimensions in either lyrics ratings or complete songs.” |
| E66 | T2 | T2 vs C2 | O_T2_Use_S | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | interaction |  | Table 8 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for higher specific human capital (lyrics) vs lower specific human capital (lyrics). | p. 27 ✓ “usefulness (b = -0.195, p = .017)” |
| E67 | T2 | T2 vs C2 | O_T2_Use_S | high specific human capital (lyrics) |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for high specific human capital (lyrics). | p. 28 ✓ “Conversely, for those with high specific human capital, the effects of AI use on creativity were negative but not statistically significant across all dimensions.” |
| E68 | T2 | T2 vs C2 | O_T2_Use_S | low specific human capital (lyrics) |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for low specific human capital (lyrics). | p. 27 ✓ “usefulness (b = 0.223, t(308) = 2.75, p = .006)” |
| E69 | T2 | T2 vs C2 | O_T2_Imp_S | full sample |  | ai_vs_no_ai |  | Table 5 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for full sample. | p. 26 ✓ “In contrast, when assessing complete songs, AI use showed positive coefficients for novelty (b = 0.133, p = .061) and usefulness (b = 0.108, p = .075), though these effects did not reach statistical significance.” |
| E70 | T2 | T2 vs C2 | O_T2_Imp_S | higher education vs lower education |  | interaction |  | Table 6 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for higher education vs lower education. | p. 27 ✓ “In the context of complete songs, the interaction effects between AI use and education were positive but not statistically significant” |
| E71 | T2 | T2 vs C2 | O_T2_Imp_S | higher IQ vs lower IQ |  | interaction |  | Table 7 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for higher IQ vs lower IQ. | p. 27 ✓ “The interactions were not statistically significant for any creativity dimensions in either lyrics ratings or complete songs.” |
| E72 | T2 | T2 vs C2 | O_T2_Imp_S | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | interaction |  | Table 8 | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for higher specific human capital (lyrics) vs lower specific human capital (lyrics). | p. 27 ✓ “and overall impression (b = -0.209, p = .014).” |
| E73 | T2 | T2 vs C2 | O_T2_Imp_S | high specific human capital (lyrics) |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for high specific human capital (lyrics). | p. 28 ✓ “Conversely, for those with high specific human capital, the effects of AI use on creativity were negative but not statistically significant across all dimensions.” |
| E74 | T2 | T2 vs C2 | O_T2_Imp_S | low specific human capital (lyrics) |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for low specific human capital (lyrics). | p. 27 ✓ “and overall impression (b = 0.211, t(308) = 2.568, p = .011) in the context of complete songs.” |
| E75 | T2 | T2 vs C2 | O_Sim | full sample |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Output similarity, for full sample. | p. 28 ✓ “showed increased similarity among AI-assisted outputs compared to those created without AI, remaining confusion about whether AI use homogenize the creative work (Cosine: b = 0.014, p = .008; L2 distance: b = -0.014, p = .007).” |
| E76 | T2 | T2 vs C2 | O_Own | full sample |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Psychological ownership, for full sample. | p. 29 ✓ “Results showed using AI significantly reduced participants’ psychological ownership to their creativity product (b = -1.124, p = .000).” |
| E77 | T2 | T2 vs C2 | O_CSE | full sample |  | ai_vs_no_ai |  |  | In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Creative self-efficacy, for full sample. | p. 29 ✓ “Different from Experiment 1, AI use in the second study also increases participants’ creative self-efficacy (b = 0.284, p = .014).” |

## b. The exhibits as printed

### Table 1 (p. 40) — Means, SDs, and Correlation of Studied Variables (Experiment 1)

Cells found on the page: 60/60 (table_cells).

| VARIABLES | Mean | SD | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 Novelty | 4.879 | 1.036 | - |  |  |  |  |  |  |  |  |  |  |  |  |
| 2 Usefulness | 4.799 | 0.940 | 0.744●●● | - |  |  |  |  |  |  |  |  |  |  |  |
| 3 Overall Impression | 4.912 | 0.918 | 0.870●●● | 0.881●●● | - |  |  |  |  |  |  |  |  |  |  |
| 4 Education | 4.586 | 0.816 | -0.086 | -0.086 | -0.155● | - |  |  |  |  |  |  |  |  |  |
| 5 IQ | 15.556 | 2.626 | -0.093 | -0.049 | -0.116 | 0.206●● | - |  |  |  |  |  |  |  |  |
| 6 Specific Human Capital | 3.269 | 0.643 | 0.008 | 0.040 | 0.016 | 0.065 | 0.031 | - |  |  |  |  |  |  |  |
| 7 Age | 26.272 | 5.622 | -0.117 | -0.124 | -0.186● | 0.305●●● | -0.144 | 0.024 | - |  |  |  |  |  |  |
| 8 Gender | 1.685 | 0.466 | -0.048 | -0.094 | -0.041 | 0.031 | -0.100 | 0.097 | -0.022 | - |  |  |  |  |  |
| 9 Openness | 3.854 | 0.607 | 0.053 | 0.072 | 0.042 | 0.098 | 0.008 | 0.364●●● | 0.019 | -0.032 | - |  |  |  |  |
| 10 AI Use Frequency | 2.204 | 1.458 | -0.104 | -0.114 | -0.132 | 0.191● | 0.329●●● | -0.016 | -0.135 | -0.042 | 0.041 | - |  |  |  |
| 11 Purpose for Experiment | 0.056 | 0.230 | 0.180● | 0.219●● | 0.189● | 0.024 | -0.124 | -0.207●● | -0.021 | -0.242●● | -0.103 | 0.059 | - |  |  |
| 12 Mind Perception | 3.983 | 0.827 | -0.176● | -0.096 | -0.125 | -0.019 | -0.003 | -0.010 | -0.036 | 0.010 | 0.050 | -0.020 | -0.011 | - |  |
| 13 AI Identification Ratio | 0.369 | 0.134 | -0.262●●● | -0.404●●● | -0.441●●● | -0.004 | -0.049 | -0.065 | 0.144 | -0.044 | -0.138 | -0.061 | -0.122 | 0.101 | - |

*Notes:* Notes. Female = 2, Male = 1. All p values in this table are two-tailed. ●●● p<0.001, ●● p<0.01, ● p<0.05.

### Table 2 (p. 41) — Regression Results (Experiment 1)

Cells found on the page: 60/60 (table_cells).

| VARIABLES | Model 1 Novelty | Model 1 Usefulness | Model 1 Overall Impression | Model 2a Novelty | Model 2a Usefulness | Model 2a Overall Impression | Model 2b Novelty | Model 2b Usefulness | Model 2b Overall Impression | Model 3 Novelty | Model 3 Usefulness | Model 3 Overall Impression |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI Use | 0.403● | 0.352● | 0.370● | 0.382● | 0.339● | 0.357● | 0.361● | 0.329● | 0.340● | 0.386● | 0.321● | 0.349● |
| AI Use (SE) | (0.19) | (0.16) | (0.15) | (0.19) | (0.16) | (0.15) | (0.18) | (0.16) | (0.15) | (0.19) | (0.16) | (0.15) |
| AI Use × Education |  |  |  | 0.480● | 0.295 | 0.309+ |  |  |  |  |  |  |
| AI Use × Education (SE) |  |  |  | (0.20) | (0.19) | (0.17) |  |  |  |  |  |  |
| AI Use × IQ |  |  |  |  |  |  | 0.193●● | 0.106+ | 0.140● |  |  |  |
| AI Use × IQ (SE) |  |  |  |  |  |  | (0.07) | (0.06) | (0.07) |  |  |  |
| AI Use × Specific Human Capital |  |  |  |  |  |  |  |  |  | -0.341 | -0.600●● | -0.404● |
| AI Use × Specific Human Capital (SE) |  |  |  |  |  |  |  |  |  | (0.25) | (0.20) | (0.20) |
| Education | -0.040 | -0.048 | -0.087 | -0.367● | -0.249 | -0.298● | -0.036 | -0.046 | -0.084 | -0.043 | -0.053 | -0.091 |
| Education (SE) | (0.11) | (0.09) | (0.08) | (0.17) | (0.17) | (0.14) | (0.10) | (0.09) | (0.08) | (0.11) | (0.08) | (0.08) |
| IQ | -0.019 | 0.000 | -0.025 | -0.020 | -0.000 | -0.025 | -0.164● | -0.079 | -0.130● | -0.021 | -0.003 | -0.027 |
| IQ (SE) | (0.04) | (0.03) | (0.03) | (0.04) | (0.03) | (0.03) | (0.07) | (0.05) | (0.06) | (0.04) | (0.03) | (0.03) |
| Specific Human Capital | -0.024 | 0.033 | -0.005 | -0.010 | 0.042 | 0.004 | -0.008 | 0.042 | 0.007 | 0.214 | 0.451●● | 0.276 |
| Specific Human Capital (SE) | (0.13) | (0.11) | (0.11) | (0.14) | (0.11) | (0.11) | (0.13) | (0.11) | (0.11) | (0.22) | (0.17) | (0.18) |
| Age | -0.016 | -0.010 | -0.019 | -0.018 | -0.012 | -0.020+ | -0.018 | -0.012 | -0.021+ | -0.018 | -0.014 | -0.021+ |
| Age (SE) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) |
| Gender | -0.039 | -0.131 | -0.056 | -0.015 | -0.116 | -0.041 | -0.057 | -0.141 | -0.069 | -0.001 | -0.064 | -0.011 |
| Gender (SE) | (0.17) | (0.15) | (0.13) | (0.17) | (0.15) | (0.13) | (0.17) | (0.15) | (0.13) | (0.17) | (0.14) | (0.13) |
| openness | 0.102 | 0.065 | 0.029 | 0.072 | 0.047 | 0.010 | 0.056 | 0.040 | -0.005 | 0.118 | 0.094 | 0.048 |
| openness (SE) | (0.12) | (0.11) | (0.10) | (0.12) | (0.11) | (0.10) | (0.12) | (0.11) | (0.10) | (0.12) | (0.11) | (0.10) |
| AI Use Frequency | -0.080 | -0.092+ | -0.085+ | -0.093 | -0.100+ | -0.094● | -0.066 | -0.085 | -0.075 | -0.073 | -0.080 | -0.077 |
| AI Use Frequency (SE) | (0.06) | (0.05) | (0.05) | (0.06) | (0.05) | (0.04) | (0.06) | (0.05) | (0.05) | (0.06) | (0.05) | (0.05) |
| Purpose for Experiment | 0.703+ | 0.735● | 0.549+ | 0.670+ | 0.714● | 0.528+ | 0.457 | 0.600+ | 0.371 | 0.753+ | 0.822● | 0.608+ |
| Purpose for Experiment (SE) | (0.38) | (0.34) | (0.32) | (0.39) | (0.34) | (0.32) | (0.35) | (0.32) | (0.29) | (0.41) | (0.32) | (0.33) |
| Mind Perception | -0.211● | -0.080 | -0.109 | -0.202● | -0.074 | -0.103 | -0.183● | -0.064 | -0.089 | -0.222● | -0.100 | -0.123+ |
| Mind Perception (SE) | (0.08) | (0.07) | (0.07) | (0.09) | (0.07) | (0.07) | (0.09) | (0.07) | (0.07) | (0.09) | (0.07) | (0.07) |
| AI Identification Ratio | -2.093●● | -2.966●●● | -3.185●●● | -2.131●●● | -2.989●●● | -3.209●●● | -2.078●●● | -2.957●●● | -3.174●●● | -2.048●● | -2.886●●● | -3.131●●● |
| AI Identification Ratio (SE) | (0.63) | (0.57) | (0.56) | (0.61) | (0.57) | (0.55) | (0.59) | (0.56) | (0.52) | (0.64) | (0.57) | (0.56) |
| Constant | 6.996●●● | 6.482●●● | 7.704●●● | 6.945●●● | 6.344●●● | 7.388●●● | 6.810●●● | 6.549●●● | 7.403●●● | 6.919●●● | 6.593●●● | 7.690●●● |
| Constant (SE) | (1.12) | (0.98) | (0.94) | (1.10) | (0.99) | (0.93) | (0.91) | (0.81) | (0.75) | (1.10) | (0.90) | (0.88) |
| Observations | 162 | 162 | 162 | 162 | 162 | 162 | 162 | 162 | 162 | 162 | 162 | 162 |
| R-squared | 0.178 | 0.263 | 0.315 | 0.207 | 0.276 | 0.330 | 0.223 | 0.279 | 0.345 | 0.187 | 0.295 | 0.330 |

*Notes:* Notes. Robust standard errors in parentheses. All p values in this table are two-tailed. Education was centered in Model 2a; IQ was centered in Model 2b; Specific Human Capital was centered in Model 3. ●●● p<0.001, ●● p<0.01, ● p<0.05, + p<0.1

### Table 3 (p. 42) — Means, SDs, and Correlations of the Studied Variables (Experiment 2)

Cells found on the page: 60/60 (table_cells).

| VARIABLES | Mean | SD | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 Novelty_L | 5.012 | 1.015 | - |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2 Usefulness_L | 5.374 | 0.950 | 0.808●●● | - |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 3 Overall Impression_L | 5.366 | 1.026 | 0.882●●● | 0.846●●● | - |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 4 Novelty_S | 4.836 | 0.744 | 0.618●●● | 0.498●●● | 0.633●●● | - |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 5 Usefulness_S | 5.143 | 0.636 | 0.469●●● | 0.479●●● | 0.526●●● | 0.792●●● | - |  |  |  |  |  |  |  |  |  |  |  |  |
| 6 Overall Impression_S | 4.944 | 0.681 | 0.444●●● | 0.417●●● | 0.513●●● | 0.797●●● | 0.895●●● | - |  |  |  |  |  |  |  |  |  |  |  |
| 7 Education | 4.307 | 0.711 | 0.119● | 0.151●● | 0.134● | 0.101 | 0.090 | 0.052 | - |  |  |  |  |  |  |  |  |  |  |
| 8 IQ | 14.465 | 3.038 | 0.130● | 0.096 | 0.101 | 0.072 | 0.059 | 0.051 | 0.221●●● | - |  |  |  |  |  |  |  |  |  |
| 9 Specific Human Capital | 1.422 | 0.630 | 0.063 | 0.074 | 0.098 | 0.078 | 0.074 | 0.092 | -0.100 | -0.041 | - |  |  |  |  |  |  |  |  |
| 10 AI Identification Raio_L | 0.626 | 0.231 | -0.231● | -0.273●●● | -0.188●●● | -0.057 | -0.026 | -0.009 | -0.055 | -0.011 | -0.028 | - |  |  |  |  |  |  |  |
| 11 AI Identification Ratio_S | 0.569 | 0.114 | -0.134● | -0.223●●● | -0.106 | -0.231●●● | -0.337●●● | -0.299●●● | -0.090 | -0.075 | -0.039 | 0.359●●● | - |  |  |  |  |  |  |
| 12 Age | 24.617 | 6.267 | 0.111● | 0.125● | 0.085 | 0.109● | 0.047 | 0.008 | 0.097 | 0.112● | 0.219●●● | -0.069 | -0.080 | - |  |  |  |  |  |
| 13 Gender | 1.623 | 0.485 | 0.057 | 0.085 | 0.079 | 0.033 | 0.059 | 0.021 | 0.080 | 0.003 | -0.245●●● | -0.038 | -0.120● | -0.227●●● | - |  |  |  |  |
| 14 Openness | 3.961 | 0.571 | -0.063 | -0.048 | -0.075 | -0.068 | -0.040 | -0.050 | 0.067 | -0.079 | 0.078 | -0.056 | -0.022 | 0.076 | 0.022 | - |  |  |  |
| 15 AI Use Frequency | 2.900 | 1.651 | -0.040 | -0.004 | -0.014 | -0.001 | -0.027 | -0.023 | 0.213●●● | 0.063 | -0.117● | 0.013 | 0.0480 | -0.190●●● | 0.097 | 0.132● | - |  |  |
| 16 Purpose for Experiment | 0.049 | 0.215 | 0.018 | -0.021 | -0.011 | 0.082 | 0.092 | 0.101 | 0.002 | 0.045 | -0.107 | -0.005 | -0.049 | -0.029 | 0.001 | -0.229●●● | -0.038 | - |  |
| 17 Mind Perception | 3.856 | 0.861 | -0.091 | -0.090 | -0.096 | -0.034 | -0.091 | -0.084 | -0.083 | -0.050 | 0.115● | 0.001 | 0.164●● | 0.060 | -0.116● | 0.192●●● | 0.042 | -0.054 | - |

*Notes:* Notes. Female = 2, Male = 1. All p values in this table are two-tailed. “_L” refers to rating scores on lyrics only; “_S” refers to rating scores with songs hearing. ●●● p<0.001, ●● p<0.01, ● p<0.05.

### Table 4 (p. 43) — Regression Results of AI Use on Creativity Measured by Lyrics (Experiment 2)

Cells found on the page: 60/60 (table_cells).

| VARIABLES | (1) Novelty_L | (2) Novelty_L | (3) Usefulness_L | (4) Usefulness_L | (5) Overall Impression_L | (6) Overall Impression_L |
|---|---|---|---|---|---|---|
| AI Use |  | 0.087 |  | 0.079 |  | 0.097 |
| AI Use (SE) |  | (0.11) |  | (0.11) |  | (0.12) |
| Education | 0.159● | 0.156+ | 0.186● | 0.183● | 0.201● | 0.198● |
| Education (SE) | (0.08) | (0.08) | (0.08) | (0.08) | (0.08) | (0.08) |
| IQ | 0.029 | 0.030 | 0.017 | 0.017 | 0.015 | 0.015 |
| IQ (SE) | (0.02) | (0.02) | (0.02) | (0.02) | (0.02) | (0.02) |
| Specific Human Capital | 0.115 | 0.109 | 0.116 | 0.110 | 0.190● | 0.184● |
| Specific Human Capital (SE) | (0.08) | (0.08) | (0.08) | (0.08) | (0.08) | (0.08) |
| Age | 0.013 | 0.013 | 0.016+ | 0.016 | 0.010 | 0.009 |
| Age (SE) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) |
| Gender | 0.123 | 0.117 | 0.192+ | 0.186+ | 0.193 | 0.186 |
| Gender (SE) | (0.11) | (0.11) | (0.11) | (0.11) | (0.12) | (0.12) |
| Openness | -0.093 | -0.085 | -0.119 | -0.111 | -0.158+ | -0.148 |
| Openness (SE) | (0.10) | (0.09) | (0.09) | (0.09) | (0.09) | (0.09) |
| AI Use frequency | -0.028 | -0.028 | -0.001 | -0.002 | -0.012 | -0.012 |
| AI Use frequency (SE) | (0.04) | (0.04) | (0.04) | (0.04) | (0.03) | (0.03) |
| Purpose for Experiment | 0.076 | 0.080 | -0.114 | -0.111 | -0.017 | -0.013 |
| Purpose for Experiment (SE) | (0.24) | (0.24) | (0.23) | (0.23) | (0.25) | (0.25) |
| Mind Perception | -0.078 | -0.078 | -0.076 | -0.076 | -0.094 | -0.094 |
| Mind Perception (SE) | (0.06) | (0.06) | (0.06) | (0.06) | (0.06) | (0.06) |
| AI Identification Ratio_L | -1.382●●● | -1.404●●● | -1.378●●● | -1.398●●● | -1.233●●● | -1.259●●● |
| AI Identification Ratio_L (SE) | (0.22) | (0.22) | (0.21) | (0.21) | (0.23) | (0.23) |
| Constant | 4.951●●● | 4.906●●● | 5.391●●● | 5.350●●● | 5.531●●● | 5.481●●● |
| Constant (SE) | (0.66) | (0.66) | (0.61) | (0.62) | (0.65) | (0.65) |
| i.demo | Y | Y | Y | Y | Y | Y |
| Observations | 329 | 329 | 329 | 329 | 329 | 329 |
| R-squared | 0.248 | 0.249 | 0.215 | 0.216 | 0.245 | 0.246 |

*Notes:* Notes. Robust standard errors in parentheses. All p values in this table are two-tailed. “Y” means model includes the fixed effect of assigned demo. “_L” refers to rating scores on lyrics only. ●●● p<0.001, ●● p<0.01, ● p<0.05, + p<0.1

### Table 5 (p. 44) — Regression Results of AI Use on Creativity Measured by Songs (Experiment 2)

Cells found on the page: 60/60 (table_cells).

| VARIABLES | (1) Novelty_S | (2) Novelty_S | (3) Usefulness_S | (4) Usefulness_S | (5) Overall Impression_S | (6) Overall Impression_S |
|---|---|---|---|---|---|---|
| AI Use |  | 0.133+ |  | 0.108+ |  | 0.087 |
| AI Use (SE) |  | (0.07) |  | (0.06) |  | (0.06) |
| Education | 0.143●● | 0.138●● | 0.115●● | 0.111●● | 0.093● | 0.090● |
| Education (SE) | (0.05) | (0.05) | (0.04) | (0.04) | (0.04) | (0.04) |
| IQ | 0.005 | 0.005 | 0.006 | 0.006 | 0.007 | 0.007 |
| IQ (SE) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) |
| Specific Human Capital | 0.061 | 0.051 | 0.047 | 0.039 | 0.061 | 0.055 |
| Specific Human Capital (SE) | (0.05) | (0.05) | (0.04) | (0.04) | (0.04) | (0.04) |
| Age | 0.012● | 0.011● | 0.003 | 0.003 | -0.002 | -0.002 |
| Age (SE) | (0.01) | (0.01) | (0.01) | (0.01) | (0.00) | (0.00) |
| Gender | 0.046 | 0.034 | 0.062 | 0.052 | 0.039 | 0.031 |
| Gender (SE) | (0.07) | (0.07) | (0.06) | (0.06) | (0.06) | (0.06) |
| Openness | -0.085 | -0.072 | -0.041 | -0.031 | -0.060 | -0.052 |
| Openness (SE) | (0.06) | (0.06) | (0.05) | (0.05) | (0.05) | (0.05) |
| AI Use frequency | -0.006 | -0.007 | -0.012 | -0.013 | -0.015 | -0.016 |
| AI Use frequency (SE) | (0.02) | (0.02) | (0.02) | (0.02) | (0.02) | (0.02) |
| Purpose for Experiment | 0.186 | 0.189 | 0.182+ | 0.185+ | 0.229● | 0.231● |
| Purpose for Experiment (SE) | (0.15) | (0.16) | (0.11) | (0.11) | (0.11) | (0.11) |
| Mind Perception | 0.038 | 0.041 | -0.009 | -0.006 | -0.027 | -0.025 |
| Mind Perception (SE) | (0.05) | (0.05) | (0.03) | (0.03) | (0.03) | (0.03) |
| AI Identification Ratio_S | -1.522●●● | -1.620●●● | -1.540●●● | -1.620●●● | -1.300●●● | -1.364●●● |
| AI Identification Ratio_S (SE) | (0.34) | (0.33) | (0.30) | (0.30) | (0.31) | (0.30) |
| Constant | 5.018●●● | 4.986●●● | 5.866●●● | 5.840●●● | 6.020●●● | 5.999●●● |
| Constant (SE) | (0.48) | (0.48) | (0.37) | (0.37) | (0.35) | (0.36) |
| i.demo | Y | Y | Y | Y | Y | Y |
| Observations | 329 | 329 | 329 | 329 | 329 | 329 |
| R-squared | 0.440 | 0.446 | 0.448 | 0.454 | 0.508 | 0.512 |

*Notes:* Notes. Robust standard errors in parentheses. All p values in this table are two-tailed. “Y” means model includes the fixed effect of assigned demo. “_S” refers to rating scores with songs hearing. ●●● p<0.001, ●● p<0.01, ● p<0.05, + p<0.1

### Table 6 (p. 45) — Regression Results of Interaction of AI Use and Education on Creativity (Experiment 2)

Cells found on the page: 60/60 (table_cells).

| VARIABLES | (1) Novelty_L | (2) Usefulness_L | (3) Overall Impression_L | (4) Novelty_S | (5) Usefulness_S | (6) Overall Impression_S |
|---|---|---|---|---|---|---|
| AI Use | 0.100 | 0.090 | 0.113 | 0.137+ | 0.113+ | 0.092 |
| AI Use (SE) | (0.11) | (0.11) | (0.12) | (0.07) | (0.06) | (0.06) |
| Education | -0.106 | -0.036 | -0.117 | 0.043 | -0.012 | -0.013 |
| Education (SE) | (0.12) | (0.13) | (0.13) | (0.10) | (0.09) | (0.09) |
| AI Use × Education | 0.407●● | 0.341● | 0.489●● | 0.146 | 0.192+ | 0.159+ |
| AI Use × Education (SE) | (0.15) | (0.15) | (0.16) | (0.11) | (0.10) | (0.10) |
| IQ | 0.028 | 0.015 | 0.013 | 0.004 | 0.005 | 0.007 |
| IQ (SE) | (0.02) | (0.02) | (0.02) | (0.01) | (0.01) | (0.01) |
| Specific Human Capital | 0.094 | 0.098 | 0.165● | 0.046 | 0.032 | 0.049 |
| Specific Human Capital (SE) | (0.09) | (0.08) | (0.08) | (0.05) | (0.04) | (0.04) |
| Age | 0.011 | 0.015 | 0.008 | 0.011● | 0.002 | -0.002 |
| Age (SE) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) | (0.00) |
| Gender | 0.116 | 0.185+ | 0.185 | 0.034 | 0.052 | 0.031 |
| Gender (SE) | (0.11) | (0.11) | (0.12) | (0.07) | (0.06) | (0.06) |
| Openness | -0.086 | -0.112 | -0.150 | -0.073 | -0.031 | -0.052 |
| Openness (SE) | (0.09) | (0.09) | (0.09) | (0.06) | (0.05) | (0.05) |
| AI Use frequency | -0.027 | -0.001 | -0.011 | -0.006 | -0.013 | -0.015 |
| AI Use frequency (SE) | (0.04) | (0.04) | (0.03) | (0.02) | (0.02) | (0.02) |
| Purpose for Experiment | 0.083 | -0.108 | -0.008 | 0.190 | 0.186+ | 0.232● |
| Purpose for Experiment (SE) | (0.24) | (0.23) | (0.24) | (0.16) | (0.11) | (0.11) |
| Mind Perception | -0.090 | -0.086 | -0.108+ | 0.037 | -0.012 | -0.030 |
| Mind Perception (SE) | (0.07) | (0.06) | (0.06) | (0.05) | (0.03) | (0.03) |
| AI Identification Ratio_L | -1.434●●● | -1.423●●● | -1.294●●● |  |  |  |
| AI Identification Ratio_L (SE) | (0.21) | (0.21) | (0.22) |  |  |  |
| AI Identification Ratio_S |  |  |  | -1.623●●● | -1.624●●● | -1.368●●● |
| AI Identification Ratio_S (SE) |  |  |  | (0.33) | (0.29) | (0.29) |
| Constant | 5.692●●● | 6.234●●● | 6.470●●● | 5.612●●● | 6.364●●● | 6.422●●● |
| Constant (SE) | (0.63) | (0.62) | (0.66) | (0.44) | (0.36) | (0.35) |
| i.demo | Y | Y | Y | Y | Y | Y |
| Observations | 329 | 329 | 329 | 329 | 329 | 329 |
| R-squared | 0.267 | 0.230 | 0.271 | 0.450 | 0.464 | 0.518 |

*Notes:* Notes. Robust standard errors in parentheses. All p values in this table are two-tailed. “Y” means model includes the fixed effect of assigned demo. “_L” refers to rating scores on lyrics only; “_S” refers to rating scores with songs hearing. ●●● p<0.001, ●● p<0.01, ● p<0.05, + p<0.1

### Table 7 (p. 46) — Regression Results of Interaction of AI Use and IQ on Creativity (Experiment 2)

Cells found on the page: 60/60 (table_cells).

| VARIABLES | (1) Novelty_L | (2) Usefulness_L | (3) Overall Impression_L | (4) Novelty_S | (5) Usefulness_S | (6) Overall Impression_S |
|---|---|---|---|---|---|---|
| AI Use | 0.083 | 0.077 | 0.095 | 0.132+ | 0.108+ | 0.088 |
| AI Use (SE) | (0.11) | (0.11) | (0.12) | (0.07) | (0.06) | (0.06) |
| IQ | -0.028 | -0.015 | -0.022 | -0.007 | 0.005 | 0.016 |
| IQ (SE) | (0.04) | (0.04) | (0.04) | (0.02) | (0.02) | (0.02) |
| AI Use × IQ | 0.076+ | 0.042 | 0.050 | 0.016 | 0.002 | -0.011 |
| AI Use × IQ (SE) | (0.04) | (0.04) | (0.04) | (0.02) | (0.02) | (0.02) |
| Education | 0.160● | 0.186● | 0.201● | 0.138●● | 0.111●● | 0.089● |
| Education (SE) | (0.08) | (0.08) | (0.08) | (0.05) | (0.04) | (0.04) |
| Specific Human Capital | 0.109 | 0.111 | 0.184● | 0.051 | 0.039 | 0.055 |
| Specific Human Capital (SE) | (0.08) | (0.08) | (0.08) | (0.05) | (0.04) | (0.04) |
| Age | 0.011 | 0.015 | 0.008 | 0.011● | 0.003 | -0.001 |
| Age (SE) | (0.01) | (0.01) | (0.01) | (0.01) | (0.01) | (0.00) |
| Gender | 0.116 | 0.185+ | 0.185 | 0.033 | 0.052 | 0.032 |
| Gender (SE) | (0.11) | (0.11) | (0.12) | (0.07) | (0.06) | (0.06) |
| Openness | -0.106 | -0.122 | -0.162+ | -0.077 | -0.031 | -0.049 |
| Openness (SE) | (0.09) | (0.09) | (0.09) | (0.06) | (0.05) | (0.05) |
| AI Use frequency | -0.032 | -0.004 | -0.015 | -0.008 | -0.013 | -0.015 |
| AI Use frequency (SE) | (0.04) | (0.04) | (0.03) | (0.02) | (0.02) | (0.02) |
| Purpose for Experiment | 0.112 | -0.093 | 0.008 | 0.196 | 0.186+ | 0.227● |
| Purpose for Experiment (SE) | (0.25) | (0.23) | (0.25) | (0.15) | (0.11) | (0.11) |
| Mind Perception | -0.096 | -0.086 | -0.106+ | 0.037 | -0.007 | -0.023 |
| Mind Perception (SE) | (0.07) | (0.06) | (0.06) | (0.05) | (0.03) | (0.03) |
| AI Identification Ratio_L | -1.405●●● | -1.398●●● | -1.259●●● |  |  |  |
| AI Identification Ratio_L (SE) | (0.22) | (0.21) | (0.22) |  |  |  |
| AI Identification Ratio_S |  |  |  | -1.625●●● | -1.621●●● | -1.361●●● |
| AI Identification Ratio_S (SE) |  |  |  | (0.33) | (0.30) | (0.30) |
| Constant | 5.549●●● | 5.712●●● | 5.843●●● | 5.110●●● | 5.935●●● | 6.073●●● |
| Constant (SE) | (0.64) | (0.60) | (0.64) | (0.48) | (0.36) | (0.37) |
| i.demo | Y | Y | Y | Y | Y | Y |
| Observations | 329 | 329 | 329 | 329 | 329 | 329 |
| R-squared | 0.258 | 0.219 | 0.250 | 0.447 | 0.454 | 0.512 |

*Notes:* Notes. Robust standard errors in parentheses. All p values in this table are two-tailed. “Y” means model includes the fixed effect of assigned demo. “_L” refers to rating scores on lyrics only; “_S” refers to rating scores with songs hearing. ●●● p<0.001, ●● p<0.01, ● p<0.05, + p<0.1

### Table 8 (p. 47) — Regression Results of Interaction of AI Use and Specific Human Capital on Creativity (Experiment 2)

Cells found on the page: 60/60 (table_cells).

| VARIABLES | (1) Novelty_L | (2) Usefulness_L | (3) Overall Impression_L | (4) Novelty_S | (5) Usefulness_S | (6) Overall Impression_S |
|---|---|---|---|---|---|---|
| AI Use | 0.074 | 0.068 | 0.088 | 0.124+ | 0.100+ | 0.079 |
| AI Use (SE) | (0.11) | (0.11) | (0.12) | (0.07) | (0.06) | (0.06) |
| Specific Human Capital | 0.377●● | 0.334● | 0.378●● | 0.204● | 0.174● | 0.198●● |
| Specific Human Capital (SE) | (0.14) | (0.15) | (0.14) | (0.09) | (0.07) | (0.07) |
| AI Use × Specific Human Capital | -0.391● | -0.327+ | -0.283+ | -0.221● | -0.195● | -0.209● |
| AI Use × Specific Human Capital (SE) | (0.16) | (0.17) | (0.17) | (0.10) | (0.08) | (0.08) |
| Education | 0.168● | 0.193● | 0.207● | 0.144●● | 0.117●● | 0.096● |
| Education (SE) | (0.08) | (0.08) | (0.08) | (0.05) | (0.04) | (0.04) |
| IQ | 0.031+ | 0.018 | 0.016 | 0.006 | 0.007 | 0.008 |
| IQ (SE) | (0.02) | (0.02) | (0.02) | (0.01) | (0.01) | (0.01) |
| Age | 0.013 | 0.016+ | 0.010 | 0.012● | 0.003 | -0.002 |
| Age (SE) | (0.01) | (0.01) | (0.01) | (0.00) | (0.01) | (0.00) |
| Gender | 0.124 | 0.192+ | 0.191 | 0.039 | 0.057 | 0.036 |
| Gender (SE) | (0.11) | (0.11) | (0.12) | (0.07) | (0.06) | (0.06) |
| Openness | -0.059 | -0.090 | -0.130 | -0.058 | -0.018 | -0.038 |
| Openness (SE) | (0.10) | (0.09) | (0.09) | (0.06) | (0.05) | (0.05) |
| AI Use frequency | -0.022 | 0.004 | -0.008 | -0.003 | -0.010 | -0.012 |
| AI Use frequency (SE) | (0.04) | (0.03) | (0.03) | (0.02) | (0.02) | (0.02) |
| Purpose for Experiment | 0.085 | -0.106 | -0.009 | 0.193 | 0.188+ | 0.235● |
| Purpose for Experiment (SE) | (0.24) | (0.23) | (0.24) | (0.15) | (0.11) | (0.11) |
| Mind Perception | -0.085 | -0.082 | -0.099 | 0.036 | -0.011 | -0.030 |
| Mind Perception (SE) | (0.07) | (0.06) | (0.06) | (0.05) | (0.03) | (0.03) |
| AI Identification Ratio_L | -1.391●●● | -1.387●●● | -1.249●●● |  |  |  |
| AI Identification Ratio_L (SE) | (0.22) | (0.21) | (0.23) |  |  |  |
| AI Identification Ratio_S |  |  |  | -1.580●●● | -1.585●●● | -1.327●●● |
| AI Identification Ratio_S (SE) |  |  |  | (0.33) | (0.30) | (0.30) |
| Constant | 4.907●●● | 5.379●●● | 5.633●●● | 4.953●●● | 5.802●●● | 5.977●●● |
| Constant (SE) | (0.63) | (0.60) | (0.62) | (0.47) | (0.36) | (0.34) |
| i.demo | Y | Y | Y | Y | Y | Y |
| Observations | 329 | 329 | 329 | 329 | 329 | 329 |
| R-squared | 0.261 | 0.226 | 0.253 | 0.453 | 0.461 | 0.519 |

*Notes:* Notes. Robust standard errors in parentheses. All p values in this table are two-tailed. “Y” means model includes the fixed effect of assigned demo. “_L” refers to rating scores on lyrics only; “_S” refers to rating scores with songs hearing. ●●● p<0.001, ●● p<0.01, ● p<0.05, + p<0.1

### Figure 1 (p. 48) — Design of Experiment 13

Flowchart diagram describing the experiment design, with no estimated effects or statistics printed.

### Figure 2 (p. 49) — Design of Experiment 24

Flowchart diagram describing the experiment design, with no estimated effects or statistics printed.

### Figure 3 (p. 50) — AI Tool Used in Two Experiments

Screenshot diagram showing the interface of the AI tool, with no estimated effects or statistics printed.

### Figure 4 (p. 51) — Interaction of AI Use and Education Predicting Novelty Score

A caption serving as a placeholder in the provided text with no actual figure printed.

### Figure 5 (p. 51) — Interaction of AI Use and IQ Predicting Novelty Score

A caption serving as a placeholder in the provided text with no actual figure printed.

### Figure 6 (p. 52) — Interaction of AI Use and Specific Human Capital Predicting Novelty Score

A caption serving as a placeholder in the provided text with no actual figure printed.

### Figure 7 (p. 53) — Interaction of AI Use and Education Predicting Novelty Score by Song Rating

A caption serving as a placeholder in the provided text with no actual figure printed.

### Figure 8 (p. 53) — Interaction of AI Use and Specific Human Capital Predicting Novelty Score by Song Rating

A caption serving as a placeholder in the provided text with no actual figure printed.

### Numbers stated in the text

- p. 16 ✓ “162 individuals participated in the first experiment, each compensated 30 CNY.” — Sample size and compensation
- p. 16 ✓ “Of the final sample, 111 (68.52%) were female, with an average age of 26.27 years (SD = 5.62).” — Sample demographics
- p. 16 ✓ “The majority, 154 participants (95.06%), held at least a bachelor’s degree.” — Education of sample
- p. 16 ✓ “Among them, 101 were college students, while the remaining participants worked in different sectors such as technology (8.02%) and education (6.79%).” — Occupation of sample
- p. 17 ✓ “We recruited an online panel of raters who evaluated the created fictions in two dimensions: novelty (ICC₂ = .90–.91) and usefulness (ICC₂ = .87–.89)2.” — Inter-rater reliability
- p. 17 ✓ “To assess the quality of each story, we included an overall enjoyment rating from raters (ICC₂ = .89–.91) as an additional dimension.” — Inter-rater reliability
- p. 17 ✓ “Ratings were made on a 10-point scale (1 = Extremely low, 10 = Extremely high).” — Measurement scale
- p. 17 ✓ “To mitigate potential bias perceptions against AI (Yin et al., 2024), raters indicated whether they believed each story involved generative AI (1 = Yes, 0 = No).” — AI bias measurement
- p. 18 ✓ “Each story was evaluated by an average of 43.87 raters (SD = 1.77).” — Rater assignment
- p. 18 ✓ “Participants first reported their highest level of education (1 = junior high school and below, 6 = doctoral degree).” — Education measurement scale
- p. 18 ✓ “They took an 18-item version of the Raven Progressive Matrices test, which consisted of reasoning questions and had a 10-minute time limit (Sefcek et al., 2016).” — IQ measurement test
- p. 18 ✓ “This was measured with two items: “How would you rate your literary writing ability?” (1 = Extremely poor, 5 = Extremely good) and “Compared to your peers, how would you rate your literary writing ability?” (1 = Significantly worse than most peers, 5 = Significantly better than most peers).” — Writing ability measurement
- p. 18 ✓ “The average of these two items was used to represent participants’ overall literary writing ability (Cronbach’s α = .77).” — Measurement reliability
- p. 18 ✓ “To account for personality traits, we controlled for openness, measured using Saucier’s (1994) brief Big Five scale (8 items; e.g., “imaginative and creative”; Cronbach’s α = .83).” — Openness measurement
- p. 18 ✓ “We controlled for the frequency of AI usage (0 = never, 5 = daily) because frequent AI users may be more proficient with AI tools, potentially enhancing creative outcomes due to their experience rather than the experimental conditions.” — AI usage measurement
- p. 19 ✓ “In supporting Hypothesis 1, AI use was positively and significantly related to novelty (b = 0.403, p = .035), usefulness (b = 0.352, p = .032), and overall impression (b = 0.370, p = .015).” — Effect of AI on creativity
- p. 19 ✓ “The interaction between AI use and education was found to be positive and significant for novelty (b = 0.480, p = .015) and approaching significance for overall impression (b = 0.309, p = .064), indicating that the positive effect of AI use on creativity is stronger for individuals with higher education levels.” — Interaction of AI and education
- p. 19 ✓ “In contrast, the moderation effect on usefulness was positive but not significant (b = 0.295, p = .118).” — Interaction of AI and education on usefulness
- p. 19 ✓ “Simple slope analysis revealed that, for individuals with high education, the positive effect of AI use on novelty was significant (b = 0.774, t(149) = 3.25, p = .001).” — Simple slope for high education
- p. 19 ✓ “Conversely, this effect was not significant for those with low education (b = -0.010, t(149) = -0.04, p = .968), as illustrated in Figure 4.” — Simple slope for low education
- p. 20 ✓ “Similarly, the interaction between AI use and IQ was positive and significant for both novelty (b = 0.193, p = .008) and overall impression (b = 0.140, p = .041), and approaching significance for usefulness (b = 0.106, p = .060).” — Interaction of AI and IQ
- p. 20 ✓ “Simple slope analysis confirmed a significant positive effect on novelty when IQ was high (b = 0.869, t(149) = 3.04, p = .003), while the effect was not significant when IQ was low (b = -0.147, t(149) = -0.62, p = .537), as shown in Figure 5.” — Simple slope for IQ
- p. 20 ✓ “The interaction between AI use and specific human capital was negative and significant for usefulness (b = -0.600, p = .003) and overall impression (b = -0.404, p = .047), suggesting that the positive effect of AI use on creativity is diminished among individuals with higher levels of specific human capital.” — Interaction of AI and specific human capital
- p. 20 ✓ “Although the moderation effect on novelty was negative, it was not significant (b = -0.341, p = .169).” — Interaction on novelty
- p. 20 ✓ “Further analysis revealed that for the usefulness dimension, the simple slope was positive and significantly when writing skills were low (b = 0.706, t(149) = 3.49, p = .001), but not significant when writing skills were high (b = -0.065, t(149) = -0.31, p = .758), as shown in Figure 6.” — Simple slope for writing skills
- p. 21 ✓ “Specific human capital, measured by self-reported writing skills, was split at the mean score of 3.26 (SD = 0.64, Nlow = 54, Nhigh = 57).” — Specific human capital split
- p. 21 ✓ “Independent samples t-tests revealed no significant differences between these groups in terms of prompt length (t(109) = 0.923, p = .358) and the number of interaction rounds with the AI (t(109) = 1.075, p = .285).” — T-test for AI interaction by specific human capital
- p. 21 ✓ “Participants were divided into high and low education groups based on a mean of 4.59 (SD = 0.82, Nlow = 52, Nhigh = 59).” — Education split
- p. 21 ✓ “T-tests showed no significant differences between high and low education groups regarding prompt length (t(109) = -1.403, p = .164) and interaction rounds (t(109) = 0.897, p = .386).” — T-test for AI interaction by education
- p. 21 ✓ “Similarly, for IQ, the mean split was at 15.56 (SD = 2.63, Nlow = 62, Nhigh = 49).” — IQ split
- p. 21 ✓ “T-tests indicated no significant differences in prompt length (t(109) = -0.194, p = .846) or interaction rounds (t(109) = 1.05, p = .916) between high and low IQ groups.” — T-test for AI interaction by IQ
- p. 21 ✓ “Results revealed that using AI significantly reduced participants’ psychological ownership of their creative products (b = -1.239, p = .001).” — Effect of AI on psychological ownership
- p. 23 ✓ “To incentivize participation and engagement, each participant was promised a professionally recorded song composition based on their own lyric creation, in addition to receiving 100 CNY upon completing all stages of the experiment.” — Participant compensation
- p. 23 ✓ “We prepared ten royalty-free accompaniment tracks in various styles, and two professional composers created vocal melodies for five tracks each, resulting in ten complete song demos.” — Experimental materials
- p. 23 ✓ “After registration and an online IQ test (Nstart = 685), participants were randomly assigned to either an AI-assisted group or a control group that composed lyrics without AI support.” — Initial sample size
- p. 23 ✓ “Both groups received basic instructions on lyric-writing techniques, while the AI-assisted group received additional guidance on using generative AI (Ninformation = 611).” — Retained sample size after instructions
- p. 24 ✓ “They then submitted their lyrics and completed a follow-up questionnaire about their experiences (Nsubmission = 348).” — Sample size after submission
- p. 24 ✓ “Sample attrition occurred primarily during the lyrics-creation stage, which had a dropout rate of 43.04% despite efforts to simplify the task.” — Dropout rate
- p. 24 ✓ “Among the submissions, 329 works from 299 participants were deemed suitable for song recording by professional producers and singers.” — Usable submissions
- p. 24 ✓ “Of these participants, 289 composed lyrics for only one song (96.66%).” — Submissions per participant
- p. 24 ✓ “The final sample of 299 participants had an average age of 24.10 years (SD = 6.06); 191 (63.88%) were female, and 279 (93.31%) held a bachelor’s degree or higher.” — Final sample demographics
- p. 24 ✓ “These raters rated each lyric on three dimensions: novelty (ICC₂ = .35–.52), defined as the originality and unique expression within the lyrics, including innovative rhetorical techniques and perspectives; usefulness (emotional expression; ICC₂ = .26–.41), referring to the extent to which the emotional content resonates with and engages the audience; and overall impression (ICC₂ = .42–.59), which pertains to the overall quality and impact of the lyrics themselves.” — Rater reliability for lyrics
- p. 25 ✓ “Each lyric was evaluated by an average of 5.12 raters (SD = 0.71).” — Raters per lyric
- p. 25 ✓ “Ten members from university choirs, all with systematic and professional training in singing, performed the composed lyrics.” — Singers sample
- p. 25 ✓ “An online panel of raters assessed the lyrics on the same two dimensions of novelty (ICC₂ = .85–.87) and usefulness (emotional appeal; ICC₂ = .78–.81), maintaining the same criteria.” — Rater reliability for songs
- p. 25 ✓ “Additionally, raters evaluated their overall impression of the songs based on their liking as listeners (ICC₂ = .83–.85), reflecting the audience’s reception of the complete musical piece.” — Rater reliability for song impression
- p. 25 ✓ “Each song was evaluated by an average of 28.33 raters (SD = 1.61).” — Raters per song
- p. 26 ✓ “In contrast, when assessing complete songs, AI use showed positive coefficients for novelty (b = 0.133, p = .061) and usefulness (b = 0.108, p = .075), though these effects did not reach statistical significance.” — Effect of AI on songs
- p. 26 ✓ “For lyrics ratings, the interaction between AI use and education was significant across all creativity dimensions: novelty (b = 0.407, p = .008), usefulness (b = 0.341, p = .021), and overall impression (b = 0.489, p = .002).” — Interaction of AI and education on lyrics
- p. 27 ✓ “For lyrics ratings, the interaction between AI use and specific human capital was significantly negative for novelty (b = -0.391, p = .017) and was approaching significance for usefulness (b = -0.327, p = .056) and overall impression (b = -0.283, p = .091).” — Interaction of AI and specific human capital on lyrics
- p. 27 ✓ “Similarly, for complete songs, the interaction was significantly negative for novelty (b = -0.221, p = .029), usefulness (b = -0.195, p = .017), and overall impression (b = -0.209, p = .014).” — Interaction of AI and specific human capital on songs
- p. 27 ✓ “Simple slope analyses showed that for individuals with low specific human capital, AI use positively influenced creativity—significantly for novelty (b = 0.264, t(308) = 2.76, p = .006; See Figure 8), usefulness (b = 0.223, t(308) = 2.75, p = .006), and overall impression (b = 0.211, t(308) = 2.568, p = .011) in the context of complete songs.” — Simple slopes for specific human capital
- p. 28 ✓ “First, we categorize participants into high and low groups for specific human capital by identifying whether they have any lyrics publication previously (Nlow = 131, Nhigh = 66).” — Specific human capital split
- p. 28 ✓ “Independent samples t-tests revealed no significant differences between these groups in terms of prompt length (t(195) = 1.539, p = .126).” — T-test for prompt length by specific human capital
- p. 28 ✓ “However, experts interact with AI significantly less than novice regarding the number of interaction rounds with the AI (t(195) = 2.207, p = .029).” — T-test for interaction rounds by specific human capital
- p. 28 ✓ “For general human capital, participants were divided into high and low education groups based on a mean of 4.31 (SD = 0.71, Nlow = 132, Nhigh = 65).” — Education split
- p. 28 ✓ “T-tests showed individual with higher education interact significantly more with AI than their counterparts with lower education level regarding both prompt length (t(195) = -3.189, p = .002) and interaction rounds (t(195) = -2.206, p = .029).” — T-test for AI interaction by education
- p. 28 ✓ “Similarly, for IQ, the mean split was at 14.47 (SD = 3.04, Nlow = 97, Nhigh = 100).” — IQ split
- p. 28 ✓ “T-tests indicated individuals with higher IQ interact with AI approaching significantly more than their counterparts in prompt length (t(195) = -1.925, p = .056) but no significant difference in interaction rounds (t(195) = -1.222, p = .223) between high and low IQ groups.” — T-test for AI interaction by IQ
- p. 29 ✓ “AI AND HUMAN CAPITAL among AI-assisted outputs compared to those created without AI, remaining confusion about whether AI use homogenize the creative work (Cosine: b = 0.014, p = .008; L2 distance: b = -0.014, p = .007” — Effect of AI on similarity
- p. 29 ✓ “Results showed using AI significantly reduced participants’ psychological ownership to their creativity product (b = -1.124, p = .000).” — Effect of AI on psychological ownership
- p. 29 ✓ “Different from Experiment 1, AI use in the second study also increases participants’ creative self-efficacy (b = 0.284, p = .014).” — Effect of AI on creative self-efficacy

## c. The estimates mapped to the estimands

### E1 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | Table 2, col Model 1 Novelty, row AI Use | OLS with controls |  | 4.879 |  |  |  |  | 162 | 0.403● | 0.403 | regression_coefficient | outcome_units | 0.19 |  | 0.035 | ● |  |  | p. 41 ✓ “AI Use \| 0.403●” | p. 19 ✓ “In supporting Hypothesis 1, AI use was positively and significantly related to novelty (b = 0.403, p = .035)” |
| est_E1_2 | robustness | Table 2, col Model 2a Novelty, row AI Use | OLS with controls and interaction |  | 4.879 |  |  |  |  | 162 | 0.382● | 0.382 | regression_coefficient | outcome_units | 0.19 |  |  | ● |  |  | p. 41 ✓ “AI Use \| 0.382●” |  |
| est_E1_3 | robustness | Table 2, col Model 2b Novelty, row AI Use | OLS with controls and interaction |  | 4.879 |  |  |  |  | 162 | 0.361● | 0.361 | regression_coefficient | outcome_units | 0.18 |  |  | ● |  |  | p. 41 ✓ “AI Use \| 0.361●” |  |
| est_E1_4 | robustness | Table 2, col Model 3 Novelty, row AI Use | OLS with controls and interaction |  | 4.879 |  |  |  |  | 162 | 0.386● | 0.386 | regression_coefficient | outcome_units | 0.19 |  |  | ● |  |  | p. 41 ✓ “AI Use \| 0.386●” |  |

*Why est_E1_1 is the main estimate:* Main specification in the first table of results

### E2 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for higher education vs lower education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table 2, col Model 2a Novelty, row AI Use × Education | OLS with controls |  | 4.879 |  |  |  |  | 162 | 0.480● | 0.48 | interaction | outcome_units | 0.2 |  | 0.015 | ● |  |  | p. 41 ✓ “AI Use × Education \| 0.480●” | p. 19 ✓ “The interaction between AI use and education was found to be positive and significant for novelty (b = 0.480, p = .015)” |

*Why est_E2_1 is the main estimate:* Interaction specification in the text and table

### E3 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for high education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | 0.774 | 0.774 | regression_coefficient | outcome_units |  |  | 0.001 |  | t(149) = 3.25 |  | p. 19 ✓ “Simple slope analysis revealed that, for individuals with high education, the positive effect of AI use on novelty was significant (b = 0.774, t(149) = 3.25, p = .001).” |  |

*Why est_E3_1 is the main estimate:* Simple slope analysis results reported in text

### E4 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for low education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | -0.010 | -0.01 | regression_coefficient | outcome_units |  |  | 0.968 |  | t(149) = -0.04 |  | p. 19 ✓ “Conversely, this effect was not significant for those with low education (b = -0.010, t(149) = -0.04, p = .968), as illustrated in Figure 4.” |  |

*Why est_E4_1 is the main estimate:* Simple slope analysis results reported in text

### E5 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for higher IQ vs lower IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 2, col Model 2b Novelty, row AI Use × IQ | OLS with controls |  | 4.879 |  |  |  |  | 162 | 0.193●● | 0.193 | interaction | outcome_units | 0.07 |  | 0.008 | ●● |  |  | p. 41 ✓ “AI Use × IQ \| 0.193●●” | p. 20 ✓ “Similarly, the interaction between AI use and IQ was positive and significant for both novelty (b = 0.193, p = .008)” |

*Why est_E5_1 is the main estimate:* Interaction specification in the text and table

### E6 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for high IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | 0.869 | 0.869 | regression_coefficient | outcome_units |  |  | 0.003 |  | t(149) = 3.04 |  | p. 20 ✓ “Simple slope analysis confirmed a significant positive effect on novelty when IQ was high (b = 0.869, t(149) = 3.04, p = .003)” |  |

*Why est_E6_1 is the main estimate:* Simple slope analysis results reported in text

### E7 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for low IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | -0.147 | -0.147 | regression_coefficient | outcome_units |  |  | 0.537 |  | t(149) = -0.62 |  | p. 20 ✓ “while the effect was not significant when IQ was low (b = -0.147, t(149) = -0.62, p = .537), as shown in Figure 5.” |  |

*Why est_E7_1 is the main estimate:* Simple slope analysis results reported in text

### E8 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for higher specific human capital (writing) vs lower specific human capital (writing).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table 2, col Model 3 Novelty, row AI Use × Specific Human Capital | OLS with controls |  | 4.879 |  |  |  |  | 162 | -0.341 | -0.341 | interaction | outcome_units | 0.25 |  | 0.169 |  |  |  | p. 41 ✓ “AI Use × Specific Human Capital \| -0.341” | p. 20 ✓ “Although the moderation effect on novelty was negative, it was not significant (b = -0.341, p = .169).” |

*Why est_E8_1 is the main estimate:* Interaction specification in the text and table

### E9 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for high specific human capital (writing).

*No estimate mapped.*

### E10 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Novelty of flash fiction, for low specific human capital (writing).

*No estimate mapped.*

### E11 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | Table 2, col Model 1 Usefulness, row AI Use | OLS with controls |  | 4.799 |  |  |  |  | 162 | 0.352● | 0.352 | regression_coefficient | outcome_units | 0.16 |  | 0.032 | ● |  |  | p. 41 ✓ “AI Use \| 0.352●” | p. 19 ✓ “usefulness (b = 0.352, p = .032)” |
| est_E11_2 | robustness | Table 2, col Model 2a Usefulness, row AI Use | OLS with controls and interaction |  | 4.799 |  |  |  |  | 162 | 0.339● | 0.339 | regression_coefficient | outcome_units | 0.16 |  |  | ● |  |  | p. 41 ✓ “AI Use \| 0.339●” |  |
| est_E11_3 | robustness | Table 2, col Model 2b Usefulness, row AI Use | OLS with controls and interaction |  | 4.799 |  |  |  |  | 162 | 0.329● | 0.329 | regression_coefficient | outcome_units | 0.16 |  |  | ● |  |  | p. 41 ✓ “AI Use \| 0.329●” |  |
| est_E11_4 | robustness | Table 2, col Model 3 Usefulness, row AI Use | OLS with controls and interaction |  | 4.799 |  |  |  |  | 162 | 0.321● | 0.321 | regression_coefficient | outcome_units | 0.16 |  |  | ● |  |  | p. 41 ✓ “AI Use \| 0.321●” |  |

*Why est_E11_1 is the main estimate:* Main specification in the first table of results

### E12 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for higher education vs lower education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 2, col Model 2a Usefulness, row AI Use × Education | OLS with controls |  | 4.799 |  |  |  |  | 162 | 0.295 | 0.295 | interaction | outcome_units | 0.19 |  | 0.118 |  |  |  | p. 41 ✓ “AI Use × Education \| 0.295” | p. 19 ✓ “In contrast, the moderation effect on usefulness was positive but not significant (b = 0.295, p = .118).” |

*Why est_E12_1 is the main estimate:* Interaction specification in the text and table

### E13 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for high education.

*No estimate mapped.*

### E14 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for low education.

*No estimate mapped.*

### E15 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for higher IQ vs lower IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | Table 2, col Model 2b Usefulness, row AI Use × IQ | OLS with controls |  | 4.799 |  |  |  |  | 162 | 0.106+ | 0.106 | interaction | outcome_units | 0.06 |  | 0.06 | + |  |  | p. 41 ✓ “AI Use × IQ \| 0.106+” | p. 20 ✓ “approaching significance for usefulness (b = 0.106, p = .060)” |

*Why est_E15_1 is the main estimate:* Interaction specification in the text and table

### E16 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for high IQ.

*No estimate mapped.*

### E17 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for low IQ.

*No estimate mapped.*

### E18 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for higher specific human capital (writing) vs lower specific human capital (writing).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | Table 2, col Model 3 Usefulness, row AI Use × Specific Human Capital | OLS with controls |  | 4.799 |  |  |  |  | 162 | -0.600●● | -0.6 | interaction | outcome_units | 0.2 |  | 0.003 | ●● |  |  | p. 41 ✓ “AI Use × Specific Human Capital \| -0.600●●” | p. 20 ✓ “The interaction between AI use and specific human capital was negative and significant for usefulness (b = -0.600, p = .003)” |

*Why est_E18_1 is the main estimate:* Interaction specification in the text and table

### E19 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for high specific human capital (writing).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | -0.065 | -0.065 | regression_coefficient | outcome_units |  |  | 0.758 |  | t(149) = -0.31 |  | p. 20 ✓ “but not significant when writing skills were high (b = -0.065, t(149) = -0.31, p = .758), as shown in Figure 6.” |  |

*Why est_E19_1 is the main estimate:* Simple slope analysis results reported in text

### E20 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Usefulness of flash fiction, for low specific human capital (writing).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | 0.706 | 0.706 | regression_coefficient | outcome_units |  |  | 0.001 |  | t(149) = 3.49 |  | p. 20 ✓ “Further analysis revealed that for the usefulness dimension, the simple slope was positive and significantly when writing skills were low (b = 0.706, t(149) = 3.49, p = .001)” |  |

*Why est_E20_1 is the main estimate:* Simple slope analysis results reported in text

### E21 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | Table 2, col Model 1 Overall Impression, row AI Use | OLS with controls |  | 4.912 |  |  |  |  | 162 | 0.370● | 0.37 | regression_coefficient | outcome_units | 0.15 |  | 0.015 | ● |  |  | p. 41 ✓ “AI Use \| 0.370●” | p. 19 ✓ “and overall impression (b = 0.370, p = .015)” |
| est_E21_2 | robustness | Table 2, col Model 2a Overall Impression, row AI Use | OLS with controls and interaction |  | 4.912 |  |  |  |  | 162 | 0.357● | 0.357 | regression_coefficient | outcome_units | 0.15 |  |  | ● |  |  | p. 41 ✓ “AI Use \| 0.357●” |  |
| est_E21_3 | robustness | Table 2, col Model 2b Overall Impression, row AI Use | OLS with controls and interaction |  | 4.912 |  |  |  |  | 162 | 0.340● | 0.34 | regression_coefficient | outcome_units | 0.15 |  |  | ● |  |  | p. 41 ✓ “AI Use \| 0.340●” |  |
| est_E21_4 | robustness | Table 2, col Model 3 Overall Impression, row AI Use | OLS with controls and interaction |  | 4.912 |  |  |  |  | 162 | 0.349● | 0.349 | regression_coefficient | outcome_units | 0.15 |  |  | ● |  |  | p. 41 ✓ “AI Use \| 0.349●” |  |

*Why est_E21_1 is the main estimate:* Main specification in the first table of results

### E22 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for higher education vs lower education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | Table 2, col Model 2a Overall Impression, row AI Use × Education | OLS with controls |  | 4.912 |  |  |  |  | 162 | 0.309+ | 0.309 | interaction | outcome_units | 0.17 |  | 0.064 | + |  |  | p. 41 ✓ “AI Use × Education \| 0.309+” | p. 19 ✓ “and approaching significance for overall impression (b = 0.309, p = .064)” |

*Why est_E22_1 is the main estimate:* Interaction specification in the text and table

### E23 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for high education.

*No estimate mapped.*

### E24 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for low education.

*No estimate mapped.*

### E25 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for higher IQ vs lower IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_1 | main | Table 2, col Model 2b Overall Impression, row AI Use × IQ | OLS with controls |  | 4.912 |  |  |  |  | 162 | 0.140● | 0.14 | interaction | outcome_units | 0.07 |  | 0.041 | ● |  |  | p. 41 ✓ “AI Use × IQ \| 0.140●” | p. 20 ✓ “and overall impression (b = 0.140, p = .041)” |

*Why est_E25_1 is the main estimate:* Interaction specification in the text and table

### E26 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for high IQ.

*No estimate mapped.*

### E27 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for low IQ.

*No estimate mapped.*

### E28 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for higher specific human capital (writing) vs lower specific human capital (writing).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_1 | main | Table 2, col Model 3 Overall Impression, row AI Use × Specific Human Capital | OLS with controls |  | 4.912 |  |  |  |  | 162 | -0.404● | -0.404 | interaction | outcome_units | 0.2 |  | 0.047 | ● |  |  | p. 41 ✓ “AI Use × Specific Human Capital \| -0.404●” | p. 20 ✓ “and overall impression (b = -0.404, p = .047)” |

*Why est_E28_1 is the main estimate:* Interaction specification in the text and table

### E29 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for high specific human capital (writing).

*No estimate mapped.*

### E30 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Overall impression of flash fiction, for low specific human capital (writing).

*No estimate mapped.*

### E31 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Output similarity, for full sample.

*No estimate mapped.*

### E32 — In Experiment 1: Flash Fiction Writing, AI Assistance (Experiment 1) versus Control (Experiment 1) on Psychological ownership, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32_1 | main | text | Regression |  |  |  |  |  |  |  | -1.239 | -1.239 | regression_coefficient | outcome_units |  |  | 0.001 |  |  |  | p. 21 ✓ “Results revealed that using AI significantly reduced participants’ psychological ownership of their creative products (b = -1.239, p = .001).” |  |

*Why est_E32_1 is the main estimate:* Effect reported in text

### E33 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_1 | main | Table 4, col (2) Novelty_L, row AI Use | OLS with controls |  | 5.012 |  |  |  |  | 329 | 0.087 | 0.087 | regression_coefficient | outcome_units | 0.11 |  |  |  |  |  | p. 43 ✓ “AI Use \| \| 0.087” |  |
| est_E33_2 | robustness | Table 6, col (1) Novelty_L, row AI Use | With interaction of AI Use and Education |  | 5.012 |  |  |  |  | 329 | 0.100 | 0.1 | regression_coefficient | outcome_units | 0.11 |  |  |  |  |  | p. 45 ✓ “AI Use \| 0.100” |  |
| est_E33_3 | robustness | Table 7, col (1) Novelty_L, row AI Use | With interaction of AI Use and IQ |  | 5.012 |  |  |  |  | 329 | 0.083 | 0.083 | regression_coefficient | outcome_units | 0.11 |  |  |  |  |  | p. 46 ✓ “AI Use \| 0.083” |  |
| est_E33_4 | robustness | Table 8, col (1) Novelty_L, row AI Use | With interaction of AI Use and Specific Human Capital |  | 5.012 |  |  |  |  | 329 | 0.074 | 0.074 | regression_coefficient | outcome_units | 0.11 |  |  |  |  |  | p. 47 ✓ “AI Use \| 0.074” |  |

*Why est_E33_1 is the main estimate:* Main specification in the primary results table for this task

### E34 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for higher education vs lower education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_1 | main | Table 6, col (1) Novelty_L, row AI Use × Education | OLS with controls |  | 5.012 |  |  |  |  | 329 | 0.407●● | 0.407 | interaction | outcome_units | 0.15 |  | 0.008 | ●● |  |  | p. 45 ✓ “AI Use × Education \| 0.407●●” | p. 26 ✓ “novelty (b = 0.407, p = .008)” |

*Why est_E34_1 is the main estimate:* Interaction specification in the text and table

### E35 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for high education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | 0.389 | 0.389 | regression_coefficient | outcome_units |  |  | 0.013 |  | t(308) = 2.49 |  | p. 26 ✓ “Simple slope analyses revealed that for individuals with high education, AI use positively influenced novelty (b = 0.389, t(308) = 2.49, p = .013; see Figure 7)” |  |

*Why est_E35_1 is the main estimate:* Simple slope analysis results reported in text

### E36 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for low education.

*No estimate mapped.*

### E37 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for higher IQ vs lower IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_1 | main | Table 7, col (1) Novelty_L, row AI Use × IQ | OLS with controls |  | 5.012 |  |  |  |  | 329 | 0.076+ | 0.076 | interaction | outcome_units | 0.04 |  |  | + |  |  | p. 46 ✓ “AI Use × IQ \| 0.076+” |  |

*Why est_E37_1 is the main estimate:* Interaction specification in the table

### E38 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for higher specific human capital (lyrics) vs lower specific human capital (lyrics).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_1 | main | Table 8, col (1) Novelty_L, row AI Use × Specific Human Capital | OLS with controls |  | 5.012 |  |  |  |  | 329 | -0.391● | -0.391 | interaction | outcome_units | 0.16 |  | 0.017 | ● |  |  | p. 47 ✓ “AI Use × Specific Human Capital \| -0.391●” | p. 27 ✓ “was significantly negative for novelty (b = -0.391, p = .017)” |

*Why est_E38_1 is the main estimate:* Interaction specification in the text and table

### E39 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for high specific human capital (lyrics).

*No estimate mapped.*

### E40 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (lyrics only), for low specific human capital (lyrics).

*No estimate mapped.*

### E41 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_1 | main | Table 4, col (4) Usefulness_L, row AI Use | OLS with controls |  | 5.374 |  |  |  |  | 329 | 0.079 | 0.079 | regression_coefficient | outcome_units | 0.11 |  |  |  |  |  | p. 43 ✓ “AI Use \| \| \| \| 0.079” |  |
| est_E41_2 | robustness | Table 6, col (2) Usefulness_L, row AI Use | With interaction of AI Use and Education |  | 5.374 |  |  |  |  | 329 | 0.090 | 0.09 | regression_coefficient | outcome_units | 0.11 |  |  |  |  |  | p. 45 ✓ “AI Use \| \| 0.090” |  |
| est_E41_3 | robustness | Table 7, col (2) Usefulness_L, row AI Use | With interaction of AI Use and IQ |  | 5.374 |  |  |  |  | 329 | 0.077 | 0.077 | regression_coefficient | outcome_units | 0.11 |  |  |  |  |  | p. 46 ✓ “AI Use \| \| 0.077” |  |
| est_E41_4 | robustness | Table 8, col (2) Usefulness_L, row AI Use | With interaction of AI Use and Specific Human Capital |  | 5.374 |  |  |  |  | 329 | 0.068 | 0.068 | regression_coefficient | outcome_units | 0.11 |  |  |  |  |  | p. 47 ✓ “AI Use \| \| 0.068” |  |

*Why est_E41_1 is the main estimate:* Main specification in the primary results table for this task

### E42 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for higher education vs lower education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_1 | main | Table 6, col (2) Usefulness_L, row AI Use × Education | OLS with controls |  | 5.374 |  |  |  |  | 329 | 0.341● | 0.341 | interaction | outcome_units | 0.15 |  | 0.021 | ● |  |  | p. 45 ✓ “AI Use × Education \| \| 0.341●” | p. 26 ✓ “usefulness (b = 0.341, p = .021)” |

*Why est_E42_1 is the main estimate:* Interaction specification in the text and table

### E43 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for high education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | 0.333 | 0.333 | regression_coefficient | outcome_units |  |  | 0.027 |  | t(308) = 2.22 |  | p. 27 ✓ “usefulness (b = 0.333, t(308) = 2.22, p = .027)” |  |

*Why est_E43_1 is the main estimate:* Simple slope analysis results reported in text

### E44 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for low education.

*No estimate mapped.*

### E45 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for higher IQ vs lower IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_1 | main | Table 7, col (2) Usefulness_L, row AI Use × IQ | OLS with controls |  | 5.374 |  |  |  |  | 329 | 0.042 | 0.042 | interaction | outcome_units | 0.04 |  |  |  |  |  | p. 46 ✓ “AI Use × IQ \| \| 0.042” |  |

*Why est_E45_1 is the main estimate:* Interaction specification in the table

### E46 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for higher specific human capital (lyrics) vs lower specific human capital (lyrics).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_1 | main | Table 8, col (2) Usefulness_L, row AI Use × Specific Human Capital | OLS with controls |  | 5.374 |  |  |  |  | 329 | -0.327+ | -0.327 | interaction | outcome_units | 0.17 |  | 0.056 | + |  |  | p. 47 ✓ “AI Use × Specific Human Capital \| \| -0.327+” | p. 27 ✓ “and was approaching significance for usefulness (b = -0.327, p = .056)” |

*Why est_E46_1 is the main estimate:* Interaction specification in the text and table

### E47 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for high specific human capital (lyrics).

*No estimate mapped.*

### E48 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (lyrics only), for low specific human capital (lyrics).

*No estimate mapped.*

### E49 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49_1 | main | Table 4, col (6) Overall Impression_L, row AI Use | OLS with controls |  | 5.366 |  |  |  |  | 329 | 0.097 | 0.097 | regression_coefficient | outcome_units | 0.12 |  |  |  |  |  | p. 43 ✓ “AI Use \| \| \| \| \| \| 0.097” |  |
| est_E49_2 | robustness | Table 6, col (3) Overall Impression_L, row AI Use | With interaction of AI Use and Education |  | 5.366 |  |  |  |  | 329 | 0.113 | 0.113 | regression_coefficient | outcome_units | 0.12 |  |  |  |  |  | p. 45 ✓ “AI Use \| \| \| 0.113” |  |
| est_E49_3 | robustness | Table 7, col (3) Overall Impression_L, row AI Use | With interaction of AI Use and IQ |  | 5.366 |  |  |  |  | 329 | 0.095 | 0.095 | regression_coefficient | outcome_units | 0.12 |  |  |  |  |  | p. 46 ✓ “AI Use \| \| \| 0.095” |  |
| est_E49_4 | robustness | Table 8, col (3) Overall Impression_L, row AI Use | With interaction of AI Use and Specific Human Capital |  | 5.366 |  |  |  |  | 329 | 0.088 | 0.088 | regression_coefficient | outcome_units | 0.12 |  |  |  |  |  | p. 47 ✓ “AI Use \| \| \| 0.088” |  |

*Why est_E49_1 is the main estimate:* Main specification in the primary results table for this task

### E50 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for higher education vs lower education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50_1 | main | Table 6, col (3) Overall Impression_L, row AI Use × Education | OLS with controls |  | 5.366 |  |  |  |  | 329 | 0.489●● | 0.489 | interaction | outcome_units | 0.16 |  | 0.002 | ●● |  |  | p. 45 ✓ “AI Use × Education \| \| \| 0.489●●” | p. 26 ✓ “and overall impression (b = 0.489, p = .002)” |

*Why est_E50_1 is the main estimate:* Interaction specification in the text and table

### E51 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for high education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | 0.461 | 0.461 | regression_coefficient | outcome_units |  |  | 0.004 |  | t(308) = 2.93 |  | p. 27 ✓ “and overall impression (b = 0.461, t(308) = 2.93, p = .004)” |  |

*Why est_E51_1 is the main estimate:* Simple slope analysis results reported in text

### E52 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for low education.

*No estimate mapped.*

### E53 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for higher IQ vs lower IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53_1 | main | Table 7, col (3) Overall Impression_L, row AI Use × IQ | OLS with controls |  | 5.366 |  |  |  |  | 329 | 0.050 | 0.05 | interaction | outcome_units | 0.04 |  |  |  |  |  | p. 46 ✓ “AI Use × IQ \| \| \| 0.050” |  |

*Why est_E53_1 is the main estimate:* Interaction specification in the table

### E54 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for higher specific human capital (lyrics) vs lower specific human capital (lyrics).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54_1 | main | Table 8, col (3) Overall Impression_L, row AI Use × Specific Human Capital | OLS with controls |  | 5.366 |  |  |  |  | 329 | -0.283+ | -0.283 | interaction | outcome_units | 0.17 |  | 0.091 | + |  |  | p. 47 ✓ “AI Use × Specific Human Capital -0.391● -0.327” | p. 27 ✓ “and overall impression (b = -0.283, p = .091)” |

*Why est_E54_1 is the main estimate:* Interaction specification in the text and table

### E55 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for high specific human capital (lyrics).

*No estimate mapped.*

### E56 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (lyrics only), for low specific human capital (lyrics).

*No estimate mapped.*

### E57 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57_1 | main | Table 5, col (2) Novelty_S, row AI Use | OLS with controls |  | 4.836 |  |  |  |  | 329 | 0.133+ | 0.133 | regression_coefficient | outcome_units | 0.07 |  | 0.061 | + |  |  | p. 44 ✓ “AI Use \| \| 0.133+” | p. 26 ✓ “In contrast, when assessing complete songs, AI use showed positive coefficients for novelty (b = 0.133, p = .061)” |
| est_E57_2 | robustness | Table 6, col (4) Novelty_S, row AI Use | With interaction of AI Use and Education |  | 4.836 |  |  |  |  | 329 | 0.137+ | 0.137 | regression_coefficient | outcome_units | 0.07 |  |  | + |  |  | p. 45 ✓ “AI Use \| \| \| \| 0.137+” |  |
| est_E57_3 | robustness | Table 7, col (4) Novelty_S, row AI Use | With interaction of AI Use and IQ |  | 4.836 |  |  |  |  | 329 | 0.132+ | 0.132 | regression_coefficient | outcome_units | 0.07 |  |  | + |  |  | p. 46 ✓ “AI Use \| \| \| \| 0.132+” |  |
| est_E57_4 | robustness | Table 8, col (4) Novelty_S, row AI Use | With interaction of AI Use and Specific Human Capital |  | 4.836 |  |  |  |  | 329 | 0.124+ | 0.124 | regression_coefficient | outcome_units | 0.07 |  |  | + |  |  | p. 47 ✓ “AI Use \| \| \| \| 0.124+” |  |

*Why est_E57_1 is the main estimate:* Main specification in the primary results table for this task

### E58 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for higher education vs lower education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E58_1 | main | Table 6, col (4) Novelty_S, row AI Use × Education | OLS with controls |  | 4.836 |  |  |  |  | 329 | 0.146 | 0.146 | interaction | outcome_units | 0.11 |  |  |  |  |  | p. 45 ✓ “AI Use × Education \| \| \| \| 0.146” |  |

*Why est_E58_1 is the main estimate:* Interaction specification in the table

### E59 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for higher IQ vs lower IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59_1 | main | Table 7, col (4) Novelty_S, row AI Use × IQ | OLS with controls |  | 4.836 |  |  |  |  | 329 | 0.016 | 0.016 | interaction | outcome_units | 0.02 |  |  |  |  |  | p. 46 ✓ “AI Use × IQ \| \| \| \| 0.016” |  |

*Why est_E59_1 is the main estimate:* Interaction specification in the table

### E60 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for higher specific human capital (lyrics) vs lower specific human capital (lyrics).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60_1 | main | Table 8, col (4) Novelty_S, row AI Use × Specific Human Capital | OLS with controls |  | 4.836 |  |  |  |  | 329 | -0.221● | -0.221 | interaction | outcome_units | 0.1 |  | 0.029 | ● |  |  | p. 47 ✓ “AI Use × Specific Human Capital -0.391● -0.327” | p. 27 ✓ “the interaction was significantly negative for novelty (b = -0.221, p = .029)” |

*Why est_E60_1 is the main estimate:* Interaction specification in the text and table

### E61 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for high specific human capital (lyrics).

*No estimate mapped.*

### E62 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Novelty of lyrics (complete songs), for low specific human capital (lyrics).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | 0.264 | 0.264 | regression_coefficient | outcome_units |  |  | 0.006 |  | t(308) = 2.76 |  | p. 27 ✓ “significantly for novelty (b = 0.264, t(308) = 2.76, p = .006; See Figure 8)” |  |

*Why est_E62_1 is the main estimate:* Simple slope analysis results reported in text

### E63 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E63_1 | main | Table 5, col (4) Usefulness_S, row AI Use | OLS with controls |  | 5.143 |  |  |  |  | 329 | 0.108+ | 0.108 | regression_coefficient | outcome_units | 0.06 |  | 0.075 | + |  |  | p. 44 ✓ “AI Use \| \| \| \| 0.108+” | p. 26 ✓ “and usefulness (b = 0.108, p = .075)” |
| est_E63_2 | robustness | Table 6, col (5) Usefulness_S, row AI Use | With interaction of AI Use and Education |  | 5.143 |  |  |  |  | 329 | 0.113+ | 0.113 | regression_coefficient | outcome_units | 0.06 |  |  | + |  |  | p. 45 ✓ “AI Use \| \| \| \| \| 0.113+” |  |
| est_E63_3 | robustness | Table 7, col (5) Usefulness_S, row AI Use | With interaction of AI Use and IQ |  | 5.143 |  |  |  |  | 329 | 0.108+ | 0.108 | regression_coefficient | outcome_units | 0.06 |  |  | + |  |  | p. 46 ✓ “AI Use \| \| \| \| \| 0.108+” |  |
| est_E63_4 | robustness | Table 8, col (5) Usefulness_S, row AI Use | With interaction of AI Use and Specific Human Capital |  | 5.143 |  |  |  |  | 329 | 0.100+ | 0.1 | regression_coefficient | outcome_units | 0.06 |  |  | + |  |  | p. 47 ✓ “AI Use \| \| \| \| \| 0.100+” |  |

*Why est_E63_1 is the main estimate:* Main specification in the primary results table for this task

### E64 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for higher education vs lower education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E64_1 | main | Table 6, col (5) Usefulness_S, row AI Use × Education | OLS with controls |  | 5.143 |  |  |  |  | 329 | 0.192+ | 0.192 | interaction | outcome_units | 0.1 |  |  | + |  |  | p. 45 ✓ “AI Use × Education \| \| \| \| \| 0.192+” |  |

*Why est_E64_1 is the main estimate:* Interaction specification in the table

### E65 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for higher IQ vs lower IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E65_1 | main | Table 7, col (5) Usefulness_S, row AI Use × IQ | OLS with controls |  | 5.143 |  |  |  |  | 329 | 0.002 | 0.002 | interaction | outcome_units | 0.02 |  |  |  |  |  | p. 46 ✓ “AI Use × IQ \| \| \| \| \| 0.002” |  |

*Why est_E65_1 is the main estimate:* Interaction specification in the table

### E66 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for higher specific human capital (lyrics) vs lower specific human capital (lyrics).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E66_1 | main | Table 8, col (5) Usefulness_S, row AI Use × Specific Human Capital | OLS with controls |  | 5.143 |  |  |  |  | 329 | -0.195● | -0.195 | interaction | outcome_units | 0.08 |  | 0.017 | ● |  |  | p. 47 ✓ “AI Use × Specific Human Capital -0.391” | p. 27 ✓ “usefulness (b = -0.195, p = .017)” |

*Why est_E66_1 is the main estimate:* Interaction specification in the text and table

### E67 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for high specific human capital (lyrics).

*No estimate mapped.*

### E68 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Usefulness of lyrics (complete songs), for low specific human capital (lyrics).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E68_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | 0.223 | 0.223 | regression_coefficient | outcome_units |  |  | 0.006 |  | t(308) = 2.75 |  | p. 27 ✓ “usefulness (b = 0.223, t(308) = 2.75, p = .006)” |  |

*Why est_E68_1 is the main estimate:* Simple slope analysis results reported in text

### E69 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E69_1 | main | Table 5, col (6) Overall Impression_S, row AI Use | OLS with controls |  | 4.944 |  |  |  |  | 329 | 0.087 | 0.087 | regression_coefficient | outcome_units | 0.06 |  |  |  |  |  | p. 44 ✓ “AI Use \| \| \| \| \| \| 0.087” |  |
| est_E69_2 | robustness | Table 6, col (6) Overall Impression_S, row AI Use | With interaction of AI Use and Education |  | 4.944 |  |  |  |  | 329 | 0.092 | 0.092 | regression_coefficient | outcome_units | 0.06 |  |  |  |  |  | p. 45 ✓ “AI Use \| \| \| \| \| \| 0.092” |  |
| est_E69_3 | robustness | Table 7, col (6) Overall Impression_S, row AI Use | With interaction of AI Use and IQ |  | 4.944 |  |  |  |  | 329 | 0.088 | 0.088 | regression_coefficient | outcome_units | 0.06 |  |  |  |  |  | p. 46 ✓ “AI Use \| \| \| \| \| \| 0.088” |  |
| est_E69_4 | robustness | Table 8, col (6) Overall Impression_S, row AI Use | With interaction of AI Use and Specific Human Capital |  | 4.944 |  |  |  |  | 329 | 0.079 | 0.079 | regression_coefficient | outcome_units | 0.06 |  |  |  |  |  | p. 47 ✓ “AI Use \| \| \| \| \| \| 0.079” |  |

*Why est_E69_1 is the main estimate:* Main specification in the primary results table for this task

### E70 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for higher education vs lower education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E70_1 | main | Table 6, col (6) Overall Impression_S, row AI Use × Education | OLS with controls |  | 4.944 |  |  |  |  | 329 | 0.159+ | 0.159 | interaction | outcome_units | 0.1 |  |  | + |  |  | p. 45 ✓ “AI Use × Education \| \| \| \| \| \| 0.159+” |  |

*Why est_E70_1 is the main estimate:* Interaction specification in the table

### E71 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for higher IQ vs lower IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E71_1 | main | Table 7, col (6) Overall Impression_S, row AI Use × IQ | OLS with controls |  | 4.944 |  |  |  |  | 329 | -0.011 | -0.011 | interaction | outcome_units | 0.02 |  |  |  |  |  | p. 46 ✓ “AI Use × IQ \| \| \| \| \| \| -0.011” |  |

*Why est_E71_1 is the main estimate:* Interaction specification in the table

### E72 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for higher specific human capital (lyrics) vs lower specific human capital (lyrics).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E72_1 | main | Table 8, col (6) Overall Impression_S, row AI Use × Specific Human Capital | OLS with controls |  | 4.944 |  |  |  |  | 329 | -0.209● | -0.209 | interaction | outcome_units | 0.08 |  | 0.014 | ● |  |  | p. 47 ✓ “AI Use × Specific Human Capital -0.391● -0.327+ -0” | p. 27 ✓ “and overall impression (b = -0.209, p = .014)” |

*Why est_E72_1 is the main estimate:* Interaction specification in the text and table

### E73 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for high specific human capital (lyrics).

*No estimate mapped.*

### E74 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Overall impression of lyrics (complete songs), for low specific human capital (lyrics).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E74_1 | main | text | Simple slope analysis |  |  |  |  |  |  |  | 0.211 | 0.211 | regression_coefficient | outcome_units |  |  | 0.011 |  | t(308) = 2.568 |  | p. 27 ✓ “and overall impression (b = 0.211, t(308) = 2.568, p = .011)” |  |

*Why est_E74_1 is the main estimate:* Simple slope analysis results reported in text

### E75 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Output similarity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E75_1 | main | text | Cosine similarity |  |  |  |  |  |  |  | 0.014 | 0.014 | regression_coefficient | outcome_units |  |  | 0.008 |  |  |  | p. 29 ✓ “Cosine: b = 0.014, p = .008” |  |
| est_E75_2 | robustness | text | L2 distance |  |  |  |  |  |  |  | -0.014 | -0.014 | regression_coefficient | outcome_units |  |  | 0.007 |  |  |  | p. 29 ✓ “L2 distance: b = -0.014, p = .007” |  |

*Why est_E75_1 is the main estimate:* Effect reported in text

### E76 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Psychological ownership, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E76_1 | main | text | Regression |  |  |  |  |  |  |  | -1.124 | -1.124 | regression_coefficient | outcome_units |  |  | 0.0 |  |  |  | p. 29 ✓ “Results showed using AI significantly reduced participants’ psychological ownership to their creativity product (b = -1.124, p = .000).” |  |

*Why est_E76_1 is the main estimate:* Effect reported in text

### E77 — In Experiment 2: Song Lyric Composition, AI Assistance (Experiment 2) versus Control (Experiment 2) on Creative self-efficacy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E77_1 | main | text | Regression |  |  |  |  |  |  |  | 0.284 | 0.284 | regression_coefficient | outcome_units |  |  | 0.014 |  |  |  | p. 29 ✓ “Different from Experiment 1, AI use in the second study also increases participants’ creative self-efficacy (b = 0.284, p = .014).” |  |

*Why est_E77_1 is the main estimate:* Effect reported in text

### Estimands without a number

- E9: Text describes patterns but prints no numbers for this specific subgroup effect
- E10: Text describes patterns but prints no numbers for this specific subgroup effect
- E13: Pointed to Appendix F for usefulness simple slopes
- E14: Pointed to Appendix F for usefulness simple slopes
- E16: Pointed to online Appendix F
- E17: Pointed to online Appendix F
- E23: Pointed to Appendix F
- E24: Pointed to Appendix F
- E26: Pointed to Appendix F
- E27: Pointed to Appendix F
- E29: Text states similar patterns were observed but reports no specific numbers
- E30: Text states similar patterns were observed but reports no specific numbers
- E31: Text mentions no significant difference but prints no numbers
- E36: Text states effects were negative but not significant, printing no numbers
- E39: Simple slopes for specific human capital were only reported for complete songs context
- E40: Simple slopes for specific human capital were only reported for complete songs context
- E44: Text states effects were negative but not significant, printing no numbers
- E47: Simple slopes for specific human capital were only reported for complete songs context
- E48: Simple slopes for specific human capital were only reported for complete songs context
- E52: Text states effects were negative but not significant, printing no numbers
- E55: Simple slopes for specific human capital were only reported for complete songs context
- E56: Simple slopes for specific human capital were only reported for complete songs context
- E61: Text states effects were negative but not statistically significant across all dimensions, printing no numbers
- E67: Text states effects were negative but not statistically significant across all dimensions, printing no numbers
- E73: Text states effects were negative but not statistically significant across all dimensions, printing no numbers

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 15 ✓) |
| research_design | "lab_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 15 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 299 (p. 24 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 16 ✓) |
| focus_topic | "inequality" (p. 3 ✓) |
| focus_topic_secondary | ["productivity", "substitute_complement"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 7 ✓) |
| study_notes | "The paper features two distinct experiments. Experiment 1 is conducted in a behavioral lab, while Experiment 2 is conducted online. The study is coded as a lab_rct based on Experiment 1." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Flash fiction writing" |
| task_label | "thinking_creatively" (p. 16 ✓) |
| soc_major_group | "27" (p. 16 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | "First experiment: Writing flash fiction." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Experiment 1)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "university students and professionals across various industries in China" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["China"] (p. 16 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "completed the task without AI assistance" (p. 16 ✓) |
| arm_notes | "Control condition for Experiment 1." |
| ai_model | null |
| ai_role | "none" (p. 16 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Assistance (Experiment 1)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "university students and professionals across various industries in China" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 16 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["China"] (p. 16 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "used generative AI (GPT-4) to compose a flash-fiction of under 500 Chinese characters" (p. 16 ✓) |
| arm_notes | "Treatment condition for Experiment 1." |
| ai_model | "GPT-4" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 15 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Song lyric composition" |
| task_label | "thinking_creatively" (p. 5 ✓) |
| soc_major_group | "27" (p. 5 ✓) |
| task_structure | "open_ended" (p. 25 ✓) |
| task_embodiment | "remote" (p. 23 ✓) |
| task_notes | "Second experiment task." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control (Experiment 2)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 23 ✓) |
| sample_population | "individuals with varying levels of lyric-writing skills, including individuals with prior writing and publication experience" (p. 22 ✓) |
| sample_population_type | "general_population" (p. 22 ✓) |
| sample_expertise | "mixed" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 23 ✓) |
| n_arm | null (p. 23 ✓) |
| arm_description | "composed lyrics without AI support" (p. 23 ✓) |
| arm_notes | "Control condition for Experiment 2." |
| ai_model | null |
| ai_role | "none" (p. 23 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI Assistance (Experiment 2)" |
| is_baseline | false |
| control_type | null (p. 23 ✓) |
| sample_population | "individuals with varying levels of lyric-writing skills, including individuals with prior writing and publication experience" (p. 22 ✓) |
| sample_population_type | "general_population" (p. 22 ✓) |
| sample_expertise | "mixed" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["China"] (p. 23 ✓) |
| n_arm | null (p. 23 ✓) |
| arm_description | "an AI-assisted group" (p. 23 ✓) |
| arm_notes | "Treatment condition for Experiment 2." |
| ai_model | "GPT-4" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 15 ✓) |
| ai_use_required | "required" (p. 23 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 23 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 132 result row(s) (52 reference-arm rows, 104 marked main). Quotes found: 283/283.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Novelty of flash fiction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 1 Novelty, row AI Use |
| T1 | T1 | C | Novelty of flash fiction | full sample |  | main | ✓ |  |  |  | 0.403● | 0.19 | 0.035 | Table 2, col Model 1 Novelty, row AI Use |
| T1 | T1 | C | Novelty of flash fiction | full sample |  | robustness |  |  |  |  | 0.382● | 0.19 | ● | Table 2, col Model 2a Novelty, row AI Use |
| T1 | T1 | C | Novelty of flash fiction | full sample |  | robustness |  |  |  |  | 0.361● | 0.18 | ● | Table 2, col Model 2b Novelty, row AI Use |
| T1 | T1 | C | Novelty of flash fiction | full sample |  | robustness |  |  |  |  | 0.386● | 0.19 | ● | Table 2, col Model 3 Novelty, row AI Use |
| T1 | C |  | Novelty of flash fiction | higher education vs lower education |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 2a Novelty, row AI Use × Education |
| T1 | T1 | C | Novelty of flash fiction | higher education vs lower education |  | main | ✓ |  |  |  | 0.480● | 0.2 | 0.015 | Table 2, col Model 2a Novelty, row AI Use × Education |
| T1 | C |  | Novelty of flash fiction | high education |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Novelty of flash fiction | high education |  | main | ✓ |  |  |  | 0.774 |  | 0.001 | text |
| T1 | C |  | Novelty of flash fiction | low education |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Novelty of flash fiction | low education |  | main | ✓ |  |  |  | -0.010 |  | 0.968 | text |
| T1 | C |  | Novelty of flash fiction | higher IQ vs lower IQ |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 2b Novelty, row AI Use × IQ |
| T1 | T1 | C | Novelty of flash fiction | higher IQ vs lower IQ |  | main | ✓ |  |  |  | 0.193●● | 0.07 | 0.008 | Table 2, col Model 2b Novelty, row AI Use × IQ |
| T1 | C |  | Novelty of flash fiction | high IQ |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Novelty of flash fiction | high IQ |  | main | ✓ |  |  |  | 0.869 |  | 0.003 | text |
| T1 | C |  | Novelty of flash fiction | low IQ |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Novelty of flash fiction | low IQ |  | main | ✓ |  |  |  | -0.147 |  | 0.537 | text |
| T1 | C |  | Novelty of flash fiction | higher specific human capital (writing) vs lower specific human capital (writing) |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 3 Novelty, row AI Use × Specific Human Capital |
| T1 | T1 | C | Novelty of flash fiction | higher specific human capital (writing) vs lower specific human capital (writing) |  | main | ✓ |  |  |  | -0.341 | 0.25 | 0.169 | Table 2, col Model 3 Novelty, row AI Use × Specific Human Capital |
| T1 | C |  | Usefulness of flash fiction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 1 Usefulness, row AI Use |
| T1 | T1 | C | Usefulness of flash fiction | full sample |  | main | ✓ |  |  |  | 0.352● | 0.16 | 0.032 | Table 2, col Model 1 Usefulness, row AI Use |
| T1 | T1 | C | Usefulness of flash fiction | full sample |  | robustness |  |  |  |  | 0.339● | 0.16 | ● | Table 2, col Model 2a Usefulness, row AI Use |
| T1 | T1 | C | Usefulness of flash fiction | full sample |  | robustness |  |  |  |  | 0.329● | 0.16 | ● | Table 2, col Model 2b Usefulness, row AI Use |
| T1 | T1 | C | Usefulness of flash fiction | full sample |  | robustness |  |  |  |  | 0.321● | 0.16 | ● | Table 2, col Model 3 Usefulness, row AI Use |
| T1 | C |  | Usefulness of flash fiction | higher education vs lower education |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 2a Usefulness, row AI Use × Education |
| T1 | T1 | C | Usefulness of flash fiction | higher education vs lower education |  | main | ✓ |  |  |  | 0.295 | 0.19 | 0.118 | Table 2, col Model 2a Usefulness, row AI Use × Education |
| T1 | C |  | Usefulness of flash fiction | higher IQ vs lower IQ |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 2b Usefulness, row AI Use × IQ |
| T1 | T1 | C | Usefulness of flash fiction | higher IQ vs lower IQ |  | main | ✓ |  |  |  | 0.106+ | 0.06 | 0.06 | Table 2, col Model 2b Usefulness, row AI Use × IQ |
| T1 | C |  | Usefulness of flash fiction | higher specific human capital (writing) vs lower specific human capital (writing) |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 3 Usefulness, row AI Use × Specific Human Capital |
| T1 | T1 | C | Usefulness of flash fiction | higher specific human capital (writing) vs lower specific human capital (writing) |  | main | ✓ |  |  |  | -0.600●● | 0.2 | 0.003 | Table 2, col Model 3 Usefulness, row AI Use × Specific Human Capital |
| T1 | C |  | Usefulness of flash fiction | high specific human capital (writing) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Usefulness of flash fiction | high specific human capital (writing) |  | main | ✓ |  |  |  | -0.065 |  | 0.758 | text |
| T1 | C |  | Usefulness of flash fiction | low specific human capital (writing) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Usefulness of flash fiction | low specific human capital (writing) |  | main | ✓ |  |  |  | 0.706 |  | 0.001 | text |
| T1 | C |  | Overall impression of flash fiction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 1 Overall Impression, row AI Use |
| T1 | T1 | C | Overall impression of flash fiction | full sample |  | main | ✓ |  |  |  | 0.370● | 0.15 | 0.015 | Table 2, col Model 1 Overall Impression, row AI Use |
| T1 | T1 | C | Overall impression of flash fiction | full sample |  | robustness |  |  |  |  | 0.357● | 0.15 | ● | Table 2, col Model 2a Overall Impression, row AI Use |
| T1 | T1 | C | Overall impression of flash fiction | full sample |  | robustness |  |  |  |  | 0.340● | 0.15 | ● | Table 2, col Model 2b Overall Impression, row AI Use |
| T1 | T1 | C | Overall impression of flash fiction | full sample |  | robustness |  |  |  |  | 0.349● | 0.15 | ● | Table 2, col Model 3 Overall Impression, row AI Use |
| T1 | C |  | Overall impression of flash fiction | higher education vs lower education |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 2a Overall Impression, row AI Use × Education |
| T1 | T1 | C | Overall impression of flash fiction | higher education vs lower education |  | main | ✓ |  |  |  | 0.309+ | 0.17 | 0.064 | Table 2, col Model 2a Overall Impression, row AI Use × Education |
| T1 | C |  | Overall impression of flash fiction | higher IQ vs lower IQ |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 2b Overall Impression, row AI Use × IQ |
| T1 | T1 | C | Overall impression of flash fiction | higher IQ vs lower IQ |  | main | ✓ |  |  |  | 0.140● | 0.07 | 0.041 | Table 2, col Model 2b Overall Impression, row AI Use × IQ |
| T1 | C |  | Overall impression of flash fiction | higher specific human capital (writing) vs lower specific human capital (writing) |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Model 3 Overall Impression, row AI Use × Specific Human Capital |
| T1 | T1 | C | Overall impression of flash fiction | higher specific human capital (writing) vs lower specific human capital (writing) |  | main | ✓ |  |  |  | -0.404● | 0.2 | 0.047 | Table 2, col Model 3 Overall Impression, row AI Use × Specific Human Capital |
| T1 | C |  | Psychological ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Psychological ownership | full sample |  | main | ✓ |  |  |  | -1.239 |  | 0.001 | text |
| T2 | C2 |  | Novelty of lyrics (lyrics only) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (2) Novelty_L, row AI Use |
| T2 | T2 | C2 | Novelty of lyrics (lyrics only) | full sample |  | main | ✓ |  |  |  | 0.087 | 0.11 |  | Table 4, col (2) Novelty_L, row AI Use |
| T2 | T2 | C2 | Novelty of lyrics (lyrics only) | full sample |  | robustness |  |  |  |  | 0.100 | 0.11 |  | Table 6, col (1) Novelty_L, row AI Use |
| T2 | T2 | C2 | Novelty of lyrics (lyrics only) | full sample |  | robustness |  |  |  |  | 0.083 | 0.11 |  | Table 7, col (1) Novelty_L, row AI Use |
| T2 | T2 | C2 | Novelty of lyrics (lyrics only) | full sample |  | robustness |  |  |  |  | 0.074 | 0.11 |  | Table 8, col (1) Novelty_L, row AI Use |
| T2 | C2 |  | Novelty of lyrics (lyrics only) | higher education vs lower education |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) Novelty_L, row AI Use × Education |
| T2 | T2 | C2 | Novelty of lyrics (lyrics only) | higher education vs lower education |  | main | ✓ |  |  |  | 0.407●● | 0.15 | 0.008 | Table 6, col (1) Novelty_L, row AI Use × Education |
| T2 | C2 |  | Novelty of lyrics (lyrics only) | high education |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Novelty of lyrics (lyrics only) | high education |  | main | ✓ |  |  |  | 0.389 |  | 0.013 | text |
| T2 | C2 |  | Novelty of lyrics (lyrics only) | higher IQ vs lower IQ |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Novelty_L, row AI Use × IQ |
| T2 | T2 | C2 | Novelty of lyrics (lyrics only) | higher IQ vs lower IQ |  | main | ✓ |  |  |  | 0.076+ | 0.04 | + | Table 7, col (1) Novelty_L, row AI Use × IQ |
| T2 | C2 |  | Novelty of lyrics (lyrics only) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1) Novelty_L, row AI Use × Specific Human Capital |
| T2 | T2 | C2 | Novelty of lyrics (lyrics only) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | main | ✓ |  |  |  | -0.391● | 0.16 | 0.017 | Table 8, col (1) Novelty_L, row AI Use × Specific Human Capital |
| T2 | C2 |  | Usefulness of lyrics (lyrics only) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (4) Usefulness_L, row AI Use |
| T2 | T2 | C2 | Usefulness of lyrics (lyrics only) | full sample |  | main | ✓ |  |  |  | 0.079 | 0.11 |  | Table 4, col (4) Usefulness_L, row AI Use |
| T2 | T2 | C2 | Usefulness of lyrics (lyrics only) | full sample |  | robustness |  |  |  |  | 0.090 | 0.11 |  | Table 6, col (2) Usefulness_L, row AI Use |
| T2 | T2 | C2 | Usefulness of lyrics (lyrics only) | full sample |  | robustness |  |  |  |  | 0.077 | 0.11 |  | Table 7, col (2) Usefulness_L, row AI Use |
| T2 | T2 | C2 | Usefulness of lyrics (lyrics only) | full sample |  | robustness |  |  |  |  | 0.068 | 0.11 |  | Table 8, col (2) Usefulness_L, row AI Use |
| T2 | C2 |  | Usefulness of lyrics (lyrics only) | higher education vs lower education |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (2) Usefulness_L, row AI Use × Education |
| T2 | T2 | C2 | Usefulness of lyrics (lyrics only) | higher education vs lower education |  | main | ✓ |  |  |  | 0.341● | 0.15 | 0.021 | Table 6, col (2) Usefulness_L, row AI Use × Education |
| T2 | C2 |  | Usefulness of lyrics (lyrics only) | high education |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Usefulness of lyrics (lyrics only) | high education |  | main | ✓ |  |  |  | 0.333 |  | 0.027 | text |
| T2 | C2 |  | Usefulness of lyrics (lyrics only) | higher IQ vs lower IQ |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (2) Usefulness_L, row AI Use × IQ |
| T2 | T2 | C2 | Usefulness of lyrics (lyrics only) | higher IQ vs lower IQ |  | main | ✓ |  |  |  | 0.042 | 0.04 |  | Table 7, col (2) Usefulness_L, row AI Use × IQ |
| T2 | C2 |  | Usefulness of lyrics (lyrics only) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (2) Usefulness_L, row AI Use × Specific Human Capital |
| T2 | T2 | C2 | Usefulness of lyrics (lyrics only) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | main | ✓ |  |  |  | -0.327+ | 0.17 | 0.056 | Table 8, col (2) Usefulness_L, row AI Use × Specific Human Capital |
| T2 | C2 |  | Overall impression of lyrics (lyrics only) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (6) Overall Impression_L, row AI Use |
| T2 | T2 | C2 | Overall impression of lyrics (lyrics only) | full sample |  | main | ✓ |  |  |  | 0.097 | 0.12 |  | Table 4, col (6) Overall Impression_L, row AI Use |
| T2 | T2 | C2 | Overall impression of lyrics (lyrics only) | full sample |  | robustness |  |  |  |  | 0.113 | 0.12 |  | Table 6, col (3) Overall Impression_L, row AI Use |
| T2 | T2 | C2 | Overall impression of lyrics (lyrics only) | full sample |  | robustness |  |  |  |  | 0.095 | 0.12 |  | Table 7, col (3) Overall Impression_L, row AI Use |
| T2 | T2 | C2 | Overall impression of lyrics (lyrics only) | full sample |  | robustness |  |  |  |  | 0.088 | 0.12 |  | Table 8, col (3) Overall Impression_L, row AI Use |
| T2 | C2 |  | Overall impression of lyrics (lyrics only) | higher education vs lower education |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (3) Overall Impression_L, row AI Use × Education |
| T2 | T2 | C2 | Overall impression of lyrics (lyrics only) | higher education vs lower education |  | main | ✓ |  |  |  | 0.489●● | 0.16 | 0.002 | Table 6, col (3) Overall Impression_L, row AI Use × Education |
| T2 | C2 |  | Overall impression of lyrics (lyrics only) | high education |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Overall impression of lyrics (lyrics only) | high education |  | main | ✓ |  |  |  | 0.461 |  | 0.004 | text |
| T2 | C2 |  | Overall impression of lyrics (lyrics only) | higher IQ vs lower IQ |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (3) Overall Impression_L, row AI Use × IQ |
| T2 | T2 | C2 | Overall impression of lyrics (lyrics only) | higher IQ vs lower IQ |  | main | ✓ |  |  |  | 0.050 | 0.04 |  | Table 7, col (3) Overall Impression_L, row AI Use × IQ |
| T2 | C2 |  | Overall impression of lyrics (lyrics only) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (3) Overall Impression_L, row AI Use × Specific Human Capital |
| T2 | T2 | C2 | Overall impression of lyrics (lyrics only) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | main | ✓ |  |  |  | -0.283+ | 0.17 | 0.091 | Table 8, col (3) Overall Impression_L, row AI Use × Specific Human Capital |
| T2 | C2 |  | Novelty of lyrics (complete songs) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Novelty_S, row AI Use |
| T2 | T2 | C2 | Novelty of lyrics (complete songs) | full sample |  | main | ✓ |  |  |  | 0.133+ | 0.07 | 0.061 | Table 5, col (2) Novelty_S, row AI Use |
| T2 | T2 | C2 | Novelty of lyrics (complete songs) | full sample |  | robustness |  |  |  |  | 0.137+ | 0.07 | + | Table 6, col (4) Novelty_S, row AI Use |
| T2 | T2 | C2 | Novelty of lyrics (complete songs) | full sample |  | robustness |  |  |  |  | 0.132+ | 0.07 | + | Table 7, col (4) Novelty_S, row AI Use |
| T2 | T2 | C2 | Novelty of lyrics (complete songs) | full sample |  | robustness |  |  |  |  | 0.124+ | 0.07 | + | Table 8, col (4) Novelty_S, row AI Use |
| T2 | C2 |  | Novelty of lyrics (complete songs) | higher education vs lower education |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (4) Novelty_S, row AI Use × Education |
| T2 | T2 | C2 | Novelty of lyrics (complete songs) | higher education vs lower education |  | main | ✓ |  |  |  | 0.146 | 0.11 |  | Table 6, col (4) Novelty_S, row AI Use × Education |
| T2 | C2 |  | Novelty of lyrics (complete songs) | higher IQ vs lower IQ |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (4) Novelty_S, row AI Use × IQ |
| T2 | T2 | C2 | Novelty of lyrics (complete songs) | higher IQ vs lower IQ |  | main | ✓ |  |  |  | 0.016 | 0.02 |  | Table 7, col (4) Novelty_S, row AI Use × IQ |
| T2 | C2 |  | Novelty of lyrics (complete songs) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (4) Novelty_S, row AI Use × Specific Human Capital |
| T2 | T2 | C2 | Novelty of lyrics (complete songs) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | main | ✓ |  |  |  | -0.221● | 0.1 | 0.029 | Table 8, col (4) Novelty_S, row AI Use × Specific Human Capital |
| T2 | C2 |  | Novelty of lyrics (complete songs) | low specific human capital (lyrics) |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Novelty of lyrics (complete songs) | low specific human capital (lyrics) |  | main | ✓ |  |  |  | 0.264 |  | 0.006 | text |
| T2 | C2 |  | Usefulness of lyrics (complete songs) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (4) Usefulness_S, row AI Use |
| T2 | T2 | C2 | Usefulness of lyrics (complete songs) | full sample |  | main | ✓ |  |  |  | 0.108+ | 0.06 | 0.075 | Table 5, col (4) Usefulness_S, row AI Use |
| T2 | T2 | C2 | Usefulness of lyrics (complete songs) | full sample |  | robustness |  |  |  |  | 0.113+ | 0.06 | + | Table 6, col (5) Usefulness_S, row AI Use |
| T2 | T2 | C2 | Usefulness of lyrics (complete songs) | full sample |  | robustness |  |  |  |  | 0.108+ | 0.06 | + | Table 7, col (5) Usefulness_S, row AI Use |
| T2 | T2 | C2 | Usefulness of lyrics (complete songs) | full sample |  | robustness |  |  |  |  | 0.100+ | 0.06 | + | Table 8, col (5) Usefulness_S, row AI Use |
| T2 | C2 |  | Usefulness of lyrics (complete songs) | higher education vs lower education |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (5) Usefulness_S, row AI Use × Education |
| T2 | T2 | C2 | Usefulness of lyrics (complete songs) | higher education vs lower education |  | main | ✓ |  |  |  | 0.192+ | 0.1 | + | Table 6, col (5) Usefulness_S, row AI Use × Education |
| T2 | C2 |  | Usefulness of lyrics (complete songs) | higher IQ vs lower IQ |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (5) Usefulness_S, row AI Use × IQ |
| T2 | T2 | C2 | Usefulness of lyrics (complete songs) | higher IQ vs lower IQ |  | main | ✓ |  |  |  | 0.002 | 0.02 |  | Table 7, col (5) Usefulness_S, row AI Use × IQ |
| T2 | C2 |  | Usefulness of lyrics (complete songs) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (5) Usefulness_S, row AI Use × Specific Human Capital |
| T2 | T2 | C2 | Usefulness of lyrics (complete songs) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | main | ✓ |  |  |  | -0.195● | 0.08 | 0.017 | Table 8, col (5) Usefulness_S, row AI Use × Specific Human Capital |
| T2 | C2 |  | Usefulness of lyrics (complete songs) | low specific human capital (lyrics) |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Usefulness of lyrics (complete songs) | low specific human capital (lyrics) |  | main | ✓ |  |  |  | 0.223 |  | 0.006 | text |
| T2 | C2 |  | Overall impression of lyrics (complete songs) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (6) Overall Impression_S, row AI Use |
| T2 | T2 | C2 | Overall impression of lyrics (complete songs) | full sample |  | main | ✓ |  |  |  | 0.087 | 0.06 |  | Table 5, col (6) Overall Impression_S, row AI Use |
| T2 | T2 | C2 | Overall impression of lyrics (complete songs) | full sample |  | robustness |  |  |  |  | 0.092 | 0.06 |  | Table 6, col (6) Overall Impression_S, row AI Use |
| T2 | T2 | C2 | Overall impression of lyrics (complete songs) | full sample |  | robustness |  |  |  |  | 0.088 | 0.06 |  | Table 7, col (6) Overall Impression_S, row AI Use |
| T2 | T2 | C2 | Overall impression of lyrics (complete songs) | full sample |  | robustness |  |  |  |  | 0.079 | 0.06 |  | Table 8, col (6) Overall Impression_S, row AI Use |
| T2 | C2 |  | Overall impression of lyrics (complete songs) | higher education vs lower education |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (6) Overall Impression_S, row AI Use × Education |
| T2 | T2 | C2 | Overall impression of lyrics (complete songs) | higher education vs lower education |  | main | ✓ |  |  |  | 0.159+ | 0.1 | + | Table 6, col (6) Overall Impression_S, row AI Use × Education |
| T2 | C2 |  | Overall impression of lyrics (complete songs) | higher IQ vs lower IQ |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (6) Overall Impression_S, row AI Use × IQ |
| T2 | T2 | C2 | Overall impression of lyrics (complete songs) | higher IQ vs lower IQ |  | main | ✓ |  |  |  | -0.011 | 0.02 |  | Table 7, col (6) Overall Impression_S, row AI Use × IQ |
| T2 | C2 |  | Overall impression of lyrics (complete songs) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (6) Overall Impression_S, row AI Use × Specific Human Capital |
| T2 | T2 | C2 | Overall impression of lyrics (complete songs) | higher specific human capital (lyrics) vs lower specific human capital (lyrics) |  | main | ✓ |  |  |  | -0.209● | 0.08 | 0.014 | Table 8, col (6) Overall Impression_S, row AI Use × Specific Human Capital |
| T2 | C2 |  | Overall impression of lyrics (complete songs) | low specific human capital (lyrics) |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Overall impression of lyrics (complete songs) | low specific human capital (lyrics) |  | main | ✓ |  |  |  | 0.211 |  | 0.011 | text |
| T2 | C2 |  | Output similarity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Output similarity | full sample |  | main | ✓ |  |  |  | 0.014 |  | 0.008 | text |
| T2 | T2 | C2 | Output similarity | full sample |  | robustness |  |  |  |  | -0.014 |  | 0.007 | text |
| T2 | C2 |  | Psychological ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Psychological ownership | full sample |  | main | ✓ |  |  |  | -1.124 |  | 0.0 | text |
| T2 | C2 |  | Creative self-efficacy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Creative self-efficacy | full sample |  | main | ✓ |  |  |  | 0.284 |  | 0.014 | text |

### Checks: 8 failing, 384 warnings

- **fail** `tasks[0].results[18].effect:se` number_not_in_quote: se = 0.25 does not appear in its quote
- **fail** `tasks[0].results[35].effect:se` number_not_in_quote: se = 0.15 does not appear in its quote
- **fail** `tasks[0].results[40].effect:se` number_not_in_quote: se = 0.17 does not appear in its quote
- **fail** `tasks[0].results[42].effect:se` number_not_in_quote: se = 0.07 does not appear in its quote
- **fail** `tasks[1].results[25].effect:se` number_not_in_quote: se = 0.17 does not appear in its quote
- **fail** `tasks[1].results[38].effect:se` number_not_in_quote: se = 0.17 does not appear in its quote
- **fail** `tasks[1].results[49].effect:se` number_not_in_quote: se = 0.1 does not appear in its quote
- **fail** `tasks[1].results[53].effect:se` number_not_in_quote: se = 0.06 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[42].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 162 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.2 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 329 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 12 of 12
- estimands: 77 in both runs, 0 only here, 0 only in r2
- estimates: 80 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 6/8, arms 32/32
- design cells over 0 runs and the primary: 50 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'yes' by 2 of 3 readings; also no (1)
- `study.focus_topic_secondary`: ('substitute_complement',) by 2 of 3 readings; also ('productivity', 'substitute_complement') (1)
- `tasks[0].task_label`: 'thinking_creatively' by 2 of 3 readings; also writing_editing (1)
- `tasks[1].task_label`: 'thinking_creatively' by 2 of 3 readings; also writing_editing (1)
