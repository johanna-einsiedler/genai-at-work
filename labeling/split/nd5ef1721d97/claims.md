# The abstract's claims — The Productivity-Entry Paradox: AI Coding Tools Boost Output but Do Not Lower Barriers to Open-Source Contribution (nd5ef1721d97)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 3,702 input and 2,314 output tokens, about $0.04. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–1 (3,217 characters, ending at heading: 2 Literature and Hypotheses), 19 sentences.

5 sentences, 2 results: 1 with a number, 1 without (1 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 1 consistent, 1 partial, 0 none; 2/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | AI-powered coding tools have been widely celebrated as democratizing technologies that could lower barriers to software development, yet whether they actually facilitate newcomer entry into opensource communities remains understudied. |  |  |  |  |  |  |
| A2 | method | We leveraged the differential language support of GitHub Copilot as a quasi-experiment and examined its causal impact on both developer productivity and newcomer participation across 42,000 repositories and 54,000 contributors. | 42,000, 54,000 |  |  |  |  |  |
| A3 | result | Using a difference-in-differences design comparing well-supported languages against less-supported languages, we found that Copilot significantly increased commit output by approximately 20% among existing developers. | 20% | I16 (p. 1): “Comparing well-supported with less-supported languages, we find Copilot increased commit output by 20% but had zero effect on first-time contributors.” | E1_1 | partial | 20% (abstract): exact in E1_1.text_quote; 20% (I16): exact in E1_1.text_quote | The claim states a 20% increase, which is computed from the 0.179 log points effect in E1_1, but the number 20 is not printed in the record. ⚑ every stated number printed, but not called exact |
| A4 | result | However, it had no significant effect on first-time contributor entry. |  | I16 (p. 1): “Comparing well-supported with less-supported languages, we find Copilot increased commit output by 20% but had zero effect on first-time contributors.” | E2_1, E2_2 | consistent | 20% (I16): not printed |  |
| A5 | implication | Our study provides causal evidence for a “productivity–entry paradox”: AI tools that reduce the cost of code production do not reduce the cost of community entry. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A3** (partial): “Using a difference-in-differences design comparing well-supported languages against less-supported languages, we found that Copilot significantly increased commit output by approximately 20% among existing developers.” — The claim states a 20% increase, which is computed from the 0.179 log points effect in E1_1, but the number 20 is not printed in the record.

## Main estimates no claim rests on

- E3_1: In T1, Treat1 versus C1 on Contributors per repository, for newcomers vs veterans, at Post-Copilot — −0.094 (Table 2, col Contributors OLS (log), row Treated×Newcomer×Post (𝛿))
- E4_1: In T1, Treat1 versus C1 on Commits per repository, for newcomers vs veterans, at Post-Copilot — −0.183 (Table 2, col Commits OLS (log), row Treated×Newcomer×Post (𝛿))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_1 | main | In T1, Treat1 versus C1 on Commits (log), at Post-Copilot | 0.179* | A3 |
| E2_1 | main | In T1, Treat1 versus C1 on First-Time Contributors (log), at Post-Copilot | −0.029 | A4 |
| E2_2 | supporting | In T1, Treat1 versus C1 on First-Time Contributors (log), at Post-Copilot | −0.060 | A4 |
