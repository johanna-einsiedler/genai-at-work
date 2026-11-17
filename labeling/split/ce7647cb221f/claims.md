# The abstract's claims — Beyond Black Boxes: Designing and Testing Agentic AI Systems for Strategy (ce7647cb221f)

Two calls run 2026-11-17 13:10 with gemini-3.1-pro-preview, prompt version de773e57b5; 16,233 input and 8,781 output tokens, about $0.14. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–3 (7,281 characters, ending at heading: 2. AI and Strategy: Literature Review), 38 sentences.

7 sentences, 2 results: 0 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 0 consistent, 0 partial, 1 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Existing work on AI and strategy examines the effects of general-purpose models, implicitly assuming that strategists will use whatever tools are available and that human-AI interaction is largely a matter of prompting, complacency, or aversion. |  |  |  |  |  |  |
| A2 | background | Inspired by Herbert Simon’s work on system architecture, we instead adopt a design view in which purposeful AI system design and use—not mere access to generic models—can itself be a dynamic capa bility and a source of competitive advantage. |  |  |  |  |  |  |
| A3 | method | Building on this perspective, we develop Aris totle, an agentic multiagent AI system for theory-based strategic decision making, and study how it shapes strategists’ reasoning, beliefs, and strategies compared with general AI assis tance or no AI assistance. |  |  |  |  |  |  |
| A4 | method | We document the design journey of Aristotle, highlighting design choice trade-offs in strategy framework, human-AI integration, and cost, and then implement a streamlined three-agent version suitable for experimental testing. | three-agent |  |  |  |  |  |
| A5 | result | In a randomized experi ment with 976 managers comparing this agentic AI system, general AI (GPT-4o), and a human-only condition, we find that experienced managers achieve quality improvements without confidence inflation, whereas highly educated managers exhibit confidence gains without corresponding quality improvements. |  | I26 (p. 3): “Agentic AI does not raise expert- rated quality on average but selectively improves qual ity for experienced managers, who benefit from its theory-based scaffolding without inflation of confi dence.” I27 (p. 3): “Highly educated participants (e.g., PhDs), by contrast, show larger belief updates—especially under agentic AI—without corresponding quality gains, sug gesting a potential “expertise trap” in which sophisti cated users become more confident without developing better solutions.” | EST1, EST6, EST38, EST42, EST54, EST58 | exact |  | The claim's sample size of 976 managers is exactly matched in the number of observations (e.g., EST1). The estimates support the stated directions: agentic AI yields no average quality gain (EST6) but improves expert quality for experienced managers (EST58) with smaller/marginal confidence increases (EST54), while PhDs show large confidence gains (EST38) without significant expert quality improvements (EST42). (note: The number 976 is the size of the sample and is thus excluded from the numbers array per the instructions.) |
| A6 | result | We establish user-system-problem fit as a core design dimension requiring alignment between architectural complexity and practitioner expertise. |  | I22 (p. 3): “The results reveal user-system-problem fit as a central design dimension for multiagent AI systems for strat egy.” I29 (p. 3): “First, we establish user-system-problem fit as a fundamental design dimension: the architectural properties of an AI system for strategy must be matched to the strate gic challenges and to the practical domain expertise and behavioral traits of the users to avoid overconfi dence, miscalibrated reliance, and potential misuse.” |  | none |  | The claim states a conceptual and qualitative conclusion ('user-system-problem fit' as a design dimension) that synthesizes the paper's broad findings, rather than a specific quantitative comparison or effect estimated in the record. (note: Classified as a result because it is an interpretation derived from the findings, explicitly introduced as 'The results reveal...' in I22.) |
| A7 | other | We abductively derive a five-dimensional taxonomy that maps the design space for agentic AI systems and a methodological roadmap that enable researchers and practi tioners to experiment with, evaluate, and iteratively improve their AI system design choices. | five-dimensional |  |  |  |  |  (note: States the paper's overarching contributions (a taxonomy and methodological roadmap).) |

## Claims the record does not back in full

- **A6** (none): “We establish user-system-problem fit as a core design dimension requiring alignment between architectural complexity and practitioner expertise.” — The claim states a conceptual and qualitative conclusion ('user-system-problem fit' as a design dimension) that synthesizes the paper's broad findings, rather than a specific quantitative comparison or effect estimated in the record.

## Main estimates no claim rests on

- EST2: In Task1, Agentic AI versus Human-only on Change in subjective probability of success (ΔSPS), for full sample, at post-intervention change — 3.280*** (Table 1, col ∆SPS, row Agentic AI)
- EST3: In Task1, General AI versus Human-only on Change in confidence in theory (ΔCIT), for full sample, at post-intervention change — 0.205*** (Table 1, col ∆CIT, row General AI)
- EST4: In Task1, Agentic AI versus Human-only on Change in confidence in theory (ΔCIT), for full sample, at post-intervention change — 0.229*** (Table 1, col ∆CIT, row Agentic AI)
- EST5: In Task1, General AI versus Human-only on Change in overall theory quality: human expert evaluations, for full sample, at post-intervention change — 0.255*** (Table 1, col ∆Expert Quality, row General AI)
- EST7: In Task1, General AI versus Human-only on Change in SPS: human evaluation, for full sample, at post-intervention change — 6.224*** (Table 1, col ∆Expert PS, row General AI)
- EST8: In Task1, Agentic AI versus Human-only on Change in SPS: human evaluation, for full sample, at post-intervention change — -0.851 (Table 1, col ∆Expert PS, row Agentic AI)
- EST9: In Task1, General AI versus Human-only on Change in CIT: human evaluation, for full sample, at post-intervention change — -0.008 (Table 1, col ∆Expert CIT, row General AI)
- EST10: In Task1, Agentic AI versus Human-only on Change in CIT: human evaluation, for full sample, at post-intervention change — -0.101* (Table 1, col ∆Expert CIT, row Agentic AI)
- EST11: In Task1, General AI versus Human-only on Change in overall theory quality: LLM evaluations, for full sample, at post-intervention change — 0.100*** (Table 1, col ∆LLM Avg Quality, row General AI)
- EST12: In Task1, Agentic AI versus Human-only on Change in overall theory quality: LLM evaluations, for full sample, at post-intervention change — 0.037 (Table 1, col ∆LLM Avg Quality, row Agentic AI)
- EST13: In Task1, General AI versus Human-only on Change in SPS: LLM evaluation, for full sample, at post-intervention change — 0.331* (Table 1, col ∆LLM Avg PS, row General AI)
- EST14: In Task1, Agentic AI versus Human-only on Change in SPS: LLM evaluation, for full sample, at post-intervention change — 0.494*** (Table 1, col ∆LLM Avg PS, row Agentic AI)
- EST15: In Task1, General AI versus Human-only on Change in CIT: LLM evaluation, for full sample, at post-intervention change — -0.010 (Table 1, col ∆LLM Avg CIT, row General AI)
- EST16: In Task1, Agentic AI versus Human-only on Change in CIT: LLM evaluation, for full sample, at post-intervention change — -0.049*** (Table 1, col ∆LLM Avg CIT, row Agentic AI)
- EST17: In Task1, General AI versus Human-only on Change in Automation Bias, for full sample, at post-intervention change — 0.371*** (Table 2, col All observations: ∆Automation Bias, row General AI)
- EST18: In Task1, Agentic AI versus Human-only on Change in Automation Bias, for full sample, at post-intervention change — 0.183** (Table 2, col All observations: ∆Automation Bias, row Agentic AI)
- EST19: In Task1, General AI versus Human-only on Change in Algo Aversion, for full sample, at post-intervention change — -0.344*** (Table 2, col All observations: ∆Algo Aversion, row General AI)
- EST20: In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for full sample, at post-intervention change — -0.151 (Table 2, col All observations: ∆Algo Aversion, row Agentic AI)
- EST21: In Task1, General AI versus Human-only on Change in Automation Bias, for PhD subsample, at post-intervention change — 0.587** (Table 2, col PhD subsample: ∆Automation Bias, row General AI)
- EST22: In Task1, Agentic AI versus Human-only on Change in Automation Bias, for PhD subsample, at post-intervention change — 0.105 (Table 2, col PhD subsample: ∆Automation Bias, row Agentic AI)
- EST23: In Task1, General AI versus Human-only on Change in Algo Aversion, for PhD subsample, at post-intervention change — -0.054 (Table 2, col PhD subsample: ∆Algo Aversion, row General AI)
- EST24: In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for PhD subsample, at post-intervention change — 0.199 (Table 2, col PhD subsample: ∆Algo Aversion, row Agentic AI)
- EST25: In Task1, General AI versus Human-only on Change in Automation Bias, for Non-PhD subsample, at post-intervention change — 0.330*** (Table 2, col Non-PhD subsample: ∆Automation Bias, row General AI)
- EST26: In Task1, Agentic AI versus Human-only on Change in Automation Bias, for Non-PhD subsample, at post-intervention change — 0.163* (Table 2, col Non-PhD subsample: ∆Automation Bias, row Agentic AI)
- EST27: In Task1, General AI versus Human-only on Change in Algo Aversion, for Non-PhD subsample, at post-intervention change — -0.401*** (Table 2, col Non-PhD subsample: ∆Algo Aversion, row General AI)
- EST28: In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for Non-PhD subsample, at post-intervention change — -0.214** (Table 2, col Non-PhD subsample: ∆Algo Aversion, row Agentic AI)
- EST29: In Task1, General AI versus Human-only on Change in Automation Bias, for High Mng Exp (>= 10 years), at post-intervention change — 0.319* (Table 2, col High Mng Exp (≥10 years): ∆Automation Bias, row General AI)
- EST30: In Task1, Agentic AI versus Human-only on Change in Automation Bias, for High Mng Exp (>= 10 years), at post-intervention change — 0.116 (Table 2, col High Mng Exp (≥10 years): ∆Automation Bias, row Agentic AI)
- EST31: In Task1, General AI versus Human-only on Change in Algo Aversion, for High Mng Exp (>= 10 years), at post-intervention change — -0.180 (Table 2, col High Mng Exp (≥10 years): ∆Algo Aversion, row General AI)
- EST32: In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for High Mng Exp (>= 10 years), at post-intervention change — -0.059 (Table 2, col High Mng Exp (≥10 years): ∆Algo Aversion, row Agentic AI)
- EST33: In Task1, General AI versus Human-only on Change in Automation Bias, for Low Mng Exp (< 10 years), at post-intervention change — 0.416*** (Table 2, col Low Mng Exp (<10 years): ∆Automation Bias, row General AI)
- EST34: In Task1, Agentic AI versus Human-only on Change in Automation Bias, for Low Mng Exp (< 10 years), at post-intervention change — 0.222** (Table 2, col Low Mng Exp (<10 years): ∆Automation Bias, row Agentic AI)
- EST35: In Task1, General AI versus Human-only on Change in Algo Aversion, for Low Mng Exp (< 10 years), at post-intervention change — -0.395*** (Table 2, col Low Mng Exp (<10 years): ∆Algo Aversion, row General AI)
- EST36: In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for Low Mng Exp (< 10 years), at post-intervention change — -0.187* (Table 2, col Low Mng Exp (<10 years): ∆Algo Aversion, row Agentic AI)
- EST37: In Task1, General AI versus Human-only on Change in subjective probability of success (ΔSPS), for PhD subsample, at post-intervention change — 4.713** (Table 3, col ∆SPS, row General AI)
- EST39: In Task1, General AI versus Human-only on Change in confidence in theory (ΔCIT), for PhD subsample, at post-intervention change — 0.115 (Table 3, col ∆CIT, row General AI)
- EST40: In Task1, Agentic AI versus Human-only on Change in confidence in theory (ΔCIT), for PhD subsample, at post-intervention change — -0.064 (Table 3, col ∆CIT, row Agentic AI)
- EST41: In Task1, General AI versus Human-only on Change in overall theory quality: human expert evaluations, for PhD subsample, at post-intervention change — 0.547* (Table 3, col ∆Expert Quality, row General AI)
- EST43: In Task1, General AI versus Human-only on Change in SPS: human evaluation, for PhD subsample, at post-intervention change — 15.882** (Table 3, col ∆Expert PS, row General AI)
- EST44: In Task1, Agentic AI versus Human-only on Change in SPS: human evaluation, for PhD subsample, at post-intervention change — 4.983 (Table 3, col ∆Expert PS, row Agentic AI)
- EST45: In Task1, General AI versus Human-only on Change in CIT: human evaluation, for PhD subsample, at post-intervention change — 0.318* (Table 3, col ∆Expert CIT, row General AI)
- EST46: In Task1, Agentic AI versus Human-only on Change in CIT: human evaluation, for PhD subsample, at post-intervention change — -0.003 (Table 3, col ∆Expert CIT, row Agentic AI)
- EST47: In Task1, General AI versus Human-only on Change in overall theory quality: LLM evaluations, for PhD subsample, at post-intervention change — 0.186** (Table 3, col ∆LLM Avg Quality, row General AI)
- EST48: In Task1, Agentic AI versus Human-only on Change in overall theory quality: LLM evaluations, for PhD subsample, at post-intervention change — 0.078 (Table 3, col ∆LLM Avg Quality, row Agentic AI)
- EST49: In Task1, General AI versus Human-only on Change in SPS: LLM evaluation, for PhD subsample, at post-intervention change — 0.139 (Table 3, col ∆LLM Avg PS, row General AI)
- EST50: In Task1, Agentic AI versus Human-only on Change in SPS: LLM evaluation, for PhD subsample, at post-intervention change — 0.314 (Table 3, col ∆LLM Avg PS, row Agentic AI)
- EST51: In Task1, General AI versus Human-only on Change in CIT: LLM evaluation, for PhD subsample, at post-intervention change — 0.025 (Table 3, col ∆LLM Avg CIT, row General AI)
- EST52: In Task1, Agentic AI versus Human-only on Change in CIT: LLM evaluation, for PhD subsample, at post-intervention change — -0.019 (Table 3, col ∆LLM Avg CIT, row Agentic AI)
- EST53: In Task1, General AI versus Human-only on Change in subjective probability of success (ΔSPS), for High Mng Exp (>= 10 years), at post-intervention change — 0.774 (Table 4, col ∆SPS, row General AI)
- EST55: In Task1, General AI versus Human-only on Change in confidence in theory (ΔCIT), for High Mng Exp (>= 10 years), at post-intervention change — 0.229* (Table 4, col ∆CIT, row General AI)
- EST56: In Task1, Agentic AI versus Human-only on Change in confidence in theory (ΔCIT), for High Mng Exp (>= 10 years), at post-intervention change — 0.385** (Table 4, col ∆CIT, row Agentic AI)
- EST57: In Task1, General AI versus Human-only on Change in overall theory quality: human expert evaluations, for High Mng Exp (>= 10 years), at post-intervention change — 0.203 (Table 4, col ∆Expert Quality, row General AI)
- EST59: In Task1, General AI versus Human-only on Change in SPS: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change — 6.247 (Table 4, col ∆Expert PS, row General AI)
- EST60: In Task1, Agentic AI versus Human-only on Change in SPS: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change — 5.174 (Table 4, col ∆Expert PS, row Agentic AI)
- EST61: In Task1, General AI versus Human-only on Change in CIT: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change — 0.020 (Table 4, col ∆Expert CIT, row General AI)
- EST62: In Task1, Agentic AI versus Human-only on Change in CIT: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change — -0.184 (Table 4, col ∆Expert CIT, row Agentic AI)
- EST63: In Task1, General AI versus Human-only on Change in overall theory quality: LLM evaluations, for High Mng Exp (>= 10 years), at post-intervention change — 0.039 (Table 4, col ∆LLM Avg Quality, row General AI)
- EST64: In Task1, Agentic AI versus Human-only on Change in overall theory quality: LLM evaluations, for High Mng Exp (>= 10 years), at post-intervention change — 0.112** (Table 4, col ∆LLM Avg Quality, row Agentic AI)
- EST65: In Task1, General AI versus Human-only on Change in SPS: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change — -0.230 (Table 4, col ∆LLM Avg PS, row General AI)
- EST66: In Task1, Agentic AI versus Human-only on Change in SPS: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change — 0.634 (Table 4, col ∆LLM Avg PS, row Agentic AI)
- EST67: In Task1, General AI versus Human-only on Change in CIT: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change — -0.006 (Table 4, col ∆LLM Avg CIT, row General AI)
- EST68: In Task1, Agentic AI versus Human-only on Change in CIT: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change — -0.054 (Table 4, col ∆LLM Avg CIT, row Agentic AI)
- EST69: In Task1, Agentic AI versus General AI on Task delegation (autopilot behavior), for PhD subsample — None (text)
- EST70: In Task1, Agentic AI versus General AI on Copilot behavior, for PhD subsample — None (text)
- EST71: In Task1, Agentic AI versus General AI on Copilot behavior, for High Mng Exp (>= 10 years) — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| EST1 | main | In Task1, General AI versus Human-only on Change in subjective probability of success (ΔSPS), for full sample, at post-i | 1.705* | A5 |
| EST6 | main | In Task1, Agentic AI versus Human-only on Change in overall theory quality: human expert evaluations, for full sample, a | -0.033 | A5 |
| EST38 | main | In Task1, Agentic AI versus Human-only on Change in subjective probability of success (ΔSPS), for PhD subsample, at post | 8.422*** | A5 |
| EST42 | main | In Task1, Agentic AI versus Human-only on Change in overall theory quality: human expert evaluations, for PhD subsample, | 0.164 | A5 |
| EST54 | main | In Task1, Agentic AI versus Human-only on Change in subjective probability of success (ΔSPS), for High Mng Exp (>= 10 ye | 3.982* | A5 |
| EST58 | main | In Task1, Agentic AI versus Human-only on Change in overall theory quality: human expert evaluations, for High Mng Exp ( | 0.421** | A5 |
