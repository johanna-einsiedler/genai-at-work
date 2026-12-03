# The abstract's claims — FaMA: LLM-Empowered Agentic Assistant for Consumer-to-Consumer Marketplace (ndaaa9a1832a)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 4,111 input and 3,025 output tokens, about $0.04. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (4,245 characters, ending at heading: 2 Related Work), 28 sentences.

10 sentences, 1 results: 1 with a number, 0 without (0 given one by the introduction); 1 restated in the introduction. Against the record: 1 exact, 0 consistent, 0 partial, 0 none; 4/4 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | The emergence of agentic AI, powered by Large Language Models (LLMs), marks a paradigm shift from reactive generative systems to proactive, goal-oriented autonomous agents capable of sophisticated planning, memory, and tool use. |  |  |  |  |  |  |
| A2 | background | This evolution presents a novel opportunity to address longstanding challenges in complex digital environments. |  |  |  |  |  |  |
| A3 | background | Core tasks on Consumer-to-Consumer (C2C) e-commerce platforms often require users to navigate complex Graphical User Interfaces (GUIs), making the experience time-consuming for both buyers and sellers. |  |  |  |  |  |  |
| A4 | other | This paper introduces a novel approach to simplify these interactions through an LLMpowered agentic assistant. |  |  |  |  |  |  |
| A5 | method | This agent functions as a new, conversational entry point to the marketplace, shifting the primary interaction model from a complex GUI to an intuitive AI agent. |  |  |  |  |  |  |
| A6 | method | By interpreting natural language commands, the agent automates key high-friction workflows. |  |  |  |  |  |  |
| A7 | method | For sellers, this includes simplified updating and renewal of listings, and the ability to send bulk messages. |  |  |  |  |  |  |
| A8 | method | For buyers, the agent facilitates a more efficient product discovery process through conversational search. |  |  |  |  |  |  |
| A9 | other | We present the architecture for Facebook Marketplace Assistant (FaMA), arguing that this agentic, conversational paradigm provides a lightweight and more accessible alternative to traditional app interfaces, allowing users to manage their marketplace activities with greater efficiency. |  |  |  |  |  |  |
| A10 | result | Experiments show FaMA achieves a 98% task success rate on solving complex tasks on the marketplace and enables up to a 2x speedup on interaction time. | 98%, 2x | I26 (p. 2): “Second, we evaluate the agent’s reliability and reasoning capabilities through an automated framework that shows a 98% task success rate.” I27 (p. 2): “We also quantify its real-world efficiency gains through an interaction timing study, which confirms up to a 2x speedup in task completion time.” | E1_text, E7_tab1 | exact | 98% (abstract): exact in E1_text.effect_reported; 2 (abstract): exact in E7_tab1.effect_reported; 98% (I26): exact in E1_text.effect_reported; 2 (I27): exact in E7_tab1.effect_reported | 98% task success rate in E1_text and 2x speedup in E7_tab1 |

## Main estimates no claim rests on

- E2_fig3: In Automated Evaluation - Inventory Search, FaMA (Automated) versus No comparison baseline on Task Optimality Rate. — 98% (Figure 3, col Optimal, row Search Inventory)
- E3_text: In Automated Evaluation - Renew Listing, FaMA (Automated) versus No comparison baseline on Task Success Rate. — 100% (text)
- E4_fig3: In Automated Evaluation - Renew Listing, FaMA (Automated) versus No comparison baseline on Task Optimality Rate. — 84% (Figure 3, col Optimal, row Renew Listing)
- E6_fig3: In Automated Evaluation - Bulk Messages Reply, FaMA (Automated) versus No comparison baseline on Task Optimality Rate. — 85% (Figure 3, col Optimal, row Bulk Messages Reply)
- E8_tab1: In Human Evaluation - Filtered Inventory Search, FaMA (Human) versus Manual on Interaction Time. — 1.66x (Table 1, col Speedup, row Inventory Search)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_text | main | In Automated Evaluation - Inventory Search, FaMA (Automated) versus No comparison baseline on Task Success Rate. | 98% | A10 |
| E7_tab1 | main | In Human Evaluation - Bulk Messaging, FaMA (Human) versus Manual on Interaction Time. | 2x | A10 |
