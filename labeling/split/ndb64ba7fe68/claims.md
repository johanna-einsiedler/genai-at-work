# The abstract's claims — AI IDEs or Autonomous Agents? Measuring the Impact of Coding Agents on Software Development (ndb64ba7fe68)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 13,179 input and 6,223 output tokens, about $0.10. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (6,142 characters, ending at heading: 2 Related Work), 32 sentences.

8 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 1 consistent, 1 partial, 0 none; 1/2 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Large language model (LLM) based coding agents increasingly act as autonomous contributors that generate and merge pull requests, yet their real-world effects on software projects are unclear—especially compared with widely adopted IDE-based AI assistants. |  |  |  |  |  |  |
| A2 | method | We present a longitudinal causal study of agent adoption in open-source repositories using staggered difference-in-differences with matched controls. |  |  |  |  |  |  |
| A3 | method | Using the AIDev dataset, we define adoption as the first agentgenerated pull request and analyze monthly repository-level outcomes spanning development velocity (commits, lines added) and software quality (static-analysis warnings, cognitive complexity, duplication, and comment density). |  |  |  |  |  |  |
| A4 | result | Results show large, front-loaded velocity gains only when agents are the first observable AI tool in a project; repositories with prior AI IDE usage experience minimal or short-lived throughput increases. |  |  | E1_beta, E1_pct, E2_text, E9_beta, E9_pct, E16_text, E17_beta, E17_pct, E18_text, E25_beta, E25_pct, E32_text | consistent |  |  |
| A5 | result | In contrast, quality risks are persistent across settings, with static-analysis warnings and cognitive complexity rising by roughly 18% and 39%, indicating sustained agent-induced technical debt even when velocity advantages fade. | 18%, 39% |  | E65_pct, E73_pct, E81_pct, E89_pct | partial | 18% (abstract): rounded in E65_pct.effect_reported; 39% (abstract): not printed | The record provides subgroup estimates for AF and IF on static-analysis warnings (17.73% and 19%) and code complexity (34.85% and 42.87%), but lacks the pooled estimates (roughly 18% and 39%) that the claim refers to, particularly missing any value that rounds to 39%. |
| A6 | implication | These heterogeneous effects suggest diminishing returns to AI assistance and highlight the need for quality safeguards, provenance tracking, and selective deployment of autonomous agents. |  |  |  |  |  |  |
| A7 | implication | Our findings establish an empirical basis for understanding how agentic and IDE-based tools interact, and motivate research on balancing acceleration with maintainability in AI-integrated development workflows. |  |  |  |  |  |  |
| A8 | other | The replication package for this study is publicly available at https://github.com/shyamagarwal13/agentic-coding-impact. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “In contrast, quality risks are persistent across settings, with static-analysis warnings and cognitive complexity rising by roughly 18% and 39%, indicating sustained agent-induced technical debt even when velocity advantages fade.” — The record provides subgroup estimates for AF and IF on static-analysis warnings (17.73% and 19%) and code complexity (34.85% and 42.87%), but lacks the pooled estimates (roughly 18% and 39%) that the claim refers to, particularly missing any value that rounds to 39%.

## Main estimates no claim rests on

- E33_beta: In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at average post-adoption — 0.076 (Table 2, col 𝛽(AF / IF), row Duplicate Line Density)
- E41_beta: In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at average post-adoption — –0.009 (Table 2, col 𝛽(AF / IF), row Duplicate Line Density)
- E49_beta: In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at average post-adoption — 0.042 (Table 2, col 𝛽(AF / IF), row Comment Line Density)
- E57_beta: In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at average post-adoption — 0.201 *** (Table 2, col 𝛽(AF / IF), row Comment Line Density)
- E65_beta: In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at average post-adoption — 0.163 *** (Table 2, col 𝛽(AF / IF), row Static Analysis Warnings)
- E73_beta: In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at average post-adoption — 0.174 (Table 2, col 𝛽(AF / IF), row Static Analysis Warnings)
- E81_beta: In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at average post-adoption — 0.299 *** (Table 2, col 𝛽(AF / IF), row Code Complexity)
- E89_beta: In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at average post-adoption — 0.357 ** (Table 2, col 𝛽(AF / IF), row Code Complexity)
- E82_text: In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 0 — +20.7% (text)
- E87_text: In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 5 — + 49% (text)
- E64_text: In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 6 — >+ 30% (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_beta | main | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for  | 0.309 *** | A4 |
| E1_pct | supporting | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for  | 36.25 | A4 |
| E2_text | main | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for  | +111% | A4 |
| E9_beta | main | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for  | 0.030 | A4 |
| E9_pct | supporting | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for  | 3.06 | A4 |
| E16_text | main | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for  | −35% | A4 |
| E17_beta | main | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added,  | 0.569 *** | A4 |
| E17_pct | supporting | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added,  | 76.59 | A4 |
| E18_text | main | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added,  | +216% | A4 |
| E25_beta | main | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added,  | –0.066 | A4 |
| E25_pct | supporting | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added,  | –6.34 | A4 |
| E32_text | main | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added,  | − 61% | A4 |
| E65_pct | supporting | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analys | 17.73 | A5 |
| E73_pct | supporting | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analys | 19.00 | A5 |
| E81_pct | supporting | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexi | 34.85 | A5 |
| E89_pct | supporting | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexi | 42.87 | A5 |
