# The abstract's claims — Bringing Everyone to the Table: An Experimental Study of LLM-Facilitated Group Decision Making (0281d68636ec)

Two calls run 2026-11-01 08:38 with gemini-3.1-pro-preview, prompt version de773e57b5; 6,623 input and 5,801 output tokens, about $0.08. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (4,937 characters, ending at heading: 2 Related Work), 19 sentences.

16 sentences, 2 results: 0 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Group decision-making often suffers from uneven information sharing, hindering decision quality. |  |  |  |  |  |  |
| A2 | background | While large language models (LLMs) have been widely studied as aids for individuals, their potential to support groups of users, potentially as facilitators, is relatively underexplored. |  |  |  |  |  |  |
| A3 | method | We present a pre-registered randomized experiment with 1,475 participants assigned to 281 live groups completing a hidden profile task—selecting an optimal city for a hypothetical sporting event—under one of four facilitation conditions: no facilitation, a one-time message prompting information sharing, a human facilitator, or an LLM (GPT-4o) facilitator. | 1,475, 281, one, four, one-time, 4 |  |  |  |  |  |
| A4 | result | We find that LLM facilitation increased information shared within a discussion by raising the minimum level of engagement with the task among group members, and that these gains came at limited cost in terms of participants’ attitudes towards the task, their group, or their facilitator. |  | I17 (p. 2): “We find that LLM facilitation increased the volume and breadth of information shared, without negatively impacting self-reported attitudes of group cohesion and productivity.” | E1_1, E7_1, E8_1, E9_1, E12_1, E25_1, E26_1, E27_1 | partial |  | The record includes estimates for the increase in information shared (volume and breadth) and minimum engagement, as well as some attitudes towards the facilitator, but it lacks estimates for participants' attitudes towards the task, group cohesion, and productivity. |
| A5 | result | Whether by human or AI, there was no significant effect of facilitation on the final decision outcome, suggesting that even substantial but partial increases in information sharing were insufficient to overcome the hidden profile effect studied. |  | I18 (p. 2): “However, despite the increased information sharing, groups still made suboptimal decisions, emphasizing the strength of the biases at play and motivating research into algorithmic facilitation tools that are targeted at overcoming well-documented biases in group discussion and” | E13_1 | partial |  | The record includes an estimate showing no significant effect of LLM facilitation on the optimal decision rate, but it lacks an estimate for the effect of human facilitation on the final decision outcome. |
| A6 | other | To support the design and evaluation of LLM-mediated group decision-making systems, we release our data and our experimental platform, the Group-AI Interaction Laboratory (GRAIL), as an open-source tool. |  |  |  |  |  |  |
| A7 | other | CCS Concepts:•Human-centered computing → Empirical studies in collaborative and social computing. |  |  |  |  |  |  |
| A8 | other | Additional Key Words and Phrases: decision making, human-AI interaction, collective intelligence, experiments ACM Reference Format: Mohammed Alsobay, David M. Rothschild, Jake M. Hofman, and Daniel G. Goldstein. |  |  |  |  |  |  |
| A9 | other | Bringing Everyone to the Table: An Experimental Study of LLM-Facilitated Group Decision Making .Proc. |  |  |  |  |  |  |
| A10 | other | ACM Hum.-Comput. |  |  |  |  |  |  |
| A11 | other | Interact.10, 6, Article CSCW059 (October 2026), 36 pages. https://doi.org/10.1145/3816907 1 Introduction From tribal councils to committee meetings, group decision-making is a cornerstone of human societal behavior across eras and cultures. | 10, 6, 059, 2026, 36, 10.1145/3816907, 1 |  |  |  |  |  (note: This sentence mixes boilerplate publication metadata with the beginning of the introduction.) |
| A12 | background | Groups are assembled to make decisions in critical functions such as hiring [72], patient care [18], and crisis response [40], and factors moderating the performance of groups have been studied extensively [1, 23, 32, 36, 37, 46]. | 72, 18, 40, 1, 23, 32, 36, 37, 46 |  |  |  |  |  |
| A13 | background | Although group-based tasks are ubiquitous in work environments, groups face challenges such as social loafing [ 38], groupthink [6], and polarization [26], as well as various biases in information sharing, discussion, and evaluation [50, 60, 67]. | 38, 6, 26, 50, 60, 67 |  |  |  |  |  |
| A14 | background | Many efforts have been made to measure group aptitude and to design interventions that improve group performance. |  |  |  |  |  |  |
| A15 | other | One such class of interventions involves the use of algorithms to influence Authors’ Contact Information: Mohammed Alsobay, malsobay@microsoft.com, Microsoft Research, New York, NY, USA; David M. Rothschild, Microsoft Research, New York, NY, USA, davidmr@microsoft.com; Jake M. Hofman, Microsoft Research, New York, NY, USA, jmh@microsoft.com; Daniel G. Goldstein, Microsoft Research, New York, NY, USA, dgg@microsoft.com. | One |  |  |  |  |  (note: This sentence mixes background text with the authors' contact information.) |
| A16 | other | This work is licensed under a Creative Commons Attribution 4.0 International License. ©2026 Copyright held by the owner/author(s). | 4.0, 2026 |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “We find that LLM facilitation increased information shared within a discussion by raising the minimum level of engagement with the task among group members, and that these gains came at limited cost in terms of participants’ attitudes towards the task, their group, or their facilitator.” — The record includes estimates for the increase in information shared (volume and breadth) and minimum engagement, as well as some attitudes towards the facilitator, but it lacks estimates for participants' attitudes towards the task, group cohesion, and productivity.
- **A5** (partial): “Whether by human or AI, there was no significant effect of facilitation on the final decision outcome, suggesting that even substantial but partial increases in information sharing were insufficient to overcome the hidden profile effect studied.” — The record includes an estimate showing no significant effect of LLM facilitation on the optimal decision rate, but it lacks an estimate for the effect of human facilitation on the final decision outcome.

## Main estimates no claim rests on

- E2_1: In the hidden profile task, Message versus no facilitation on total facts shared. — Δ = 1.32 (text)
- E3_1: In the hidden profile task, Human versus no facilitation on total facts shared. — Δ = 0.43 (text)
- E4_1: In the hidden profile task, LLM facilitation versus Message on total facts shared. — Δ= 1.58 (text)
- E5_1: In the hidden profile task, LLM facilitation versus Human on total facts shared. — Δ= 2.47 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_1 | main | In the hidden profile task, LLM facilitation versus no facilitation on total facts shared. | Δ = 2.9 | A4 |
| E7_1 | main | In the hidden profile task, LLM facilitation versus no facilitation on discussion fact density. | Δ = 0.067 | A4 |
| E8_1 | main | In the hidden profile task, LLM facilitation versus no facilitation on Gini coefficient of covered facts. | Δ = -0.05 | A4 |
| E9_1 | main | In the hidden profile task, LLM facilitation versus no facilitation on minimum individual contribution. | Δ = 0.41 | A4 |
| E12_1 | main | In the hidden profile task, LLM facilitation versus no facilitation on full participation rate. |  | A4 |
| E25_1 | main | In the hidden profile task, LLM facilitation versus Human facilitation on elicitation rating. | Δ = 0.41 | A4 |
| E26_1 | main | In the hidden profile task, LLM facilitation versus Human facilitation on summarization rating. | Δ = 0.59 | A4 |
| E27_1 | main | In the hidden profile task, LLM facilitation versus Human facilitation on distracting rating. | Δ = 0.38 | A4 |
| E13_1 | main | In the hidden profile task, LLM facilitation versus no facilitation on optimal decision rate. |  | A5 |
