# The abstract's claims — Beyond Black Boxes: Designing and Testing Agentic AI Systems for Strategy (ce7647cb221f)

Two calls run 2026-11-30 23:31 with gemini-3.1-pro-preview, prompt version de773e57b5; 16,161 input and 10,443 output tokens, about $0.16. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–3 (7,281 characters, ending at heading: 2. AI and Strategy: Literature Review), 38 sentences.

7 sentences, 2 results: 0 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 0 consistent, 0 partial, 1 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Existing work on AI and strategy examines the effects of general-purpose models, implicitly assuming that strategists will use whatever tools are available and that human-AI interaction is largely a matter of prompting, complacency, or aversion. |  |  |  |  |  |  |
| A2 | background | Inspired by Herbert Simon’s work on system architecture, we instead adopt a design view in which purposeful AI system design and use—not mere access to generic models—can itself be a dynamic capa bility and a source of competitive advantage. |  |  |  |  |  |  |
| A3 | method | Building on this perspective, we develop Aris totle, an agentic multiagent AI system for theory-based strategic decision making, and study how it shapes strategists’ reasoning, beliefs, and strategies compared with general AI assis tance or no AI assistance. |  |  |  |  |  |  |
| A4 | method | We document the design journey of Aristotle, highlighting design choice trade-offs in strategy framework, human-AI integration, and cost, and then implement a streamlined three-agent version suitable for experimental testing. | three-agent |  |  |  |  |  |
| A5 | result | In a randomized experi ment with 976 managers comparing this agentic AI system, general AI (GPT-4o), and a human-only condition, we find that experienced managers achieve quality improvements without confidence inflation, whereas highly educated managers exhibit confidence gains without corresponding quality improvements. |  | I26 (p. 3): “Agentic AI does not raise expert- rated quality on average but selectively improves qual ity for experienced managers, who benefit from its theory-based scaffolding without inflation of confi dence.” I27 (p. 3): “Highly educated participants (e.g., PhDs), by contrast, show larger belief updates—especially under agentic AI—without corresponding quality gains, sug gesting a potential “expertise trap” in which sophisti cated users become more confident without developing better solutions.” | est_E1, est_E2, est_E6, est_E37, est_E38, E41, E42, E54, E58 | exact |  | 976 matches the number of observations (n_obs) printed in full-sample estimates such as est_E1 and est_E2; the rest of the claim is consistent with the direction and significance of the effects for the High Management Experience and PhD subgroups. (note: The number 976 is the size of the sample and is thus excluded from the numbers array per the instructions.) |
| A6 | result | We establish user-system-problem fit as a core design dimension requiring alignment between architectural complexity and practitioner expertise. |  | I22 (p. 3): “The results reveal user-system-problem fit as a central design dimension for multiagent AI systems for strat egy.” I29 (p. 3): “First, we establish user-system-problem fit as a fundamental design dimension: the architectural properties of an AI system for strategy must be matched to the strate gic challenges and to the practical domain expertise and behavioral traits of the users to avoid overconfi dence, miscalibrated reliance, and potential misuse.” |  | none |  | This is a qualitative theoretical conclusion and design implication derived from the study's overall pattern of results, not a specific statistical estimate extracted in the record. (note: Classified as a result because it is an interpretation derived from the findings, explicitly introduced as 'The results reveal...' in I22.) |
| A7 | other | We abductively derive a five-dimensional taxonomy that maps the design space for agentic AI systems and a methodological roadmap that enable researchers and practi tioners to experiment with, evaluate, and iteratively improve their AI system design choices. | five-dimensional |  |  |  |  |  (note: States the paper's overarching contributions (a taxonomy and methodological roadmap).) |

## Claims the record does not back in full

- **A6** (none): “We establish user-system-problem fit as a core design dimension requiring alignment between architectural complexity and practitioner expertise.” — This is a qualitative theoretical conclusion and design implication derived from the study's overall pattern of results, not a specific statistical estimate extracted in the record.

## Main estimates no claim rests on

- est_E3: In T1, General AI versus Human-only (control) on Change in confidence in theory (CIT), for full sample — 0.205*** (Table 1, col ∆CIT, row General AI)
- est_E4: In T1, Agentic AI versus Human-only (control) on Change in confidence in theory (CIT), for full sample — 0.229*** (Table 1, col ∆CIT, row Agentic AI)
- est_E5: In T1, General AI versus Human-only (control) on Change in overall theory quality: human expert evaluations, for full sample — 0.255*** (Table 1, col ∆Expert Quality, row General AI)
- est_E7: In T1, General AI versus Human-only (control) on Change in subjective probability of success: human evaluation, for full sample — 6.224*** (Table 1, col ∆Expert PS, row General AI)
- est_E8: In T1, Agentic AI versus Human-only (control) on Change in subjective probability of success: human evaluation, for full sample — -0.851 (Table 1, col ∆Expert PS, row Agentic AI)
- est_E9: In T1, General AI versus Human-only (control) on Change in confidence in theory: human evaluation, for full sample — -0.008 (Table 1, col ∆Expert CIT, row General AI)
- est_E10: In T1, Agentic AI versus Human-only (control) on Change in confidence in theory: human evaluation, for full sample — -0.101* (Table 1, col ∆Expert CIT, row Agentic AI)
- est_E11: In T1, General AI versus Human-only (control) on Change in overall theory quality: LLM evaluations, for full sample — 0.100*** (Table 1, col ∆LLM Avg Quality, row General AI)
- est_E12: In T1, Agentic AI versus Human-only (control) on Change in overall theory quality: LLM evaluations, for full sample — 0.037 (Table 1, col ∆LLM Avg Quality, row Agentic AI)
- est_E13: In T1, General AI versus Human-only (control) on Change in subjective probability of success: LLM evaluation, for full sample — 0.331* (Table 1, col ∆LLM Avg PS, row General AI)
- est_E14: In T1, Agentic AI versus Human-only (control) on Change in subjective probability of success: LLM evaluation, for full sample — 0.494*** (Table 1, col ∆LLM Avg PS, row Agentic AI)
- est_E15: In T1, General AI versus Human-only (control) on Change in confidence in theory: LLM evaluation, for full sample — -0.010 (Table 1, col ∆LLM Avg CIT, row General AI)
- est_E16: In T1, Agentic AI versus Human-only (control) on Change in confidence in theory: LLM evaluation, for full sample — -0.049*** (Table 1, col ∆LLM Avg CIT, row Agentic AI)
- est_E17: In T1, General AI versus Human-only (control) on Change in Automation Bias, for full sample — 0.371*** (Table 2, col All observations: ∆Automation Bias, row General AI)
- est_E18: In T1, Agentic AI versus Human-only (control) on Change in Automation Bias, for full sample — 0.183** (Table 2, col All observations: ∆Automation Bias, row Agentic AI)
- est_E19: In T1, General AI versus Human-only (control) on Change in Algorithmic Aversion, for full sample — -0.344*** (Table 2, col All observations: ∆Algo Aversion, row General AI)
- est_E20: In T1, Agentic AI versus Human-only (control) on Change in Algorithmic Aversion, for full sample — -0.151 (Table 2, col All observations: ∆Algo Aversion, row Agentic AI)
- est_E21: In T1, General AI versus Human-only (control) on Change in Automation Bias, for PhD subsample — 0.587** (Table 2, col PhD subsample: ∆Automation Bias, row General AI)
- est_E22: In T1, Agentic AI versus Human-only (control) on Change in Automation Bias, for PhD subsample — 0.105 (Table 2, col PhD subsample: ∆Automation Bias, row Agentic AI)
- est_E23: In T1, General AI versus Human-only (control) on Change in Algorithmic Aversion, for PhD subsample — -0.054 (Table 2, col PhD subsample: ∆Algo Aversion, row General AI)
- est_E24: In T1, Agentic AI versus Human-only (control) on Change in Algorithmic Aversion, for PhD subsample — 0.199 (Table 2, col PhD subsample: ∆Algo Aversion, row Agentic AI)
- est_E25: In T1, General AI versus Human-only (control) on Change in Automation Bias, for Non-PhD subsample — 0.330*** (Table 2, col Non-PhD subsample: ∆Automation Bias, row General AI)
- est_E26: In T1, Agentic AI versus Human-only (control) on Change in Automation Bias, for Non-PhD subsample — 0.163* (Table 2, col Non-PhD subsample: ∆Automation Bias, row Agentic AI)
- est_E27: In T1, General AI versus Human-only (control) on Change in Algorithmic Aversion, for Non-PhD subsample — -0.401*** (Table 2, col Non-PhD subsample: ∆Algo Aversion, row General AI)
- est_E28: In T1, Agentic AI versus Human-only (control) on Change in Algorithmic Aversion, for Non-PhD subsample — -0.214** (Table 2, col Non-PhD subsample: ∆Algo Aversion, row Agentic AI)
- est_E29: In T1, General AI versus Human-only (control) on Change in Automation Bias, for High Mng Exp (≥ 10 years) — 0.319* (Table 2, col High Mng Exp (≥10 years): ∆Automation Bias, row General AI)
- est_E30: In T1, Agentic AI versus Human-only (control) on Change in Automation Bias, for High Mng Exp (≥ 10 years) — 0.116 (Table 2, col High Mng Exp (≥10 years): ∆Automation Bias, row Agentic AI)
- est_E31: In T1, General AI versus Human-only (control) on Change in Algorithmic Aversion, for High Mng Exp (≥ 10 years) — -0.180 (Table 2, col High Mng Exp (≥10 years): ∆Algo Aversion, row General AI)
- est_E32: In T1, Agentic AI versus Human-only (control) on Change in Algorithmic Aversion, for High Mng Exp (≥ 10 years) — -0.059 (Table 2, col High Mng Exp (≥10 years): ∆Algo Aversion, row Agentic AI)
- est_E33: In T1, General AI versus Human-only (control) on Change in Automation Bias, for Low Mng Exp (< 10 years) — 0.416*** (Table 2, col Low Mng Exp (<10 years): ∆Automation Bias, row General AI)
- est_E34: In T1, Agentic AI versus Human-only (control) on Change in Automation Bias, for Low Mng Exp (< 10 years) — 0.222** (Table 2, col Low Mng Exp (<10 years): ∆Automation Bias, row Agentic AI)
- est_E35: In T1, General AI versus Human-only (control) on Change in Algorithmic Aversion, for Low Mng Exp (< 10 years) — -0.395*** (Table 2, col Low Mng Exp (<10 years): ∆Algo Aversion, row General AI)
- est_E36: In T1, Agentic AI versus Human-only (control) on Change in Algorithmic Aversion, for Low Mng Exp (< 10 years) — -0.187* (Table 2, col Low Mng Exp (<10 years): ∆Algo Aversion, row Agentic AI)
- est_E39: In T1, General AI versus Human-only (control) on Change in confidence in theory (CIT), for PhD subsample — 0.115 (Table 3, col ∆CIT, row General AI)
- est_E40: In T1, Agentic AI versus Human-only (control) on Change in confidence in theory (CIT), for PhD subsample — -0.064 (Table 3, col ∆CIT, row Agentic AI)
- E43: In T1, General AI versus Human-only (control) on Change in subjective probability of success: human evaluation, for PhD subsample — 15.882** (Table 3, col ∆Expert PS, row General AI)
- E44: In T1, Agentic AI versus Human-only (control) on Change in subjective probability of success: human evaluation, for PhD subsample — 4.983 (Table 3, col ∆Expert PS, row Agentic AI)
- E45: In T1, General AI versus Human-only (control) on Change in confidence in theory: human evaluation, for PhD subsample — 0.318* (Table 3, col ∆Expert CIT, row General AI)
- E46: In T1, Agentic AI versus Human-only (control) on Change in confidence in theory: human evaluation, for PhD subsample — -0.003 (Table 3, col ∆Expert CIT, row Agentic AI)
- E47: In T1, General AI versus Human-only (control) on Change in overall theory quality: LLM evaluations, for PhD subsample — 0.186** (Table 3, col ∆LLM Avg Quality, row General AI)
- E48: In T1, Agentic AI versus Human-only (control) on Change in overall theory quality: LLM evaluations, for PhD subsample — 0.078 (Table 3, col ∆LLM Avg Quality, row Agentic AI)
- E49: In T1, General AI versus Human-only (control) on Change in subjective probability of success: LLM evaluation, for PhD subsample — 0.139 (Table 3, col ∆LLM Avg PS, row General AI)
- E50: In T1, Agentic AI versus Human-only (control) on Change in subjective probability of success: LLM evaluation, for PhD subsample — 0.314 (Table 3, col ∆LLM Avg PS, row Agentic AI)
- E51: In T1, General AI versus Human-only (control) on Change in confidence in theory: LLM evaluation, for PhD subsample — 0.025 (Table 3, col ∆LLM Avg CIT, row General AI)
- E52: In T1, Agentic AI versus Human-only (control) on Change in confidence in theory: LLM evaluation, for PhD subsample — -0.019 (Table 3, col ∆LLM Avg CIT, row Agentic AI)
- E53: In T1, General AI versus Human-only (control) on Change in subjective probability of success (SPS), for High Mng Exp (≥ 10 years) — 0.774 (Table 4, col ∆SPS, row General AI)
- E55: In T1, General AI versus Human-only (control) on Change in confidence in theory (CIT), for High Mng Exp (≥ 10 years) — 0.229* (Table 4, col ∆CIT, row General AI)
- E56: In T1, Agentic AI versus Human-only (control) on Change in confidence in theory (CIT), for High Mng Exp (≥ 10 years) — 0.385** (Table 4, col ∆CIT, row Agentic AI)
- E57: In T1, General AI versus Human-only (control) on Change in overall theory quality: human expert evaluations, for High Mng Exp (≥ 10 years) — 0.203 (Table 4, col ∆Expert Quality, row General AI)
- E59: In T1, General AI versus Human-only (control) on Change in subjective probability of success: human evaluation, for High Mng Exp (≥ 10 years) — 6.247 (Table 4, col ∆Expert PS, row General AI)
- E60: In T1, Agentic AI versus Human-only (control) on Change in subjective probability of success: human evaluation, for High Mng Exp (≥ 10 years) — 5.174 (Table 4, col ∆Expert PS, row Agentic AI)
- E61: In T1, General AI versus Human-only (control) on Change in confidence in theory: human evaluation, for High Mng Exp (≥ 10 years) — 0.020 (Table 4, col ∆Expert CIT, row General AI)
- E62: In T1, Agentic AI versus Human-only (control) on Change in confidence in theory: human evaluation, for High Mng Exp (≥ 10 years) — -0.184 (Table 4, col ∆Expert CIT, row Agentic AI)
- E63: In T1, General AI versus Human-only (control) on Change in overall theory quality: LLM evaluations, for High Mng Exp (≥ 10 years) — 0.039 (Table 4, col ∆LLM Avg Quality, row General AI)
- E64: In T1, Agentic AI versus Human-only (control) on Change in overall theory quality: LLM evaluations, for High Mng Exp (≥ 10 years) — 0.112** (Table 4, col ∆LLM Avg Quality, row Agentic AI)
- E65: In T1, General AI versus Human-only (control) on Change in subjective probability of success: LLM evaluation, for High Mng Exp (≥ 10 years) — -0.230 (Table 4, col ∆LLM Avg PS, row General AI)
- E66: In T1, Agentic AI versus Human-only (control) on Change in subjective probability of success: LLM evaluation, for High Mng Exp (≥ 10 years) — 0.634 (Table 4, col ∆LLM Avg PS, row Agentic AI)
- E67: In T1, General AI versus Human-only (control) on Change in confidence in theory: LLM evaluation, for High Mng Exp (≥ 10 years) — -0.006 (Table 4, col ∆LLM Avg CIT, row General AI)
- E68: In T1, Agentic AI versus Human-only (control) on Change in confidence in theory: LLM evaluation, for High Mng Exp (≥ 10 years) — -0.054 (Table 4, col ∆LLM Avg CIT, row Agentic AI)
- E69: In T1, Agentic AI versus General AI on Autopilot behavior (Task delegation), for PhD subsample — None (text)
- E70: In T1, Agentic AI versus General AI on Copilot behavior (evaluation and refinement request), for PhD subsample — None (text)
- E71: In T1, Agentic AI versus General AI on Single query, for PhD subsample — None (text)
- E72: In T1, Agentic AI versus General AI on Copilot behavior (evaluation and refinement request), for High Mng Exp (≥ 10 years) — +9.4 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E1 | main | In T1, General AI versus Human-only (control) on Change in subjective probability of success (SPS), for full sample | 1.705* | A5 |
| est_E2 | main | In T1, Agentic AI versus Human-only (control) on Change in subjective probability of success (SPS), for full sample | 3.280*** | A5 |
| est_E6 | main | In T1, Agentic AI versus Human-only (control) on Change in overall theory quality: human expert evaluations, for full sa | -0.033 | A5 |
| est_E37 | main | In T1, General AI versus Human-only (control) on Change in subjective probability of success (SPS), for PhD subsample | 4.713** | A5 |
| est_E38 | main | In T1, Agentic AI versus Human-only (control) on Change in subjective probability of success (SPS), for PhD subsample | 8.422*** | A5 |
| E41 | main | In T1, General AI versus Human-only (control) on Change in overall theory quality: human expert evaluations, for PhD sub | 0.547* | A5 |
| E42 | main | In T1, Agentic AI versus Human-only (control) on Change in overall theory quality: human expert evaluations, for PhD sub | 0.164 | A5 |
| E54 | main | In T1, Agentic AI versus Human-only (control) on Change in subjective probability of success (SPS), for High Mng Exp (≥  | 3.982* | A5 |
| E58 | main | In T1, Agentic AI versus Human-only (control) on Change in overall theory quality: human expert evaluations, for High Mn | 0.421** | A5 |
