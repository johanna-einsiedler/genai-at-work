# The abstract's claims — Human direction drives creativity with large language models (499475fb7ae5)

Two calls run 2026-11-17 12:41 with gemini-3.1-pro-preview, prompt version de773e57b5; 7,283 input and 6,407 output tokens, about $0.09. The abstract from the pool (not found in the PDF); the introduction pp. 2–5 (6,596 characters, ending at heading: Results), 34 sentences.

8 sentences, 3 results: 1 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 1 consistent, 2 partial, 0 none; 0/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Large language models (LLMs) can generate ideas, stories, and other creative content with seemingly minimal human input. |  |  |  |  |  |  |
| A2 | background | Yet whether creative work can now be delegated to LLMs—or whether human direction remains crucial—is currently unclear, partly because we lack tools to measure how people collaborate with them. |  |  |  |  |  |  |
| A3 | method | Here we introduce Creative Direction (CD), a construct scored automatically from human–LLM chat transcripts that captures the extent to which people direct rather than delegate creative work by contributing their own ideas and critically refining model suggestions. |  |  |  |  |  |  |
| A4 | method | We studied CD across two controlled experiments using ChatGPT (N = 234; N = 205), a preregistered replication with Google Gemini (N = 157), and 6,290 naturalistic chat interactions. | two, 234, 205, 157, 6,290 |  |  |  |  |  |
| A5 | result | Across all samples, people who exercised more CD during brainstorming and writing tasks consistently produced more original content with LLMs (meta-analytic r = .28, 95% CI [.25, .32]), an effect that held beyond simple interaction frequency. | .28, 95%, .25, .32 | I33 (p. 5): “In all samples, CD robustly predicted creative performance (meta-analytic r = .28) beyond simply how much people interacted with the model.” | E5_main, E6_main, E7_main, E8_main, E9_robustness, E10_robustness, E11_robustness, E12_robustness | partial | 95% (abstract): not printed | The record contains individual sample correlations between creative direction and creativity, as well as partial correlations controlling for interaction frequency, but it lacks the overall meta-analytic estimate (r = .28) and its 95% confidence interval [.25, .32]. |
| A6 | result | People who were already more creative without LLM assistance performed better on creative tasks with LLMs, which was mediated by their tendency to direct more. |  |  | E22_main, E23_main | partial |  | The record reports indirect mediation effects on creativity that support a mediation process, but it does not explicitly specify that the independent variable used was baseline creativity without LLM assistance. (note: The introduction discusses the baseline creativity effect in prior work but does not explicitly restate this specific mediation finding for the current study.) |
| A7 | result | CD also countered the so-called “homogenization effect”—the tendency for LLMs to generate the same kinds of ideas across users: higher direction reduced semantic similarity in the group, making people’s ideas more distinct. |  | I34 (p. 5): “CD also predicted the diversity of LLM-assisted work, suggesting that homogenization is not an inevitable consequence of LLM use, but depends in part on whether people direct or delegate the creative process.” | E13_main, E13_supp1, E13_supp2, E14_main, E14_supp1, E15_main | consistent |  |  |
| A8 | implication | We therefore show that creative outcomes with LLMs are shaped by people’s tendency to direct or delegate the creative process. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “Across all samples, people who exercised more CD during brainstorming and writing tasks consistently produced more original content with LLMs (meta-analytic r = .28, 95% CI [.25, .32]), an effect that held beyond simple interaction frequency.” — The record contains individual sample correlations between creative direction and creativity, as well as partial correlations controlling for interaction frequency, but it lacks the overall meta-analytic estimate (r = .28) and its 95% confidence interval [.25, .32].
- **A6** (partial): “People who were already more creative without LLM assistance performed better on creative tasks with LLMs, which was mediated by their tendency to direct more.” — The record reports indirect mediation effects on creativity that support a mediation process, but it does not explicitly specify that the independent variable used was baseline creativity without LLM assistance.

## Main estimates no claim rests on

- E1_main: In Sample 1 Title generation, LLM Chat versus Solo on Product creativity, for full sample. — 0.82 (text)
- E2_main: In Sample 1 Design solutions, LLM Chat versus Solo on Product creativity, for full sample. — 2.03 (text)
- E3_main: In Sample 1 Title generation, LLM Chat versus Solo on Output similarity (homogenization), for full sample. — - 0.25 (text)
- E4_main: In Sample 1 Design solutions, LLM Chat versus Solo on Output similarity (homogenization), for full sample. — 1.10 (text)
- E16_main: In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Creative Direction (CD), for full sample. — None (Figure 4, row S1: ChatGPT, idea generation)
- E17_main: In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Creative Direction (CD), for full sample. — None (Figure 4, row S2: ChatGPT, personal writing)
- E18_main: In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Creative Direction (CD), for full sample. — None (Figure 4, row S3: Gemini, preregistered)
- E19_main: In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Creative Direction (CD), for full sample. — None (Figure 4, row S4: WildChat, naturalistic)
- E20_main: In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Creative Direction (CD), for full sample. — .35 (text)
- E21_main: In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Creative Direction (CD), for full sample. — .26 (text)
- E24_robustness: In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. — .30 (text)
- E25_robustness: In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Product creativity, for full sample. — .01 (text)
- E26_robustness: In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Product creativity, for full sample. — .09 (text)
- E27_robustness: In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. — .07 (text)
- E28_robustness: In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Product creativity, for full sample. — .24 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E5_main | main | In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Product creativity, for full sample. | 0.28 | A5 |
| E6_main | main | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. | 0.26 | A5 |
| E7_main | main | In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Product creativity, for full sample. | 0.36 | A5 |
| E8_main | main | In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Product creativity, for full samp | 0.28 | A5 |
| E9_robustness | main | In Sample 1 Title generation, LLM Chat versus Sample 1 No Comparison on Product creativity, for full sample. | .20 | A5 |
| E10_robustness | main | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. | .20 | A5 |
| E11_robustness | main | In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Product creativity, for full sample. | .26 | A5 |
| E12_robustness | main | In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Product creativity, for full samp | .28 | A5 |
| E22_main | main | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. | 0.053 | A6 |
| E23_main | main | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Product creativity, for full sample. | 0.043 | A6 |
| E13_main | main | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Output similarity (homogenization), for h | 0.97 | A7 |
| E13_supp1 | supporting | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Output similarity (homogenization), for h | 0.72 | A7 |
| E13_supp2 | supporting | In Sample 2 Personal writing, ChatGPT Writing versus Sample 2 No Comparison on Output similarity (homogenization), for h | 0.54 | A7 |
| E14_main | main | In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Output similarity (homogenization), for ab | 0.65 | A7 |
| E14_supp1 | supporting | In Sample 3 Personal writing, Gemini Writing versus Sample 3 No Comparison on Output similarity (homogenization), for ab | 0.48 | A7 |
| E15_main | main | In Sample 4 Naturalistic chats, WildChat Interactions versus Sample 4 No Comparison on Output similarity (homogenization | 0.06 | A7 |
