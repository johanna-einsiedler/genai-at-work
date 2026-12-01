# The abstract's claims — Bringing Everyone to the Table: An Experimental Study of LLM-Facilitated Group Decision Making (0281d68636ec)

Two calls run 2026-11-30 23:22 with gemini-3.1-pro-preview, prompt version de773e57b5; 10,954 input and 5,683 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (4,937 characters, ending at heading: 2 Related Work), 19 sentences.

16 sentences, 2 results: 0 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 1 consistent, 1 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Group decision-making often suffers from uneven information sharing, hindering decision quality. |  |  |  |  |  |  |
| A2 | background | While large language models (LLMs) have been widely studied as aids for individuals, their potential to support groups of users, potentially as facilitators, is relatively underexplored. |  |  |  |  |  |  |
| A3 | method | We present a pre-registered randomized experiment with 1,475 participants assigned to 281 live groups completing a hidden profile task—selecting an optimal city for a hypothetical sporting event—under one of four facilitation conditions: no facilitation, a one-time message prompting information sharing, a human facilitator, or an LLM (GPT-4o) facilitator. | 1,475, 281, one, four, one-time, 4 |  |  |  |  |  |
| A4 | result | We find that LLM facilitation increased information shared within a discussion by raising the minimum level of engagement with the task among group members, and that these gains came at limited cost in terms of participants’ attitudes towards the task, their group, or their facilitator. |  | I17 (p. 2): “We find that LLM facilitation increased the volume and breadth of information shared, without negatively impacting self-reported attitudes of group cohesion and productivity.” | E_O1_C1_1, E_O1_C2_1, E_O1_C3_1, E_O5_C1_1, E_O22_C3_1, E_O23_C3_1, E_O25_C3_1 | partial |  | The record contains estimates supporting the increase in information shared, the raised minimum engagement, and attitudes towards the facilitator, but it lacks pairwise estimates for participants' attitudes towards the task and their group. |
| A5 | result | Whether by human or AI, there was no significant effect of facilitation on the final decision outcome, suggesting that even substantial but partial increases in information sharing were insufficient to overcome the hidden profile effect studied. |  | I18 (p. 2): “However, despite the increased information sharing, groups still made suboptimal decisions, emphasizing the strength of the biases at play and motivating research into algorithmic facilitation tools that are targeted at overcoming well-documented biases in group discussion and” | E_O1_C1_1, E_O1_C2_1, E_O1_C3_1, E_O8_C1_1, E_O8_C2_1, E_O8_C3_1 | consistent |  |  |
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

- **A4** (partial): “We find that LLM facilitation increased information shared within a discussion by raising the minimum level of engagement with the task among group members, and that these gains came at limited cost in terms of participants’ attitudes towards the task, their group, or their facilitator.” — The record contains estimates supporting the increase in information shared, the raised minimum engagement, and attitudes towards the facilitator, but it lacks pairwise estimates for participants' attitudes towards the task and their group.

## Main estimates no claim rests on

- E_O2_C1_1: In Hidden Profile Task, LLM vs None on Discussion density (facts surfaced per message), for full sample. — 0.067 (text)
- E_O3_C1_1: In Hidden Profile Task, LLM vs None on Gini coefficient of covered facts across options, for full sample. — -0.05 (text)
- E_O7_C1_1: In Hidden Profile Task, LLM vs None on Group achieved full participation, for full sample. — None (text)
- E_O7_C2_1: In Hidden Profile Task, LLM vs Message on Group achieved full participation, for full sample. — None (text)
- E_O7_C3_1: In Hidden Profile Task, LLM vs Human on Group achieved full participation, for full sample. — None (text)
- E_O9_C1_1: In Hidden Profile Task, LLM vs None on Eldoron would have been chosen under UWLM, for full sample. — None (text)
- E_O9_C2_1: In Hidden Profile Task, LLM vs Message on Eldoron would have been chosen under UWLM, for full sample. — None (text)
- E_O9_C3_1: In Hidden Profile Task, LLM vs Human on Eldoron would have been chosen under UWLM, for full sample. — None (text)
- E_O27_C3_1: In Hidden Profile Task, LLM vs Human on Number of messages sent by the facilitator, for full sample. — None (text)
- E_O28_C3_1: In Hidden Profile Task, LLM vs Human on Length of the facilitator's messages, for full sample. — None (text)
- E_O29_C3_1: In Hidden Profile Task, LLM vs Human on Proportion of facilitator messages that directly addressed a group member, for full sample. — None (text)
- E_O30_C3_1: In Hidden Profile Task, LLM vs Human on Facilitator directly addressed a group member at least once, for full sample. — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E_O1_C1_1 | main | In Hidden Profile Task, LLM vs None on Total number of distinct facts mentioned, for full sample. | 2.9 | A4, A5 |
| E_O1_C2_1 | main | In Hidden Profile Task, LLM vs Message on Total number of distinct facts mentioned, for full sample. | 1.58 | A4, A5 |
| E_O1_C3_1 | main | In Hidden Profile Task, LLM vs Human on Total number of distinct facts mentioned, for full sample. | 2.47 | A4, A5 |
| E_O5_C1_1 | main | In Hidden Profile Task, LLM vs None on Minimum number of new facts shared by any group member, for full sample. | 0.41 | A4 |
| E_O22_C3_1 | main | In Hidden Profile Task, LLM vs Human on Facilitator encouraged the group to share information, for full sample. | 0.41 | A4 |
| E_O23_C3_1 | main | In Hidden Profile Task, LLM vs Human on Facilitator helped the group summarize the information shared, for full sample. | 0.59 | A4 |
| E_O25_C3_1 | main | In Hidden Profile Task, LLM vs Human on Facilitator was distracting, for full sample. | 0.38 | A4 |
| E_O8_C1_1 | main | In Hidden Profile Task, LLM vs None on Eldoron (the optimal choice) was chosen by the group, for full sample. |  | A5 |
| E_O8_C2_1 | main | In Hidden Profile Task, LLM vs Message on Eldoron (the optimal choice) was chosen by the group, for full sample. |  | A5 |
| E_O8_C3_1 | main | In Hidden Profile Task, LLM vs Human on Eldoron (the optimal choice) was chosen by the group, for full sample. |  | A5 |
