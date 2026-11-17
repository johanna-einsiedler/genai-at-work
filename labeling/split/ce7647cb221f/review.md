# Split extraction, a trial — Beyond Black Boxes: Designing and Testing Agentic AI Systems for Strategy (ce7647cb221f)

Four passes run 2026-11-18 00:47 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 165,698 input and 133,811 output tokens, about $1.94. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Food waste strategy challenge | Participants were asked to build a profitable tech startup that reduces restaurant food waste by 50% within 5 years. They developed an initial theory of value (stage 1) and then refined it (stage 2) either independently or with AI assistance. | 976 managers on Prolific | p. 9 ✓ “In the first stage, all participants independently worked to develop their initial “theory of value” to address “the food waste challenge.”” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-only | Participants independently reviewed their work without any assistance. | Managers on Prolific |  |  | p. 9 ✓ “In the human-only condition, participants independently reviewed their work without any assistance, seeing the same interface as stage 1 and refining their theory of value.” |
| T1 | T1 |  |  | General AI | Standard GPT-4o accessed via a standard chat interface without specialized prompting or routing logic. | Managers on Prolific |  |  | p. 9 ✓ “In the general AI condition, a chat interface appeared on the right side of the screen, providing direct access to GPT-4o, which participants could freely query” |
| T2 | T1 |  |  | Agentic AI | Three-assistant agentic AI system (orchestrator routing, theory brainstormer, and theory coach). | Managers on Prolific |  |  | p. 9 ✓ “In the agentic AI condition, the same chat interface connected the participants to the three-agent AI system (as described in Section 4.2).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Change in subjective probability of success (ΔSPS) | percentage points | up | subjective |  | secondary_outcome | worker | self-reported assessment | p. 10 ✓ “Change in expected probability of success. It is the change before/after the intervention in the “expected value” of entrepreneurial theories as in Camuffo et al. (2024).” |
| O2 | Change in confidence in theory (ΔCIT) | scale points | up | subjective |  | secondary_outcome | worker | self-reported assessment | p. 10 ✓ “Change in confidence about the theory. It is the change before/after the intervention in the “confidence about the theory” or the prior belief that participants have” |
| O3 | Change in overall theory quality: human expert evaluations | scale points | up | performance | rating | productivity_quality | output | evaluation by two independent raters on a 1-5 scale based on a rubric | p. 11 ✓ “Change in overall theory quality: human expert evaluations. It is the change before/after the intervention in the “quality” of entrepreneurial theories measured as in Boussioux et al. (2024) by human experts (scales of one to five).” |
| O4 | Change in SPS: human evaluation | percentage points | up | performance | rating | productivity_quality | output | assessment by two independent raters | p. 11 ✓ “Change in subjective probability of success (SPS): human evaluation. Pre-/postchange in the expected probability of success assessed by the human expert.” |
| O5 | Change in CIT: human evaluation | scale points | up | performance | rating | productivity_quality | output | assessment by two independent raters | p. 11 ✓ “in theory (CIT): human evaluation. Pre-/postchange in confidence in the theory assessed by the human expert” |
| O6 | Change in overall theory quality: LLM evaluations | scale points | up | performance | rating | productivity_quality | output | evaluation by two reasoning LLMs | p. 11 ✓ “Change in overall theory quality: LLM evaluations. It is the change before/after the intervention in the quality of entrepreneurial theories measured as in Boussioux et al. (2024) by LLMs (scales of one to five).” |
| O7 | Change in SPS: LLM evaluation | percentage points | up | performance | rating | productivity_quality | output | assessment by two reasoning LLMs | p. 11 ✓ “Change in SPS: LLM evaluation. Pre-/postchange in the expected probability of success assessed by the LLMs.” |
| O8 | Change in CIT: LLM evaluation | scale points | up | performance | rating | productivity_quality | output | assessment by two reasoning LLMs | p. 11 ✓ “Change in CIT: LLM evaluation. Pre-/postchange in confidence in the theory assessed by the LLMs.” |
| O9 | Change in Automation Bias | 1-7 scale points | down | subjective |  | secondary_outcome | worker | survey items | p. 13 ✓ “Participants exposed to general AI consistently increase automation bias (+0.371, p < 0.01) and reduce algorithmic aversion” |
| O10 | Change in Algo Aversion | 1-7 scale points | down | subjective |  | secondary_outcome | worker | survey items | p. 13 ✓ “Participants exposed to general AI consistently increase automation bias (+0.371, p < 0.01) and reduce algorithmic aversion” |
| O11 | Task delegation (autopilot behavior) | percentage of queries | neutral | behaviour |  | adoption_usage | worker | LLM-based classification of user queries | p. 14 ✓ “Task delegation captures autopilot behavior (offloading the entire task), evaluation seeking and refinement request capture copilot behavior (iterative Table 3. Heterogeneous Treatment” |
| O12 | Copilot behavior | percentage of queries | up | behaviour |  | adoption_usage | worker | LLM-based classification of user queries | p. 14 ✓ “Task delegation captures autopilot behavior (offloading the entire task), evaluation seeking and refinement request capture copilot behavior (iterative Table 3. Heterogeneous Treatment” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, General AI versus Human-only on Change in subjective probability of success (ΔSPS), for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E2 | T1 | T2 vs C | O1 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, Agentic AI versus Human-only on Change in subjective probability of success (ΔSPS), for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E3 | T1 | T1 vs C | O2 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, General AI versus Human-only on Change in confidence in theory (ΔCIT), for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E4 | T1 | T2 vs C | O2 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, Agentic AI versus Human-only on Change in confidence in theory (ΔCIT), for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E5 | T1 | T1 vs C | O3 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, General AI versus Human-only on Change in overall theory quality: human expert evaluations, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E6 | T1 | T2 vs C | O3 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, Agentic AI versus Human-only on Change in overall theory quality: human expert evaluations, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E7 | T1 | T1 vs C | O4 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, General AI versus Human-only on Change in SPS: human evaluation, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E8 | T1 | T2 vs C | O4 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, Agentic AI versus Human-only on Change in SPS: human evaluation, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E9 | T1 | T1 vs C | O5 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, General AI versus Human-only on Change in CIT: human evaluation, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E10 | T1 | T2 vs C | O5 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, Agentic AI versus Human-only on Change in CIT: human evaluation, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E11 | T1 | T1 vs C | O6 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, General AI versus Human-only on Change in overall theory quality: LLM evaluations, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E12 | T1 | T2 vs C | O6 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, Agentic AI versus Human-only on Change in overall theory quality: LLM evaluations, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E13 | T1 | T1 vs C | O7 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, General AI versus Human-only on Change in SPS: LLM evaluation, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E14 | T1 | T2 vs C | O7 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, Agentic AI versus Human-only on Change in SPS: LLM evaluation, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E15 | T1 | T1 vs C | O8 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, General AI versus Human-only on Change in CIT: LLM evaluation, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E16 | T1 | T2 vs C | O8 | full sample | post-intervention change | ai_vs_no_ai |  | Table 1 | In Task1, Agentic AI versus Human-only on Change in CIT: LLM evaluation, for full sample, at post-intervention change | p. 12 ✓ “Table 1 reports full-sample estimates (N = 976). Relative to the Human-only condition, General AI increases ΔSPS by +1.7 percentage points” |
| E17 | T1 | T1 vs C | O9 | full sample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, General AI versus Human-only on Change in Automation Bias, for full sample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E18 | T1 | T2 vs C | O9 | full sample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, Agentic AI versus Human-only on Change in Automation Bias, for full sample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E19 | T1 | T1 vs C | O10 | full sample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, General AI versus Human-only on Change in Algo Aversion, for full sample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E20 | T1 | T2 vs C | O10 | full sample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for full sample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E21 | T1 | T1 vs C | O9 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, General AI versus Human-only on Change in Automation Bias, for PhD subsample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E22 | T1 | T2 vs C | O9 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, Agentic AI versus Human-only on Change in Automation Bias, for PhD subsample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E23 | T1 | T1 vs C | O10 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, General AI versus Human-only on Change in Algo Aversion, for PhD subsample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E24 | T1 | T2 vs C | O10 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for PhD subsample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E25 | T1 | T1 vs C | O9 | Non-PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, General AI versus Human-only on Change in Automation Bias, for Non-PhD subsample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E26 | T1 | T2 vs C | O9 | Non-PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, Agentic AI versus Human-only on Change in Automation Bias, for Non-PhD subsample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E27 | T1 | T1 vs C | O10 | Non-PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, General AI versus Human-only on Change in Algo Aversion, for Non-PhD subsample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E28 | T1 | T2 vs C | O10 | Non-PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for Non-PhD subsample, at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E29 | T1 | T1 vs C | O9 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, General AI versus Human-only on Change in Automation Bias, for High Mng Exp (>= 10 years), at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E30 | T1 | T2 vs C | O9 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, Agentic AI versus Human-only on Change in Automation Bias, for High Mng Exp (>= 10 years), at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E31 | T1 | T1 vs C | O10 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, General AI versus Human-only on Change in Algo Aversion, for High Mng Exp (>= 10 years), at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E32 | T1 | T2 vs C | O10 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for High Mng Exp (>= 10 years), at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E33 | T1 | T1 vs C | O9 | Low Mng Exp (< 10 years) | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, General AI versus Human-only on Change in Automation Bias, for Low Mng Exp (< 10 years), at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E34 | T1 | T2 vs C | O9 | Low Mng Exp (< 10 years) | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, Agentic AI versus Human-only on Change in Automation Bias, for Low Mng Exp (< 10 years), at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E35 | T1 | T1 vs C | O10 | Low Mng Exp (< 10 years) | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, General AI versus Human-only on Change in Algo Aversion, for Low Mng Exp (< 10 years), at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E36 | T1 | T2 vs C | O10 | Low Mng Exp (< 10 years) | post-intervention change | ai_vs_no_ai |  | Table 2 | In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for Low Mng Exp (< 10 years), at post-intervention change | p. 13 ✓ “To shed light on this phenomenon, we examined the before/after intervention changes in AI automation bias and aversion of the participants (Table 2) under different experimental conditions.” |
| E37 | T1 | T1 vs C | O1 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, General AI versus Human-only on Change in subjective probability of success (ΔSPS), for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E38 | T1 | T2 vs C | O1 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, Agentic AI versus Human-only on Change in subjective probability of success (ΔSPS), for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E39 | T1 | T1 vs C | O2 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, General AI versus Human-only on Change in confidence in theory (ΔCIT), for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E40 | T1 | T2 vs C | O2 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, Agentic AI versus Human-only on Change in confidence in theory (ΔCIT), for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E41 | T1 | T1 vs C | O3 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, General AI versus Human-only on Change in overall theory quality: human expert evaluations, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E42 | T1 | T2 vs C | O3 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, Agentic AI versus Human-only on Change in overall theory quality: human expert evaluations, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E43 | T1 | T1 vs C | O4 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, General AI versus Human-only on Change in SPS: human evaluation, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E44 | T1 | T2 vs C | O4 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, Agentic AI versus Human-only on Change in SPS: human evaluation, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E45 | T1 | T1 vs C | O5 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, General AI versus Human-only on Change in CIT: human evaluation, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E46 | T1 | T2 vs C | O5 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, Agentic AI versus Human-only on Change in CIT: human evaluation, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E47 | T1 | T1 vs C | O6 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, General AI versus Human-only on Change in overall theory quality: LLM evaluations, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E48 | T1 | T2 vs C | O6 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, Agentic AI versus Human-only on Change in overall theory quality: LLM evaluations, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E49 | T1 | T1 vs C | O7 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, General AI versus Human-only on Change in SPS: LLM evaluation, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E50 | T1 | T2 vs C | O7 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, Agentic AI versus Human-only on Change in SPS: LLM evaluation, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E51 | T1 | T1 vs C | O8 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, General AI versus Human-only on Change in CIT: LLM evaluation, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E52 | T1 | T2 vs C | O8 | PhD subsample | post-intervention change | ai_vs_no_ai |  | Table 3 | In Task1, Agentic AI versus Human-only on Change in CIT: LLM evaluation, for PhD subsample, at post-intervention change | p. 14 ✓ “High-education (PhD) subsample (N = 113; Table 3): General AI increases ΔSPS by +4.71 percentage points (p < 0.05).” |
| E53 | T1 | T1 vs C | O1 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, General AI versus Human-only on Change in subjective probability of success (ΔSPS), for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E54 | T1 | T2 vs C | O1 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, Agentic AI versus Human-only on Change in subjective probability of success (ΔSPS), for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E55 | T1 | T1 vs C | O2 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, General AI versus Human-only on Change in confidence in theory (ΔCIT), for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E56 | T1 | T2 vs C | O2 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, Agentic AI versus Human-only on Change in confidence in theory (ΔCIT), for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E57 | T1 | T1 vs C | O3 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, General AI versus Human-only on Change in overall theory quality: human expert evaluations, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E58 | T1 | T2 vs C | O3 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, Agentic AI versus Human-only on Change in overall theory quality: human expert evaluations, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E59 | T1 | T1 vs C | O4 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, General AI versus Human-only on Change in SPS: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E60 | T1 | T2 vs C | O4 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, Agentic AI versus Human-only on Change in SPS: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E61 | T1 | T1 vs C | O5 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, General AI versus Human-only on Change in CIT: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E62 | T1 | T2 vs C | O5 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, Agentic AI versus Human-only on Change in CIT: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E63 | T1 | T1 vs C | O6 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, General AI versus Human-only on Change in overall theory quality: LLM evaluations, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E64 | T1 | T2 vs C | O6 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, Agentic AI versus Human-only on Change in overall theory quality: LLM evaluations, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E65 | T1 | T1 vs C | O7 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, General AI versus Human-only on Change in SPS: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E66 | T1 | T2 vs C | O7 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, Agentic AI versus Human-only on Change in SPS: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E67 | T1 | T1 vs C | O8 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, General AI versus Human-only on Change in CIT: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E68 | T1 | T2 vs C | O8 | High Mng Exp (>= 10 years) | post-intervention change | ai_vs_no_ai |  | Table 4 | In Task1, Agentic AI versus Human-only on Change in CIT: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change | p. 14 ✓ “High managerial experience subsample (≥10 years; N = 184; Table 4): Agentic AI shows an association with quality improvements for experienced managers” |
| E69 | T1 | T2 vs T1 | O11 | PhD subsample |  | ai_vs_ai |  |  | In Task1, Agentic AI versus General AI on Task delegation (autopilot behavior), for PhD subsample | p. 15 ✓ “Highly educated participants (PhDs) under the Agentic AI condition showed elevated autopilot behavior (34% versus 22%) and reduced copilot behavior (36% versus 41%)” |
| E70 | T1 | T2 vs T1 | O12 | PhD subsample |  | ai_vs_ai |  |  | In Task1, Agentic AI versus General AI on Copilot behavior, for PhD subsample | p. 15 ✓ “Highly educated participants (PhDs) under the Agentic AI condition showed elevated autopilot behavior (34% versus 22%) and reduced copilot behavior (36% versus 41%)” |
| E71 | T1 | T2 vs T1 | O12 | High Mng Exp (>= 10 years) |  | ai_vs_ai |  |  | In Task1, Agentic AI versus General AI on Copilot behavior, for High Mng Exp (>= 10 years) | p. 15 ✓ “Experienced managers showed the opposite: elevated copilot behavior in Agentic AI (36% versus 26%).” |

## b. The exhibits as printed

### Table 1 (p. 10) — Average Treatment Effects on ∆Outcomes

Cells found on the page: 60/60 (table_cells).

| Dependent variable | ∆SPS | ∆CIT | ∆Expert Quality | ∆Expert PS | ∆Expert CIT | ∆LLM Avg Quality | ∆LLM Avg PS | ∆LLM Avg CIT |
|---|---|---|---|---|---|---|---|---|
| General AI | 1.705* | 0.205*** | 0.255*** | 6.224*** | -0.008 | 0.100*** | 0.331* | -0.010 |
| General AI (SE) | (0.896) | (0.064) | (0.092) | (2.016) | (0.062) | (0.023) | (0.189) | (0.013) |
| General AI (p-value) | [0.057] | [0.001] | [0.006] | [0.002] | [0.903] | [0.000] | [0.080] | [0.451] |
| Agentic AI | 3.280*** | 0.229*** | -0.033 | -0.851 | -0.101* | 0.037 | 0.494*** | -0.049*** |
| Agentic AI (SE) | (0.922) | (0.063) | (0.085) | (1.799) | (0.061) | (0.023) | (0.191) | (0.014) |
| Agentic AI (p-value) | [0.000] | [0.000] | [0.699] | [0.636] | [0.098] | [0.107] | [0.010] | [0.001] |
| Algo Aversion | -1.176*** | -0.074*** | 0.039 | 0.839 | -0.022 | -0.015 | -0.084 | -0.008 |
| Algo Aversion (SE) | (0.446) | (0.028) | (0.033) | (0.718) | (0.023) | (0.009) | (0.078) | (0.005) |
| Algo Aversion (p-value) | [0.009] | [0.008] | [0.246] | [0.243] | [0.344] | [0.101] | [0.279] | [0.132] |
| Automation Bias | 0.904** | 0.060** | 0.063* | 1.524* | 0.006 | 0.017* | 0.064 | -0.004 |
| Automation Bias (SE) | (0.417) | (0.026) | (0.036) | (0.809) | (0.023) | (0.009) | (0.073) | (0.005) |
| Automation Bias (p-value) | [0.031] | [0.023] | [0.082] | [0.060] | [0.786] | [0.077] | [0.376] | [0.494] |
| GenAI Expertise pre | 0.174 | 0.023 | -0.019 | -0.286 | 0.024 | -0.001 | -0.030 | 0.001 |
| GenAI Expertise pre (SE) | (0.305) | (0.019) | (0.025) | (0.526) | (0.020) | (0.006) | (0.054) | (0.004) |
| GenAI Expertise pre (p-value) | [0.568] | [0.231] | [0.436] | [0.586] | [0.224] | [0.899] | [0.574] | [0.799] |
| edField - Health Sciences | -1.403 | 0.042 | -0.191* | -2.900 | -0.023 | -0.049* | -0.209 | 0.015 |
| edField - Health Sciences (SE) | (1.134) | (0.074) | (0.113) | (2.495) | (0.079) | (0.029) | (0.212) | (0.017) |
| edField - Health Sciences (p-value) | [0.216] | [0.564] | [0.092] | [0.245] | [0.776] | [0.095] | [0.324] | [0.375] |
| Constant | 4.501*** | 0.074 | 0.290** | 6.470** | -0.163 | 0.045 | 0.325 | 0.005 |
| Constant (SE) | (1.729) | (0.108) | (0.131) | (2.724) | (0.107) | (0.031) | (0.278) | (0.022) |
| Constant (p-value) | [0.009] | [0.494] | [0.027] | [0.018] | [0.129] | [0.150] | [0.243] | [0.819] |
| Observations | 976 | 976 | 975 | 976 | 976 | 976 | 976 | 976 |
| R2 | 0.039 | 0.038 | 0.021 | 0.024 | 0.006 | 0.033 | 0.012 | 0.017 |
| Robust SE | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

*Notes:* Robust standard errors (SEs) are given in parentheses; p-values are in brackets. Controls per full-sample balance table. *p < 0.10; **p < 0.05; ***p < 0.01.

### Table 2 (p. 13) — Average Treatment Effects on ∆Automation Bias and ∆AI Aversion

Cells found on the page: 60/60 (table_cells).

| Variable | All observations: ∆Automation Bias | All observations: ∆Algo Aversion | PhD subsample: ∆Automation Bias | PhD subsample: ∆Algo Aversion | Non-PhD subsample: ∆Automation Bias | Non-PhD subsample: ∆Algo Aversion | High Mng Exp (≥10 years): ∆Automation Bias | High Mng Exp (≥10 years): ∆Algo Aversion | Low Mng Exp (<10 years): ∆Automation Bias | Low Mng Exp (<10 years): ∆Algo Aversion |
|---|---|---|---|---|---|---|---|---|---|---|
| General AI | 0.371*** | -0.344*** | 0.587** | -0.054 | 0.330*** | -0.401*** | 0.319* | -0.180 | 0.416*** | -0.395*** |
| General AI (SE) | (0.080) | (0.084) | (0.280) | (0.249) | (0.082) | (0.089) | (0.184) | (0.199) | (0.090) | (0.094) |
| General AI (p-value) | [0.000] | [0.000] | [0.038] | [0.830] | [0.000] | [0.000] | [0.085] | [0.368] | [0.000] | [0.000] |
| Agentic AI | 0.183** | -0.151 | 0.105 | 0.199 | 0.163* | -0.214** | 0.116 | -0.059 | 0.222** | -0.187* |
| Agentic AI (SE) | (0.085) | (0.093) | (0.264) | (0.273) | (0.090) | (0.100) | (0.204) | (0.213) | (0.094) | (0.100) |
| Agentic AI (p-value) | [0.031] | [0.103] | [0.691] | [0.467] | [0.071] | [0.033] | [0.573] | [0.782] | [0.018] | [0.062] |
| ∆SPS | 0.006 | -0.008** | 0.019 | -0.025* | 0.006 | -0.008** | 0.013 | -0.023*** | 0.005 | -0.007 |
| ∆SPS (SE) | (0.004) | (0.004) | (0.011) | (0.013) | (0.004) | (0.004) | (0.010) | (0.009) | (0.004) | (0.004) |
| ∆SPS (p-value) | [0.115] | [0.027] | [0.101] | [0.060] | [0.118] | [0.049] | [0.201] | [0.009] | [0.228] | [0.124] |
| ∆CIT | 0.071 | -0.085* | -0.071 | 0.016 | 0.075 | -0.076 | 0.047 | -0.135 | 0.067 | -0.050 |
| ∆CIT (SE) | (0.049) | (0.048) | (0.148) | (0.083) | (0.050) | (0.056) | (0.129) | (0.148) | (0.053) | (0.052) |
| ∆CIT (p-value) | [0.144] | [0.079] | [0.636] | [0.849] | [0.137] | [0.180] | [0.717] | [0.362] | [0.208] | [0.333] |
| AI Expertise (Pre) | -0.070*** | 0.147*** | — | — | — | — | — | — | — | — |
| AI Expertise (Pre) (SE) | (0.023) | (0.024) | — | — | — | — | — | — | — | — |
| AI Expertise (Pre) (p-value) | [0.002] | [0.000] | — | — | — | — | — | — | — | — |
| ∆AI Expertise | — | — | 0.768*** | -0.605*** | — | — | — | — | — | — |
| ∆AI Expertise (SE) | — | — | (0.232) | (0.161) | — | — | — | — | — | — |
| ∆AI Expertise (p-value) | — | — | [0.001] | [0.000] | — | — | — | — | — | — |
| edField: Health Sciences | -0.143 | 0.158 | — | — | — | — | -0.082 | -0.024 | — | — |
| edField: Health Sciences (SE) | (0.128) | (0.126) | — | — | — | — | (0.144) | (0.136) | — | — |
| edField: Health Sciences (p-value) | [0.263] | [0.210] | — | — | — | — | [0.569] | [0.859] | — | — |
| edField: Other | — | — | — | — | -0.008 | -0.188 | — | — | — | — |
| edField: Other (SE) | — | — | — | — | (0.123) | (0.138) | — | — | — | — |
| edField: Other (p-value) | — | — | — | — | [0.948] | [0.176] | — | — | — | — |
| edLevel: Bachelors | — | — | — | — | — | — | 0.205 | -0.602*** | — | — |
| edLevel: Bachelors (SE) | — | — | — | — | — | — | (0.155) | (0.162) | — | — |
| edLevel: Bachelors (p-value) | — | — | — | — | — | — | [0.188] | [0.000] | — | — |
| Job: Accounting & Fin | — | — | 0.156 | -0.125 | — | — | — | — | — | — |
| Job: Accounting & Fin (SE) | — | — | (0.303) | (0.301) | — | — | — | — | — | — |
| Job: Accounting & Fin (p-value) | — | — | [0.607] | [0.679] | — | — | — | — | — | — |
| Job: IT | — | — | 0.230 | -0.053 | — | — | — | — | — | — |
| Job: IT (SE) | — | — | (0.416) | (0.296) | — | — | — | — | — | — |
| Job: IT (p-value) | — | — | [0.582] | [0.858] | — | — | — | — | — | — |
| Job: Strategy & Planning | — | — | — | — | — | — | 0.135 | 0.662*** | — | — |
| Job: Strategy & Planning (SE) | — | — | — | — | — | — | (0.212) | (0.214) | — | — |
| Job: Strategy & Planning (p-value) | — | — | — | — | — | — | [0.525] | [0.002] | — | — |
| Industry: Manufacturing | — | — | — | — | — | — | -0.157 | 0.147 | — | — |
| Industry: Manufacturing (SE) | — | — | — | — | — | — | (0.216) | (0.197) | — | — |
| Industry: Manufacturing (p-value) | — | — | — | — | — | — | [0.468] | [0.457] | — | — |
| Constant | 0.261** | -0.697*** | -0.245 | 0.109 | -0.076 | 0.052 | -0.198 | 0.094 | -0.094 | 0.060 |
| Constant (SE) | (0.127) | (0.139) | (0.166) | (0.145) | (0.060) | (0.065) | (0.145) | (0.167) | (0.065) | (0.065) |
| Constant (p-value) | [0.040] | [0.000] | [0.142] | [0.455] | [0.207] | [0.426] | [0.173] | [0.574] | [0.149] | [0.359] |
| Observations | 976 | 976 | 113 | 113 | 863 | 863 | 184 | 184 | 792 | 792 |
| R2 | 0.048 | 0.076 | 0.249 | 0.145 | 0.032 | 0.042 | 0.057 | 0.208 | 0.038 | 0.032 |
| Robust S.E. | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

*Notes:* Robust standard errors (SEs) are given in parentheses; p-values are in brackets. All: Full-sample balance controls. PhD/No-PhD/High Mng Exp/Low Mng Exp: Respective balance table controls. *p < 0.10; **p < 0.05; ***p < 0.01.

### Table 3 (p. 14) — Heterogeneous Treatment Effects on ∆Outcomes: PhD Subsample

Cells found on the page: 60/60 (table_cells).

| Dependent variable | ∆SPS | ∆CIT | ∆Expert Quality | ∆Expert PS | ∆Expert CIT | ∆LLM Avg Quality | ∆LLM Avg PS | ∆LLM Avg CIT |
|---|---|---|---|---|---|---|---|---|
| General AI | 4.713** | 0.115 | 0.547* | 15.882** | 0.318* | 0.186** | 0.139 | 0.025 |
| General AI (SE) | (2.218) | (0.173) | (0.329) | (7.368) | (0.189) | (0.082) | (0.605) | (0.039) |
| General AI (p-value) | [0.036] | [0.508] | [0.099] | [0.033] | [0.095] | [0.024] | [0.819] | [0.527] |
| Agentic AI | 8.422*** | -0.064 | 0.164 | 4.983 | -0.003 | 0.078 | 0.314 | -0.019 |
| Agentic AI (SE) | (2.326) | (0.203) | (0.241) | (5.663) | (0.224) | (0.067) | (0.548) | (0.045) |
| Agentic AI (p-value) | [0.000] | [0.754] | [0.498] | [0.381] | [0.988] | [0.243] | [0.568] | [0.671] |
| Automation Bias | 1.467* | 0.019 | 0.059 | 1.134 | -0.055 | 0.014 | 0.052 | 0.020* |
| Automation Bias (SE) | (0.761) | (0.076) | (0.093) | (2.087) | (0.072) | (0.030) | (0.242) | (0.012) |
| Automation Bias (p-value) | [0.057] | [0.808] | [0.526] | [0.588] | [0.449] | [0.635] | [0.830] | [0.090] |
| Job - Accounting & Fin | 1.375 | -0.025 | -0.307 | -6.774 | -0.157 | -0.032 | 0.780* | -0.005 |
| Job - Accounting & Fin (SE) | (2.170) | (0.180) | (0.341) | (6.706) | (0.195) | (0.064) | (0.470) | (0.041) |
| Job - Accounting & Fin (p-value) | [0.528] | [0.891] | [0.370] | [0.315] | [0.421] | [0.620] | [0.100] | [0.904] |
| ∆GenAI Expertise | -4.313** | 0.116 | -0.027 | 1.866 | 0.073 | 0.012 | 0.612 | -0.082*** |
| ∆GenAI Expertise (SE) | (2.161) | (0.145) | (0.179) | (4.155) | (0.140) | (0.059) | (0.423) | (0.027) |
| ∆GenAI Expertise (p-value) | [0.049] | [0.425] | [0.880] | [0.654] | [0.605] | [0.834] | [0.151] | [0.003] |
| Job - IT | -1.729 | 0.134 | -0.244 | 2.780 | 0.474 | 0.262 | 1.866 | -0.087* |
| Job - IT (SE) | (7.621) | (0.435) | (0.421) | (9.275) | (0.294) | (0.207) | (1.347) | (0.050) |
| Job - IT (p-value) | [0.821] | [0.758] | [0.563] | [0.765] | [0.110] | [0.209] | [0.169] | [0.086] |
| Constant | 2.475** | 0.236** | 0.228 | 2.380 | -0.131 | 0.005 | -0.260 | 0.000 |
| Constant (SE) | (0.974) | (0.103) | (0.142) | (2.958) | (0.121) | (0.026) | (0.271) | (0.026) |
| Constant (p-value) | [0.013] | [0.025] | [0.112] | [0.423] | [0.278] | [0.833] | [0.339] | [0.990] |
| Observations | 113.000 | 113.000 | 113.000 | 113.000 | 113.000 | 113.000 | 113.000 | 113.000 |
| R2 | 0.151 | 0.021 | 0.044 | 0.076 | 0.050 | 0.111 | 0.098 | 0.111 |
| Robust SE | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

*Notes:* Robust standard errors (SEs) are given in parentheses; p-values are in brackets. Controls per PhD balance table. *p < 0.10; **p < 0.05; ***p < 0.01.

### Table 4 (p. 15) — Heterogeneous Treatment Effects on ∆Outcomes: High Managerial Experience ≥ 10 Ye ars

Cells found on the page: 60/60 (table_cells).

| Dependent variable | ∆SPS | ∆CIT | ∆Expert Quality | ∆Expert PS | ∆Expert CIT | ∆LLM Avg Quality | ∆LLM Avg PS | ∆LLM Avg CIT |
|---|---|---|---|---|---|---|---|---|
| General AI | 0.774 | 0.229* | 0.203 | 6.247 | 0.020 | 0.039 | -0.230 | -0.006 |
| General AI (SE) | (1.773) | (0.137) | (0.218) | (4.806) | (0.147) | (0.059) | (0.452) | (0.034) |
| General AI (p-value) | [0.663] | [0.097] | [0.353] | [0.195] | [0.891] | [0.506] | [0.611] | [0.852] |
| Agentic AI | 3.982* | 0.385** | 0.421** | 5.174 | -0.184 | 0.112** | 0.634 | -0.054 |
| Agentic AI (SE) | (2.158) | (0.152) | (0.210) | (4.053) | (0.150) | (0.051) | (0.480) | (0.038) |
| Agentic AI (p-value) | [0.067] | [0.012] | [0.046] | [0.203] | [0.223] | [0.029] | [0.188] | [0.157] |
| edField - Health Sciences | -1.797 | -0.019 | 0.134 | 0.099 | 0.098 | 0.036 | 0.420 | 0.017 |
| edField - Health Sciences (SE) | (1.750) | (0.123) | (0.168) | (3.595) | (0.123) | (0.047) | (0.376) | (0.029) |
| edField - Health Sciences (p-value) | [0.306] | [0.874] | [0.424] | [0.978] | [0.425] | [0.453] | [0.265] | [0.566] |
| Job - Strategy & Planning | -1.733 | -0.240** | 0.198 | 1.400 | -0.145 | -0.120 | -0.980 | 0.098** |
| Job - Strategy & Planning (SE) | (2.313) | (0.119) | (0.328) | (5.489) | (0.159) | (0.077) | (0.656) | (0.040) |
| Job - Strategy & Planning (p-value) | [0.455] | [0.045] | [0.547] | [0.799] | [0.364] | [0.123] | [0.137] | [0.015] |
| Industry - Manufacturing | -1.632 | -0.126 | -0.337 | -10.090 | -0.188 | 0.011 | 0.899 | 0.031 |
| Industry - Manufacturing (SE) | (2.215) | (0.154) | (0.294) | (6.384) | (0.142) | (0.096) | (0.684) | (0.038) |
| Industry - Manufacturing (p-value) | [0.462] | [0.416] | [0.254] | [0.116] | [0.190] | [0.911] | [0.190] | [0.411] |
| Constant | 5.641*** | 0.131 | -0.061 | 2.815 | -0.069 | 0.050 | 0.462 | -0.032 |
| Constant (SE) | (1.265) | (0.101) | (0.162) | (3.296) | (0.119) | (0.035) | (0.329) | (0.028) |
| Constant (p-value) | [0.000] | [0.196] | [0.706] | [0.394] | [0.563] | [0.154] | [0.162] | [0.243] |
| Observations | 184.000 | 184.000 | 184.000 | 184.000 | 184.000 | 184.000 | 184.000 | 184.000 |
| R2 | 0.030 | 0.052 | 0.033 | 0.027 | 0.022 | 0.047 | 0.054 | 0.047 |
| Robust SE | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

*Notes:* Robust standard errors (SEs) are given in parentheses; p-values are in brackets. Controls per High-MngExp balance table. *p < 0.10; **p < 0.05; ***p < 0.01.

### Figure 1 (p. 7) — Full Aristotle Architecture

Shows the conceptual architecture of the system. No numeric effect sizes or sample sizes are presented.

### Figure 2 (p. 7) — Simplified Experimental Architecture: Three-Assistant System with Autonomous Routing

Diagram displaying the streamlined three-agent system architecture used for testing. No numeric effects are presented.

### Figure 3 (p. 16) — Taxonomy of Agentic AI Systems for Strategy

A chart detailing the taxonomy and design space for agentic AI. No numerical estimates are printed.

### Numbers stated in the text

- p. 3 ✓ “We recruit 976 managers on Prolific to solve a strategic challenge and randomly assign them to one of three conditions: (1) human only (no AI assistance), (2) general AI assistance (GPT-4o accessed via a standard chat interface), or (3) theory-based agentic AI assistance (the three-assistant version of Aristotle).” — Sample size and experimental arms.
- p. 9 ✓ “The exploratory randomized controlled trial was conducted in December 2024 with 976 participants all exposed to the theory-based approach to strategic decision making.” — Experiment date and sample size.
- p. 9 ✓ “The challenge consists of asking participants to “build a profitable tech startup that reduces restaurant food waste by 50% within 5 years.”” — The strategic challenge presented to participants.
- p. 9 ✓ “These exclusion criteria resulted in dropping 373 participants from an initial sample of 1,349, yielding our final analytical sample of 976 participants.” — Sample size after exclusions.
- p. 9 ✓ “To incentivize thoughtful engagement, we informed all participants that the top 33% of performers would receive double compensation.” — Performance incentive for participants.
- p. 9 ✓ “To assign participants to experimental conditions, we used minimized block randomization (batch size = 50) based on three covariates: (1) education level and field, (2) AI aversion, and (3) level of self-confidence.” — Randomization procedure and batch size.
- p. 9 ✓ “Our final sample comprises 976 participants. On average, they were 40 years old, and about 47% of them were females.” — Final sample size and demographics.
- p. 10 ✗ “They were highly educated, with 44.34% possessing at least a master’s degree.” — Education level of participants.
- p. 10 ✓ “The most common field of higher education was STEM (33% of the sample), followed by business and economics degrees (20%) and humanities (15.49%).” — Fields of higher education in the sample.
- p. 10 ✓ “They had, on average, eight years of work experience and four years of managerial experience.” — Participants' average work and managerial experience.
- p. 11 ✓ “For each theory and dimension, we conducted 10 evaluation runs per model (20 total), setting the output to a precise structured JSON format.” — LLM evaluation runs.
- p. 11 ✓ “In Online Appendix E, Table A11 and Table A12, we report reliability between LLM models (κ = 0.070 using integer matching; κ = 0.008 using tercile categorization) and between human and LLM assessments (κ = 0.097 using integer matching; κ = 0.227 using tercile categorization).” — Interrater reliability between LLMs and human experts.
- p. 11 ✓ “In particular, when using tercile categorization, human experts showed fair agreement with the LLM evaluations (κ = 0.227), with the strongest agreement observed between human experts and Claude (κ = 0.314).” — Agreement between human experts and LLMs using tercile categorization.
- p. 11 ✓ “We found that human experts and LLMs showed fair agreement when assessing the probability of success (κ = 0.25), suggesting that they generally align in the strategic viability judgements.” — Agreement on probability of success between human experts and LLMs.
- p. 11 ✓ “Interestingly, the two LLMs showed strong consistency with each other in probability assessments (κ = 0.636), even when they disagreed with human experts.” — Agreement on probability of success between the two LLMs.
- p. 12 ✓ “The initial average SPS is 63.3 (standard deviation (SD) = 23.5).” — Initial average subjective probability of success.
- p. 12 ✓ “Familiarity with general AI and self-reported prompting skills is moderate (sample means of 4.63 and 4.87, respectively).” — Average familiarity with general AI and prompting skills.
- p. 12 ✓ “Algorithmic aversion averages 4.99 (SD = 1.19) and automation bias 4.04 (SD = 1.41).” — Baseline algorithmic aversion and automation bias.
- p. 12 ✓ “After intervention, SPS increases to 70.5 (22.3), whereas CIT remains essentially unchanged on average (5.26).” — Post-intervention SPS and CIT averages.
- p. 12 ✓ “Interestingly, algorithmic aversion decreases (to 4.76), and automation bias increases (to 4.21).” — Post-intervention changes in algorithmic aversion and automation bias.
- p. 12 ✓ “The average change in SPS is +7.26 percentage points (12.16).” — Average change in subjective probability of success.
- p. 12 ✓ “In the control group, SPS increases by +5.15 percentage points, providing a baseline for cross-treatment comparisons.” — Average change in SPS for the control group.
- p. 12 ✓ “At baseline, the quality assessed by experts and the probability of success assessed by experts are correlated at 0.92.” — Correlation between expert-assessed quality and probability of success.
- p. 12 ✓ “The quality assessed by LLMs correlates 0.74 with the quality assessed by experts and 0.75 with the probability assessed by experts.” — Correlations between LLM and expert assessments.
- p. 12 ✓ “The probability of success assessed with one LLM is correlated 0.89 with the quality assessed with the other LLM.” — Correlation between assessments from different LLMs.
- p. 12 ✓ “Relative to the Human-only condition, General AI increases ∆ SPS by +1.7 percentage points (p = 0.057) and ∆ CIT by +0.21 (p < 0.01).” — Effect of General AI on SPS and CIT.
- p. 12 ✓ “Agentic AI increases ∆ SPS by +3.28 percentage points (p < 0.01) and ∆ CIT by +0.23 (p < 0.01).” — Effect of Agentic AI on SPS and CIT.
- p. 12 ✓ “Moving to human expert evaluations, General AI slightly increases quality and probability of success (∆ expert quality +0.26; p < 0.01) and ∆ expert SPS +6.2 percentage points (p < 0.01).” — Effect of General AI on expert-evaluated quality and probability of success.
- p. 12 ✓ “Agentic AI instead neither improves expert-rated quality nor expert-rated SPS (coefficients not significant) and shows a small negative effect on ∆ expert confidence (-0.10, p < 0.10).” — Effect of Agentic AI on expert-rated outcomes.
- p. 12 ✓ “This lack of gains occurs despite participants in both treatment groups significantly increasing automation bias (General AI: +0.371, p < 0.01; Agentic AI: +0.183, p < 0.05) and General AI reducing algorithmic aversion (-0.344, p < 0.01).” — Changes in automation bias and algorithmic aversion across treatments.
- p. 12 ✓ “The weak but positive association between self-reported AI automation bias and performance improvements (β = 0.063, p < 0.10) contradicts theoretical predictions (Parasuraman and Manzey 2010).” — Association between automation bias and performance improvements.
- p. 12 ✓ “Regarding LLM evaluations, General AI modestly increases quality (∆ LLM quality (+0.10, p < 0.01), but not probability of success.” — Effect of General AI on LLM-evaluated quality.
- p. 12 ✓ “Agentic AI increases the quality assessed with LLM (∆ LLM SPS by +0.494 percentage points; p < 0.010) and slightly reduces LLM-assessed confidence in theory (∆ LLM confidence (-0.049, p < 0.01) without increasing LLM-assessed quality.” — Effect of Agentic AI on LLM-evaluated outcomes.
- p. 13 ✓ “Participants exposed to general AI consistently increase automation bias (+0.371, p < 0.01) and reduce algorithmic aversion (-0.344, p < 0.01).” — Effects of general AI on automation bias and algorithmic aversion.
- p. 14 ✓ “Participants exposed to agentic AI instead show smaller increases in automation bias (+0.183, p < 0.05) without significantly changing algorithmic aversion, suggesting that its theory-based approach may partially mitigate blind reliance.” — Effects of agentic AI on automation bias and algorithmic aversion.
- p. 14 ✓ “General AI increases ∆ SPS by +4.71 percentage points (p < 0.05).” — Effect of General AI on SPS for the PhD subsample.
- p. 14 ✓ “In addition, its effect on quality and probability of success (externally assessed) improves significantly compared with full-sample estimates (∆ expert quality +0.55, p < 0.10; ∆ expert SPS +15.9 percentage points, p < 0.05; and a marginal increase in ∆ expert confidence, +0.32, p < 0.10).” — Effect of General AI on externally assessed outcomes for the PhD subsample.
- p. 14 ✓ “Agentic AI produces a large behavioral effect (∆ SPS +8.42 percentage points, p < 0.01) without the corresponding quality improvements.” — Behavioral effect of Agentic AI for the PhD subsample.
- p. 14 ✓ “Surprisingly, PhDs show no significant change in automation bias if assigned to the agentic AI condition, whereas those in the general AI group increase their automation bias (+0.587, p < 0.05).” — Effect on automation bias for PhDs by AI condition.
- p. 14 ✓ “Agentic AI shows an association with quality improvements for experienced managers (∆ expert quality +0.421, p < 0.05) without increased self-reported automation bias (+0.116, p = 0.573).” — Effect of Agentic AI on experienced managers.
- p. 14 ✓ “Experienced managers also show positive changes in subjective assessments (∆ SPS +3.982 percentage points, p < 0.10; ∆ CIT +0.385, p < 0.05) and LLM-assessed quality (∆ LLM quality +0.112, p < 0.05).” — Subjective and LLM-assessed outcome changes for experienced managers.
- p. 14 ✓ “General AI produces smaller effects for this group (∆ CIT +0.230, p < 0.10) without significant quality gains assessed by experts.” — Effect of General AI for experienced managers.
- p. 14 ✓ “Specifically, we analyzed 1,273 messages from 603 participants (609 threads), classifying user intent into seven categories to understand the typical questions that users were asking.” — Sample of user messages and threads analyzed.
- p. 15 ✓ “The participants averaged 2.1 queries; 39% asked only one question.” — Average user queries and single query percentage.
- p. 15 ✓ “Single-query users favored task delegation (39%) over copilot engagement (22%); multiquery users showed the reverse (27% versus 30%), suggesting distinct orientations from the outset.” — User engagement behaviors based on query count.
- p. 15 ✓ “Task delegation decreased from 32% (first query) to 19% (third query), whereas copilot behavior increased from 27% to 37%—a shift from autopilot to iterative engagement.” — Shift in task delegation and copilot behavior over successive queries.
- p. 15 ✓ “Highly educated participants (PhDs) under the Agentic AI condition showed elevated autopilot behavior (34% versus 22%) and reduced copilot behavior (36% versus 41%)—delegating the strategy task to AI without iteration.” — AI engagement styles of highly educated participants.
- p. 15 ✓ “Experienced managers showed the opposite: elevated copilot behavior in Agentic AI (36% versus 26%).” — AI engagement style of experienced managers.
- p. 15 ✓ “General AI produced a similar pattern, increasing both confidence (+1.71 percentage points, p = 0.057) and quality (+0.255, p < 0.01).” — Effect of General AI on confidence and quality.
- p. 15 ✓ “Both AI treatments increased automation bias (General AI: +0.371, p < 0.01; Agentic AI: +0.183, p < 0.05), with General AI also reducing algorithmic aversion (-0.344, p < 0.01).” — Impact of AI treatments on automation bias and algorithmic aversion.
- p. 15 ✓ “Experienced managers (≥10 years) achieved quality improvements (+0.421, p < 0.05) without confidence inflation, demonstrating adaptive expertise (Chaturvedi et al. 2025).” — Quality improvement for experienced managers without confidence inflation.
- p. 15 ✓ “Their interaction patterns reflected this: elevated copilot behavior (+9.4 percentage points in evaluation and refinement), suggesting they used the system to validate rather than replace their judgment.” — Increased copilot behavior among experienced managers.
- p. 15 ✓ “Less experienced managers showed the strongest increases in automation bias (General AI: +0.416, p < 0.001; Agentic AI: +0.222, p < 0.05) with mixed performance, suggesting overreliance without critical evaluation.” — Increases in automation bias for less experienced managers.
- p. 15 ✓ “Managers with PhDs presented a puzzling pattern: maximum confidence inflation (+8.42 percentage points, p < 0.01) without quality improvements.” — Confidence inflation without quality improvements for managers with PhDs.
- p. 15 ✓ “Analysis of user interactions (Section 6.4) provides indicative behavioral evidence: PhDs in Agentic AI showed elevated task delegation (34% versus 22%), with 64% asking only a single query (versus 34% in General AI), consistent with autopilot-style engagement.” — Task delegation behavior among PhD participants.
- p. 16 ✓ “The negative correlation between AI expertise 12 and confidence inflation (� 4:3 1, p < 0:0 5) suggests these effects diminish with AI exposure (Horowitz et al. 2024” — Correlation between AI expertise and confidence inflation.

## c. The estimates mapped to the estimands

### E1 — In Task1, General AI versus Human-only on Change in subjective probability of success (ΔSPS), for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST1 | main | Table 1, col ∆SPS, row General AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | 1.705* | 1.705 | regression_coefficient | percentage points | 0.896 |  | 0.057 | [0.057] |  |  | p. 10 ✓ “General AI \| 1.705* \| 0.205*** \| 0.255*** \| 6.224*** \| -0.008 \| 0.100*** \| 0.331* \| -0.010 \|” | p. 12 ✓ “Relative to the Human-only condition, General AI increases ∆ SPS by +1.7 percentage points (p = 0.057) and ∆ CIT by +0.21 (p < 0.01).” |

*Why EST1 is the main estimate:* Only estimate of this estimand.

### E2 — In Task1, Agentic AI versus Human-only on Change in subjective probability of success (ΔSPS), for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST2 | main | Table 1, col ∆SPS, row Agentic AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | 3.280*** | 3.28 | regression_coefficient | percentage points | 0.922 |  | 0.0 | [0.000] |  |  | p. 10 ✓ “Agentic AI \| 3.280*** \| 0.229*** \| -0.033 \| -0.851 \| -0.101* \| 0.037 \| 0.494*** \| -0.049*** \|” | p. 12 ✓ “Agentic AI increases ∆ SPS by +3.28 percentage points (p < 0.01) and ∆ CIT by +0.23 (p < 0.01).” |

*Why EST2 is the main estimate:* Only estimate of this estimand.

### E3 — In Task1, General AI versus Human-only on Change in confidence in theory (ΔCIT), for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST3 | main | Table 1, col ∆CIT, row General AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | 0.205*** | 0.205 | regression_coefficient | scale points | 0.064 |  | 0.001 | [0.001] |  |  | p. 10 ✓ “General AI \| 1.705* \| 0.205*** \| 0.255*** \| 6.224*** \| -0.008 \| 0.100*** \| 0.331* \| -0.010 \|” | p. 12 ✓ “Relative to the Human-only condition, General AI increases ∆ SPS by +1.7 percentage points (p = 0.057) and ∆ CIT by +0.21 (p < 0.01).” |

*Why EST3 is the main estimate:* Only estimate of this estimand.

### E4 — In Task1, Agentic AI versus Human-only on Change in confidence in theory (ΔCIT), for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST4 | main | Table 1, col ∆CIT, row Agentic AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | 0.229*** | 0.229 | regression_coefficient | scale points | 0.063 |  | 0.0 | [0.000] |  |  | p. 10 ✓ “Agentic AI \| 3.280*** \| 0.229*** \| -0.033 \| -0.851 \| -0.101* \| 0.037 \| 0.494*** \| -0.049*** \|” | p. 12 ✓ “Agentic AI increases ∆ SPS by +3.28 percentage points (p < 0.01) and ∆ CIT by +0.23 (p < 0.01).” |

*Why EST4 is the main estimate:* Only estimate of this estimand.

### E5 — In Task1, General AI versus Human-only on Change in overall theory quality: human expert evaluations, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST5 | main | Table 1, col ∆Expert Quality, row General AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 975 | 0.255*** | 0.255 | regression_coefficient | scale points | 0.092 |  | 0.006 | [0.006] |  |  | p. 10 ✓ “General AI \| 1.705* \| 0.205*** \| 0.255*** \| 6.224*** \| -0.008 \| 0.100*** \| 0.331* \| -0.010 \|” | p. 12 ✓ “Moving to human expert evaluations, General AI slightly increases quality and probability of success (∆ expert quality +0.26; p < 0.01) and ∆ expert SPS +6.2 percentage points (p < 0.01).” |

*Why EST5 is the main estimate:* Only estimate of this estimand.

### E6 — In Task1, Agentic AI versus Human-only on Change in overall theory quality: human expert evaluations, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST6 | main | Table 1, col ∆Expert Quality, row Agentic AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 975 | -0.033 | -0.033 | regression_coefficient | scale points | 0.085 |  | 0.699 | [0.699] |  |  | p. 10 ✓ “Agentic AI \| 3.280*** \| 0.229*** \| -0.033 \| -0.851 \| -0.101* \| 0.037 \| 0.494*** \| -0.049*** \|” | p. 12 ✓ “Agentic AI instead neither improves expert-rated quality nor expert-rated SPS (coefficients not significant) and shows a small negative effect on ∆ expert confidence (-0.10, p < 0.10).” |

*Why EST6 is the main estimate:* Only estimate of this estimand.

### E7 — In Task1, General AI versus Human-only on Change in SPS: human evaluation, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST7 | main | Table 1, col ∆Expert PS, row General AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | 6.224*** | 6.224 | regression_coefficient | percentage points | 2.016 |  | 0.002 | [0.002] |  |  | p. 10 ✓ “General AI \| 1.705* \| 0.205*** \| 0.255*** \| 6.224*** \| -0.008 \| 0.100*** \| 0.331* \| -0.010 \|” | p. 12 ✓ “Moving to human expert evaluations, General AI slightly increases quality and probability of success (∆ expert quality +0.26; p < 0.01) and ∆ expert SPS +6.2 percentage points (p < 0.01).” |

*Why EST7 is the main estimate:* Only estimate of this estimand.

### E8 — In Task1, Agentic AI versus Human-only on Change in SPS: human evaluation, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST8 | main | Table 1, col ∆Expert PS, row Agentic AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | -0.851 | -0.851 | regression_coefficient | percentage points | 1.799 |  | 0.636 | [0.636] |  |  | p. 10 ✓ “Agentic AI \| 3.280*** \| 0.229*** \| -0.033 \| -0.851 \| -0.101* \| 0.037 \| 0.494*** \| -0.049*** \|” | p. 12 ✓ “Agentic AI instead neither improves expert-rated quality nor expert-rated SPS (coefficients not significant) and shows a small negative effect on ∆ expert confidence (-0.10, p < 0.10).” |

*Why EST8 is the main estimate:* Only estimate of this estimand.

### E9 — In Task1, General AI versus Human-only on Change in CIT: human evaluation, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST9 | main | Table 1, col ∆Expert CIT, row General AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | -0.008 | -0.008 | regression_coefficient | scale points | 0.062 |  | 0.903 | [0.903] |  |  | p. 10 ✓ “General AI \| 1.705* \| 0.205*** \| 0.255*** \| 6.224*** \| -0.008 \| 0.100*** \| 0.331* \| -0.010 \|” |  |

*Why EST9 is the main estimate:* Only estimate of this estimand.

### E10 — In Task1, Agentic AI versus Human-only on Change in CIT: human evaluation, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST10 | main | Table 1, col ∆Expert CIT, row Agentic AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | -0.101* | -0.101 | regression_coefficient | scale points | 0.061 |  | 0.098 | [0.098] |  |  | p. 10 ✓ “Agentic AI \| 3.280*** \| 0.229*** \| -0.033 \| -0.851 \| -0.101* \| 0.037 \| 0.494*** \| -0.049*** \|” | p. 12 ✓ “Agentic AI instead neither improves expert-rated quality nor expert-rated SPS (coefficients not significant) and shows a small negative effect on ∆ expert confidence (-0.10, p < 0.10).” |

*Why EST10 is the main estimate:* Only estimate of this estimand.

### E11 — In Task1, General AI versus Human-only on Change in overall theory quality: LLM evaluations, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST11 | main | Table 1, col ∆LLM Avg Quality, row General AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | 0.100*** | 0.1 | regression_coefficient | scale points | 0.023 |  | 0.0 | [0.000] |  |  | p. 10 ✓ “General AI \| 1.705* \| 0.205*** \| 0.255*** \| 6.224*** \| -0.008 \| 0.100*** \| 0.331* \| -0.010 \|” | p. 12 ✓ “Regarding LLM evaluations, General AI modestly increases quality (∆ LLM quality (+0.10, p < 0.01), but not probability of success.” |

*Why EST11 is the main estimate:* Only estimate of this estimand.

### E12 — In Task1, Agentic AI versus Human-only on Change in overall theory quality: LLM evaluations, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST12 | main | Table 1, col ∆LLM Avg Quality, row Agentic AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | 0.037 | 0.037 | regression_coefficient | scale points | 0.023 |  | 0.107 | [0.107] |  |  | p. 10 ✓ “Agentic AI \| 3.280*** \| 0.229*** \| -0.033 \| -0.851 \| -0.101* \| 0.037 \| 0.494*** \| -0.049*** \|” | p. 12 ✓ “Agentic AI increases the quality assessed with LLM (∆ LLM SPS by +0.494 percentage points; p < 0.010) and slightly reduces LLM-assessed confidence in theory (∆ LLM confidence (-0.049, p < 0.01) without increasing LLM-assessed quality.” |

*Why EST12 is the main estimate:* Only estimate of this estimand.

### E13 — In Task1, General AI versus Human-only on Change in SPS: LLM evaluation, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST13 | main | Table 1, col ∆LLM Avg PS, row General AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | 0.331* | 0.331 | regression_coefficient | percentage points | 0.189 |  | 0.08 | [0.080] |  |  | p. 10 ✓ “General AI \| 1.705* \| 0.205*** \| 0.255*** \| 6.224*** \| -0.008 \| 0.100*** \| 0.331* \| -0.010 \|” | p. 12 ✓ “Regarding LLM evaluations, General AI modestly increases quality (∆ LLM quality (+0.10, p < 0.01), but not probability of success.” |

*Why EST13 is the main estimate:* Only estimate of this estimand.

### E14 — In Task1, Agentic AI versus Human-only on Change in SPS: LLM evaluation, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST14 | main | Table 1, col ∆LLM Avg PS, row Agentic AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | 0.494*** | 0.494 | regression_coefficient | percentage points | 0.191 |  | 0.01 | [0.010] |  |  | p. 10 ✓ “Agentic AI \| 3.280*** \| 0.229*** \| -0.033 \| -0.851 \| -0.101* \| 0.037 \| 0.494*** \| -0.049*** \|” | p. 12 ✓ “Agentic AI increases the quality assessed with LLM (∆ LLM SPS by +0.494 percentage points; p < 0.010) and slightly reduces LLM-assessed confidence in theory (∆ LLM confidence (-0.049, p < 0.01) without increasing LLM-assessed quality.” |

*Why EST14 is the main estimate:* Only estimate of this estimand.

### E15 — In Task1, General AI versus Human-only on Change in CIT: LLM evaluation, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST15 | main | Table 1, col ∆LLM Avg CIT, row General AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | -0.010 | -0.01 | regression_coefficient | scale points | 0.013 |  | 0.451 | [0.451] |  |  | p. 10 ✓ “General AI \| 1.705* \| 0.205*** \| 0.255*** \| 6.224*** \| -0.008 \| 0.100*** \| 0.331* \| -0.010 \|” |  |

*Why EST15 is the main estimate:* Only estimate of this estimand.

### E16 — In Task1, Agentic AI versus Human-only on Change in CIT: LLM evaluation, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST16 | main | Table 1, col ∆LLM Avg CIT, row Agentic AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | -0.049*** | -0.049 | regression_coefficient | scale points | 0.014 |  | 0.001 | [0.001] |  |  | p. 10 ✓ “Agentic AI \| 3.280*** \| 0.229*** \| -0.033 \| -0.851 \| -0.101* \| 0.037 \| 0.494*** \| -0.049*** \|” | p. 12 ✓ “Agentic AI increases the quality assessed with LLM (∆ LLM SPS by +0.494 percentage points; p < 0.010) and slightly reduces LLM-assessed confidence in theory (∆ LLM confidence (-0.049, p < 0.01) without increasing LLM-assessed quality.” |

*Why EST16 is the main estimate:* Only estimate of this estimand.

### E17 — In Task1, General AI versus Human-only on Change in Automation Bias, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST17 | main | Table 2, col All observations: ∆Automation Bias, row General AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | 0.371*** | 0.371 | regression_coefficient | scale points | 0.08 |  | 0.0 | [0.000] |  |  | p. 13 ✓ “General AI \| 0.371*** \| -0.344*** \| 0.587** \| -0.054 \| 0.330*** \| -0.401*** \| 0.319* \| -0.180 \| 0.416*** \| -0.395*** \|” | p. 12 ✓ “This lack of gains occurs despite participants in both treatment groups significantly increasing automation bias (General AI: +0.371, p < 0.01; Agentic AI: +0.183, p < 0.05) and General AI reducing algorithmic aversion (-0.344, p < 0.01).” |

*Why EST17 is the main estimate:* Only estimate of this estimand.

### E18 — In Task1, Agentic AI versus Human-only on Change in Automation Bias, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST18 | main | Table 2, col All observations: ∆Automation Bias, row Agentic AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | 0.183** | 0.183 | regression_coefficient | scale points | 0.085 |  | 0.031 | [0.031] |  |  | p. 13 ✓ “Agentic AI \| 0.183** \| -0.151 \| 0.105 \| 0.199 \| 0.163* \| -0.214** \| 0.116 \| -0.059 \| 0.222** \| -0.187* \|” | p. 12 ✓ “This lack of gains occurs despite participants in both treatment groups significantly increasing automation bias (General AI: +0.371, p < 0.01; Agentic AI: +0.183, p < 0.05) and General AI reducing algorithmic aversion (-0.344, p < 0.01).” |

*Why EST18 is the main estimate:* Only estimate of this estimand.

### E19 — In Task1, General AI versus Human-only on Change in Algo Aversion, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST19 | main | Table 2, col All observations: ∆Algo Aversion, row General AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | -0.344*** | -0.344 | regression_coefficient | scale points | 0.084 |  | 0.0 | [0.000] |  |  | p. 13 ✓ “General AI \| 0.371*** \| -0.344*** \| 0.587** \| -0.054 \| 0.330*** \| -0.401*** \| 0.319* \| -0.180 \| 0.416*** \| -0.395*** \|” | p. 12 ✓ “This lack of gains occurs despite participants in both treatment groups significantly increasing automation bias (General AI: +0.371, p < 0.01; Agentic AI: +0.183, p < 0.05) and General AI reducing algorithmic aversion (-0.344, p < 0.01).” |

*Why EST19 is the main estimate:* Only estimate of this estimand.

### E20 — In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for full sample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST20 | main | Table 2, col All observations: ∆Algo Aversion, row Agentic AI | OLS cross-sectional regression on first differences with full-sample balance controls |  |  |  |  |  |  | 976 | -0.151 | -0.151 | regression_coefficient | scale points | 0.093 |  | 0.103 | [0.103] |  |  | p. 13 ✓ “Agentic AI \| 0.183** \| -0.151 \| 0.105 \| 0.199 \| 0.163* \| -0.214** \| 0.116 \| -0.059 \| 0.222** \| -0.187* \|” | p. 14 ✓ “Participants exposed to agentic AI instead show smaller increases in automation bias (+0.183, p < 0.05) without significantly changing algorithmic aversion, suggesting that its theory-based approach may partially mitigate blind reliance.” |

*Why EST20 is the main estimate:* Only estimate of this estimand.

### E21 — In Task1, General AI versus Human-only on Change in Automation Bias, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST21 | main | Table 2, col PhD subsample: ∆Automation Bias, row General AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 113 | 0.587** | 0.587 | regression_coefficient | scale points | 0.28 |  | 0.038 | [0.038] |  |  | p. 13 ✓ “General AI \| 0.371*** \| -0.344*** \| 0.587** \| -0.054 \| 0.330*** \| -0.401*** \| 0.319* \| -0.180 \| 0.416*** \| -0.395*** \|” | p. 14 ✓ “Surprisingly, PhDs show no significant change in automation bias if assigned to the agentic AI condition, whereas those in the general AI group increase their automation bias (+0.587, p < 0.05).” |

*Why EST21 is the main estimate:* Only estimate of this estimand.

### E22 — In Task1, Agentic AI versus Human-only on Change in Automation Bias, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST22 | main | Table 2, col PhD subsample: ∆Automation Bias, row Agentic AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 113 | 0.105 | 0.105 | regression_coefficient | scale points | 0.264 |  | 0.691 | [0.691] |  |  | p. 13 ✓ “Agentic AI \| 0.183** \| -0.151 \| 0.105 \| 0.199 \| 0.163* \| -0.214** \| 0.116 \| -0.059 \| 0.222** \| -0.187* \|” | p. 14 ✓ “Surprisingly, PhDs show no significant change in automation bias if assigned to the agentic AI condition, whereas those in the general AI group increase their automation bias (+0.587, p < 0.05).” |

*Why EST22 is the main estimate:* Only estimate of this estimand.

### E23 — In Task1, General AI versus Human-only on Change in Algo Aversion, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST23 | main | Table 2, col PhD subsample: ∆Algo Aversion, row General AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 113 | -0.054 | -0.054 | regression_coefficient | scale points | 0.249 |  | 0.83 | [0.830] |  |  | p. 13 ✓ “General AI \| 0.371*** \| -0.344*** \| 0.587** \| -0.054 \| 0.330*** \| -0.401*** \| 0.319* \| -0.180 \| 0.416*** \| -0.395*** \|” |  |

*Why EST23 is the main estimate:* Only estimate of this estimand.

### E24 — In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST24 | main | Table 2, col PhD subsample: ∆Algo Aversion, row Agentic AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 113 | 0.199 | 0.199 | regression_coefficient | scale points | 0.273 |  | 0.467 | [0.467] |  |  | p. 13 ✓ “Agentic AI \| 0.183** \| -0.151 \| 0.105 \| 0.199 \| 0.163* \| -0.214** \| 0.116 \| -0.059 \| 0.222** \| -0.187* \|” |  |

*Why EST24 is the main estimate:* Only estimate of this estimand.

### E25 — In Task1, General AI versus Human-only on Change in Automation Bias, for Non-PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST25 | main | Table 2, col Non-PhD subsample: ∆Automation Bias, row General AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 863 | 0.330*** | 0.33 | regression_coefficient | scale points | 0.082 |  | 0.0 | [0.000] |  |  | p. 13 ✓ “General AI \| 0.371*** \| -0.344*** \| 0.587** \| -0.054 \| 0.330*** \| -0.401*** \| 0.319* \| -0.180 \| 0.416*** \| -0.395*** \|” |  |

*Why EST25 is the main estimate:* Only estimate of this estimand.

### E26 — In Task1, Agentic AI versus Human-only on Change in Automation Bias, for Non-PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST26 | main | Table 2, col Non-PhD subsample: ∆Automation Bias, row Agentic AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 863 | 0.163* | 0.163 | regression_coefficient | scale points | 0.09 |  | 0.071 | [0.071] |  |  | p. 13 ✓ “Agentic AI \| 0.183** \| -0.151 \| 0.105 \| 0.199 \| 0.163* \| -0.214** \| 0.116 \| -0.059 \| 0.222** \| -0.187* \|” |  |

*Why EST26 is the main estimate:* Only estimate of this estimand.

### E27 — In Task1, General AI versus Human-only on Change in Algo Aversion, for Non-PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST27 | main | Table 2, col Non-PhD subsample: ∆Algo Aversion, row General AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 863 | -0.401*** | -0.401 | regression_coefficient | scale points | 0.089 |  | 0.0 | [0.000] |  |  | p. 13 ✓ “General AI \| 0.371*** \| -0.344*** \| 0.587** \| -0.054 \| 0.330*** \| -0.401*** \| 0.319* \| -0.180 \| 0.416*** \| -0.395*** \|” |  |

*Why EST27 is the main estimate:* Only estimate of this estimand.

### E28 — In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for Non-PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST28 | main | Table 2, col Non-PhD subsample: ∆Algo Aversion, row Agentic AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 863 | -0.214** | -0.214 | regression_coefficient | scale points | 0.1 |  | 0.033 | [0.033] |  |  | p. 13 ✓ “Agentic AI \| 0.183** \| -0.151 \| 0.105 \| 0.199 \| 0.163* \| -0.214** \| 0.116 \| -0.059 \| 0.222** \| -0.187* \|” |  |

*Why EST28 is the main estimate:* Only estimate of this estimand.

### E29 — In Task1, General AI versus Human-only on Change in Automation Bias, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST29 | main | Table 2, col High Mng Exp (≥10 years): ∆Automation Bias, row General AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 184 | 0.319* | 0.319 | regression_coefficient | scale points | 0.184 |  | 0.085 | [0.085] |  |  | p. 13 ✓ “General AI \| 0.371*** \| -0.344*** \| 0.587** \| -0.054 \| 0.330*** \| -0.401*** \| 0.319* \| -0.180 \| 0.416*** \| -0.395*** \|” |  |

*Why EST29 is the main estimate:* Only estimate of this estimand.

### E30 — In Task1, Agentic AI versus Human-only on Change in Automation Bias, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST30 | main | Table 2, col High Mng Exp (≥10 years): ∆Automation Bias, row Agentic AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 184 | 0.116 | 0.116 | regression_coefficient | scale points | 0.204 |  | 0.573 | [0.573] |  |  | p. 13 ✓ “Agentic AI \| 0.183** \| -0.151 \| 0.105 \| 0.199 \| 0.163* \| -0.214** \| 0.116 \| -0.059 \| 0.222** \| -0.187* \|” | p. 14 ✓ “Agentic AI shows an association with quality improvements for experienced managers (∆ expert quality +0.421, p < 0.05) without increased self-reported automation bias (+0.116, p = 0.573).” |

*Why EST30 is the main estimate:* Only estimate of this estimand.

### E31 — In Task1, General AI versus Human-only on Change in Algo Aversion, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST31 | main | Table 2, col High Mng Exp (≥10 years): ∆Algo Aversion, row General AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 184 | -0.180 | -0.18 | regression_coefficient | scale points | 0.199 |  | 0.368 | [0.368] |  |  | p. 13 ✓ “General AI \| 0.371*** \| -0.344*** \| 0.587** \| -0.054 \| 0.330*** \| -0.401*** \| 0.319* \| -0.180 \| 0.416*** \| -0.395*** \|” |  |

*Why EST31 is the main estimate:* Only estimate of this estimand.

### E32 — In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST32 | main | Table 2, col High Mng Exp (≥10 years): ∆Algo Aversion, row Agentic AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 184 | -0.059 | -0.059 | regression_coefficient | scale points | 0.213 |  | 0.782 | [0.782] |  |  | p. 13 ✓ “Agentic AI \| 0.183** \| -0.151 \| 0.105 \| 0.199 \| 0.163* \| -0.214** \| 0.116 \| -0.059 \| 0.222** \| -0.187* \|” |  |

*Why EST32 is the main estimate:* Only estimate of this estimand.

### E33 — In Task1, General AI versus Human-only on Change in Automation Bias, for Low Mng Exp (< 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST33 | main | Table 2, col Low Mng Exp (<10 years): ∆Automation Bias, row General AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 792 | 0.416*** | 0.416 | regression_coefficient | scale points | 0.09 |  | 0.0 | [0.000] |  |  | p. 13 ✓ “General AI \| 0.371*** \| -0.344*** \| 0.587** \| -0.054 \| 0.330*** \| -0.401*** \| 0.319* \| -0.180 \| 0.416*** \| -0.395*** \|” | p. 15 ✓ “Less experienced managers showed the strongest increases in automation bias (General AI: +0.416, p < 0.001; Agentic AI: +0.222, p < 0.05) with mixed performance, suggesting overreliance without critical evaluation.” |

*Why EST33 is the main estimate:* Only estimate of this estimand.

### E34 — In Task1, Agentic AI versus Human-only on Change in Automation Bias, for Low Mng Exp (< 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST34 | main | Table 2, col Low Mng Exp (<10 years): ∆Automation Bias, row Agentic AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 792 | 0.222** | 0.222 | regression_coefficient | scale points | 0.094 |  | 0.018 | [0.018] |  |  | p. 13 ✓ “Agentic AI \| 0.183** \| -0.151 \| 0.105 \| 0.199 \| 0.163* \| -0.214** \| 0.116 \| -0.059 \| 0.222** \| -0.187* \|” | p. 15 ✓ “Less experienced managers showed the strongest increases in automation bias (General AI: +0.416, p < 0.001; Agentic AI: +0.222, p < 0.05) with mixed performance, suggesting overreliance without critical evaluation.” |

*Why EST34 is the main estimate:* Only estimate of this estimand.

### E35 — In Task1, General AI versus Human-only on Change in Algo Aversion, for Low Mng Exp (< 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST35 | main | Table 2, col Low Mng Exp (<10 years): ∆Algo Aversion, row General AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 792 | -0.395*** | -0.395 | regression_coefficient | scale points | 0.094 |  | 0.0 | [0.000] |  |  | p. 13 ✓ “General AI \| 0.371*** \| -0.344*** \| 0.587** \| -0.054 \| 0.330*** \| -0.401*** \| 0.319* \| -0.180 \| 0.416*** \| -0.395*** \|” |  |

*Why EST35 is the main estimate:* Only estimate of this estimand.

### E36 — In Task1, Agentic AI versus Human-only on Change in Algo Aversion, for Low Mng Exp (< 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST36 | main | Table 2, col Low Mng Exp (<10 years): ∆Algo Aversion, row Agentic AI | OLS cross-sectional regression on first differences with respective balance table controls |  |  |  |  |  |  | 792 | -0.187* | -0.187 | regression_coefficient | scale points | 0.1 |  | 0.062 | [0.062] |  |  | p. 13 ✓ “Agentic AI \| 0.183** \| -0.151 \| 0.105 \| 0.199 \| 0.163* \| -0.214** \| 0.116 \| -0.059 \| 0.222** \| -0.187* \|” |  |

*Why EST36 is the main estimate:* Only estimate of this estimand.

### E37 — In Task1, General AI versus Human-only on Change in subjective probability of success (ΔSPS), for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST37 | main | Table 3, col ∆SPS, row General AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 4.713** | 4.713 | regression_coefficient | percentage points | 2.218 |  | 0.036 | [0.036] |  |  | p. 14 ✓ “General AI \| 4.713** \| 0.115 \| 0.547* \| 15.882** \| 0.318* \| 0.186** \| 0.139 \| 0.025 \|” | p. 14 ✓ “General AI increases ∆ SPS by +4.71 percentage points (p < 0.05).” |

*Why EST37 is the main estimate:* Only estimate of this estimand.

### E38 — In Task1, Agentic AI versus Human-only on Change in subjective probability of success (ΔSPS), for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST38 | main | Table 3, col ∆SPS, row Agentic AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 8.422*** | 8.422 | regression_coefficient | percentage points | 2.326 |  | 0.0 | [0.000] |  |  | p. 14 ✓ “Agentic AI \| 8.422*** \| -0.064 \| 0.164 \| 4.983 \| -0.003 \| 0.078 \| 0.314 \| -0.019 \|” | p. 14 ✓ “Agentic AI produces a large behavioral effect (∆ SPS +8.42 percentage points, p < 0.01) without the corresponding quality improvements.” |

*Why EST38 is the main estimate:* Only estimate of this estimand.

### E39 — In Task1, General AI versus Human-only on Change in confidence in theory (ΔCIT), for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST39 | main | Table 3, col ∆CIT, row General AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 0.115 | 0.115 | regression_coefficient | scale points | 0.173 |  | 0.508 | [0.508] |  |  | p. 14 ✓ “General AI \| 4.713** \| 0.115 \| 0.547* \| 15.882** \| 0.318* \| 0.186** \| 0.139 \| 0.025 \|” |  |

*Why EST39 is the main estimate:* Only estimate of this estimand.

### E40 — In Task1, Agentic AI versus Human-only on Change in confidence in theory (ΔCIT), for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST40 | main | Table 3, col ∆CIT, row Agentic AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | -0.064 | -0.064 | regression_coefficient | scale points | 0.203 |  | 0.754 | [0.754] |  |  | p. 14 ✓ “Agentic AI \| 8.422*** \| -0.064 \| 0.164 \| 4.983 \| -0.003 \| 0.078 \| 0.314 \| -0.019 \|” |  |

*Why EST40 is the main estimate:* Only estimate of this estimand.

### E41 — In Task1, General AI versus Human-only on Change in overall theory quality: human expert evaluations, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST41 | main | Table 3, col ∆Expert Quality, row General AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 0.547* | 0.547 | regression_coefficient | scale points | 0.329 |  | 0.099 | [0.099] |  |  | p. 14 ✓ “General AI \| 4.713** \| 0.115 \| 0.547* \| 15.882** \| 0.318* \| 0.186** \| 0.139 \| 0.025 \|” | p. 14 ✓ “In addition, its effect on quality and probability of success (externally assessed) improves significantly compared with full-sample estimates (∆ expert quality +0.55, p < 0.10; ∆ expert SPS +15.9 percentage points, p < 0.05; and a marginal increase in ∆ expert confidence, +0.32, p < 0.10).” |

*Why EST41 is the main estimate:* Only estimate of this estimand.

### E42 — In Task1, Agentic AI versus Human-only on Change in overall theory quality: human expert evaluations, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST42 | main | Table 3, col ∆Expert Quality, row Agentic AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 0.164 | 0.164 | regression_coefficient | scale points | 0.241 |  | 0.498 | [0.498] |  |  | p. 14 ✓ “Agentic AI \| 8.422*** \| -0.064 \| 0.164 \| 4.983 \| -0.003 \| 0.078 \| 0.314 \| -0.019 \|” | p. 14 ✓ “Agentic AI produces a large behavioral effect (∆ SPS +8.42 percentage points, p < 0.01) without the corresponding quality improvements.” |

*Why EST42 is the main estimate:* Only estimate of this estimand.

### E43 — In Task1, General AI versus Human-only on Change in SPS: human evaluation, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST43 | main | Table 3, col ∆Expert PS, row General AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 15.882** | 15.882 | regression_coefficient | percentage points | 7.368 |  | 0.033 | [0.033] |  |  | p. 14 ✓ “General AI \| 4.713** \| 0.115 \| 0.547* \| 15.882** \| 0.318* \| 0.186** \| 0.139 \| 0.025 \|” | p. 14 ✓ “In addition, its effect on quality and probability of success (externally assessed) improves significantly compared with full-sample estimates (∆ expert quality +0.55, p < 0.10; ∆ expert SPS +15.9 percentage points, p < 0.05; and a marginal increase in ∆ expert confidence, +0.32, p < 0.10).” |

*Why EST43 is the main estimate:* Only estimate of this estimand.

### E44 — In Task1, Agentic AI versus Human-only on Change in SPS: human evaluation, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST44 | main | Table 3, col ∆Expert PS, row Agentic AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 4.983 | 4.983 | regression_coefficient | percentage points | 5.663 |  | 0.381 | [0.381] |  |  | p. 14 ✓ “Agentic AI \| 8.422*** \| -0.064 \| 0.164 \| 4.983 \| -0.003 \| 0.078 \| 0.314 \| -0.019 \|” |  |

*Why EST44 is the main estimate:* Only estimate of this estimand.

### E45 — In Task1, General AI versus Human-only on Change in CIT: human evaluation, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST45 | main | Table 3, col ∆Expert CIT, row General AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 0.318* | 0.318 | regression_coefficient | scale points | 0.189 |  | 0.095 | [0.095] |  |  | p. 14 ✓ “General AI \| 4.713** \| 0.115 \| 0.547* \| 15.882** \| 0.318* \| 0.186** \| 0.139 \| 0.025 \|” | p. 14 ✓ “In addition, its effect on quality and probability of success (externally assessed) improves significantly compared with full-sample estimates (∆ expert quality +0.55, p < 0.10; ∆ expert SPS +15.9 percentage points, p < 0.05; and a marginal increase in ∆ expert confidence, +0.32, p < 0.10).” |

*Why EST45 is the main estimate:* Only estimate of this estimand.

### E46 — In Task1, Agentic AI versus Human-only on Change in CIT: human evaluation, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST46 | main | Table 3, col ∆Expert CIT, row Agentic AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | -0.003 | -0.003 | regression_coefficient | scale points | 0.224 |  | 0.988 | [0.988] |  |  | p. 14 ✓ “Agentic AI \| 8.422*** \| -0.064 \| 0.164 \| 4.983 \| -0.003 \| 0.078 \| 0.314 \| -0.019 \|” |  |

*Why EST46 is the main estimate:* Only estimate of this estimand.

### E47 — In Task1, General AI versus Human-only on Change in overall theory quality: LLM evaluations, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST47 | main | Table 3, col ∆LLM Avg Quality, row General AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 0.186** | 0.186 | regression_coefficient | scale points | 0.082 |  | 0.024 | [0.024] |  |  | p. 14 ✓ “General AI \| 4.713** \| 0.115 \| 0.547* \| 15.882** \| 0.318* \| 0.186** \| 0.139 \| 0.025 \|” |  |

*Why EST47 is the main estimate:* Only estimate of this estimand.

### E48 — In Task1, Agentic AI versus Human-only on Change in overall theory quality: LLM evaluations, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST48 | main | Table 3, col ∆LLM Avg Quality, row Agentic AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 0.078 | 0.078 | regression_coefficient | scale points | 0.067 |  | 0.243 | [0.243] |  |  | p. 14 ✓ “Agentic AI \| 8.422*** \| -0.064 \| 0.164 \| 4.983 \| -0.003 \| 0.078 \| 0.314 \| -0.019 \|” |  |

*Why EST48 is the main estimate:* Only estimate of this estimand.

### E49 — In Task1, General AI versus Human-only on Change in SPS: LLM evaluation, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST49 | main | Table 3, col ∆LLM Avg PS, row General AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 0.139 | 0.139 | regression_coefficient | percentage points | 0.605 |  | 0.819 | [0.819] |  |  | p. 14 ✓ “General AI \| 4.713** \| 0.115 \| 0.547* \| 15.882** \| 0.318* \| 0.186** \| 0.139 \| 0.025 \|” |  |

*Why EST49 is the main estimate:* Only estimate of this estimand.

### E50 — In Task1, Agentic AI versus Human-only on Change in SPS: LLM evaluation, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST50 | main | Table 3, col ∆LLM Avg PS, row Agentic AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 0.314 | 0.314 | regression_coefficient | percentage points | 0.548 |  | 0.568 | [0.568] |  |  | p. 14 ✓ “Agentic AI \| 8.422*** \| -0.064 \| 0.164 \| 4.983 \| -0.003 \| 0.078 \| 0.314 \| -0.019 \|” |  |

*Why EST50 is the main estimate:* Only estimate of this estimand.

### E51 — In Task1, General AI versus Human-only on Change in CIT: LLM evaluation, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST51 | main | Table 3, col ∆LLM Avg CIT, row General AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | 0.025 | 0.025 | regression_coefficient | scale points | 0.039 |  | 0.527 | [0.527] |  |  | p. 14 ✓ “General AI \| 4.713** \| 0.115 \| 0.547* \| 15.882** \| 0.318* \| 0.186** \| 0.139 \| 0.025 \|” |  |

*Why EST51 is the main estimate:* Only estimate of this estimand.

### E52 — In Task1, Agentic AI versus Human-only on Change in CIT: LLM evaluation, for PhD subsample, at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST52 | main | Table 3, col ∆LLM Avg CIT, row Agentic AI | OLS cross-sectional regression on first differences with controls per PhD balance table |  |  |  |  |  |  | 113 | -0.019 | -0.019 | regression_coefficient | scale points | 0.045 |  | 0.671 | [0.671] |  |  | p. 14 ✓ “Agentic AI \| 8.422*** \| -0.064 \| 0.164 \| 4.983 \| -0.003 \| 0.078 \| 0.314 \| -0.019 \|” |  |

*Why EST52 is the main estimate:* Only estimate of this estimand.

### E53 — In Task1, General AI versus Human-only on Change in subjective probability of success (ΔSPS), for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST53 | main | Table 4, col ∆SPS, row General AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 0.774 | 0.774 | regression_coefficient | percentage points | 1.773 |  | 0.663 | [0.663] |  |  | p. 15 ✓ “General AI \| 0.774 \| 0.229* \| 0.203 \| 6.247 \| 0.020 \| 0.039 \| -0.230 \| -0.006 \|” |  |

*Why EST53 is the main estimate:* Only estimate of this estimand.

### E54 — In Task1, Agentic AI versus Human-only on Change in subjective probability of success (ΔSPS), for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST54 | main | Table 4, col ∆SPS, row Agentic AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 3.982* | 3.982 | regression_coefficient | percentage points | 2.158 |  | 0.067 | [0.067] |  |  | p. 15 ✓ “Agentic AI \| 3.982* \| 0.385** \| 0.421** \| 5.174 \| -0.184 \| 0.112** \| 0.634 \| -0.054 \|” | p. 14 ✓ “Experienced managers also show positive changes in subjective assessments (∆ SPS +3.982 percentage points, p < 0.10; ∆ CIT +0.385, p < 0.05) and LLM-assessed quality (∆ LLM quality +0.112, p < 0.05).” |

*Why EST54 is the main estimate:* Only estimate of this estimand.

### E55 — In Task1, General AI versus Human-only on Change in confidence in theory (ΔCIT), for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST55 | main | Table 4, col ∆CIT, row General AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 0.229* | 0.229 | regression_coefficient | scale points | 0.137 |  | 0.097 | [0.097] |  |  | p. 15 ✓ “General AI \| 0.774 \| 0.229* \| 0.203 \| 6.247 \| 0.020 \| 0.039 \| -0.230 \| -0.006 \|” | p. 14 ✓ “General AI produces smaller effects for this group (∆ CIT +0.230, p < 0.10) without significant quality gains assessed by experts.” |

*Why EST55 is the main estimate:* Only estimate of this estimand.

### E56 — In Task1, Agentic AI versus Human-only on Change in confidence in theory (ΔCIT), for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST56 | main | Table 4, col ∆CIT, row Agentic AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 0.385** | 0.385 | regression_coefficient | scale points | 0.152 |  | 0.012 | [0.012] |  |  | p. 15 ✓ “Agentic AI \| 3.982* \| 0.385** \| 0.421** \| 5.174 \| -0.184 \| 0.112** \| 0.634 \| -0.054 \|” | p. 14 ✓ “Experienced managers also show positive changes in subjective assessments (∆ SPS +3.982 percentage points, p < 0.10; ∆ CIT +0.385, p < 0.05) and LLM-assessed quality (∆ LLM quality +0.112, p < 0.05).” |

*Why EST56 is the main estimate:* Only estimate of this estimand.

### E57 — In Task1, General AI versus Human-only on Change in overall theory quality: human expert evaluations, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST57 | main | Table 4, col ∆Expert Quality, row General AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 0.203 | 0.203 | regression_coefficient | scale points | 0.218 |  | 0.353 | [0.353] |  |  | p. 15 ✓ “General AI \| 0.774 \| 0.229* \| 0.203 \| 6.247 \| 0.020 \| 0.039 \| -0.230 \| -0.006 \|” | p. 14 ✓ “General AI produces smaller effects for this group (∆ CIT +0.230, p < 0.10) without significant quality gains assessed by experts.” |

*Why EST57 is the main estimate:* Only estimate of this estimand.

### E58 — In Task1, Agentic AI versus Human-only on Change in overall theory quality: human expert evaluations, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST58 | main | Table 4, col ∆Expert Quality, row Agentic AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 0.421** | 0.421 | regression_coefficient | scale points | 0.21 |  | 0.046 | [0.046] |  |  | p. 15 ✓ “Agentic AI \| 3.982* \| 0.385** \| 0.421** \| 5.174 \| -0.184 \| 0.112** \| 0.634 \| -0.054 \|” | p. 14 ✓ “Agentic AI shows an association with quality improvements for experienced managers (∆ expert quality +0.421, p < 0.05) without increased self-reported automation bias (+0.116, p = 0.573).” |

*Why EST58 is the main estimate:* Only estimate of this estimand.

### E59 — In Task1, General AI versus Human-only on Change in SPS: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST59 | main | Table 4, col ∆Expert PS, row General AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 6.247 | 6.247 | regression_coefficient | percentage points | 4.806 |  | 0.195 | [0.195] |  |  | p. 15 ✓ “General AI \| 0.774 \| 0.229* \| 0.203 \| 6.247 \| 0.020 \| 0.039 \| -0.230 \| -0.006 \|” |  |

*Why EST59 is the main estimate:* Only estimate of this estimand.

### E60 — In Task1, Agentic AI versus Human-only on Change in SPS: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST60 | main | Table 4, col ∆Expert PS, row Agentic AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 5.174 | 5.174 | regression_coefficient | percentage points | 4.053 |  | 0.203 | [0.203] |  |  | p. 15 ✓ “Agentic AI \| 3.982* \| 0.385** \| 0.421** \| 5.174 \| -0.184 \| 0.112** \| 0.634 \| -0.054 \|” |  |

*Why EST60 is the main estimate:* Only estimate of this estimand.

### E61 — In Task1, General AI versus Human-only on Change in CIT: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST61 | main | Table 4, col ∆Expert CIT, row General AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 0.020 | 0.02 | regression_coefficient | scale points | 0.147 |  | 0.891 | [0.891] |  |  | p. 15 ✓ “General AI \| 0.774 \| 0.229* \| 0.203 \| 6.247 \| 0.020 \| 0.039 \| -0.230 \| -0.006 \|” |  |

*Why EST61 is the main estimate:* Only estimate of this estimand.

### E62 — In Task1, Agentic AI versus Human-only on Change in CIT: human evaluation, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST62 | main | Table 4, col ∆Expert CIT, row Agentic AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | -0.184 | -0.184 | regression_coefficient | scale points | 0.15 |  | 0.223 | [0.223] |  |  | p. 15 ✓ “Agentic AI \| 3.982* \| 0.385** \| 0.421** \| 5.174 \| -0.184 \| 0.112** \| 0.634 \| -0.054 \|” |  |

*Why EST62 is the main estimate:* Only estimate of this estimand.

### E63 — In Task1, General AI versus Human-only on Change in overall theory quality: LLM evaluations, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST63 | main | Table 4, col ∆LLM Avg Quality, row General AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 0.039 | 0.039 | regression_coefficient | scale points | 0.059 |  | 0.506 | [0.506] |  |  | p. 15 ✓ “General AI \| 0.774 \| 0.229* \| 0.203 \| 6.247 \| 0.020 \| 0.039 \| -0.230 \| -0.006 \|” |  |

*Why EST63 is the main estimate:* Only estimate of this estimand.

### E64 — In Task1, Agentic AI versus Human-only on Change in overall theory quality: LLM evaluations, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST64 | main | Table 4, col ∆LLM Avg Quality, row Agentic AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 0.112** | 0.112 | regression_coefficient | scale points | 0.051 |  | 0.029 | [0.029] |  |  | p. 15 ✓ “Agentic AI \| 3.982* \| 0.385** \| 0.421** \| 5.174 \| -0.184 \| 0.112** \| 0.634 \| -0.054 \|” | p. 14 ✓ “Experienced managers also show positive changes in subjective assessments (∆ SPS +3.982 percentage points, p < 0.10; ∆ CIT +0.385, p < 0.05) and LLM-assessed quality (∆ LLM quality +0.112, p < 0.05).” |

*Why EST64 is the main estimate:* Only estimate of this estimand.

### E65 — In Task1, General AI versus Human-only on Change in SPS: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST65 | main | Table 4, col ∆LLM Avg PS, row General AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | -0.230 | -0.23 | regression_coefficient | percentage points | 0.452 |  | 0.611 | [0.611] |  |  | p. 15 ✓ “General AI \| 0.774 \| 0.229* \| 0.203 \| 6.247 \| 0.020 \| 0.039 \| -0.230 \| -0.006 \|” |  |

*Why EST65 is the main estimate:* Only estimate of this estimand.

### E66 — In Task1, Agentic AI versus Human-only on Change in SPS: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST66 | main | Table 4, col ∆LLM Avg PS, row Agentic AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | 0.634 | 0.634 | regression_coefficient | percentage points | 0.48 |  | 0.188 | [0.188] |  |  | p. 15 ✓ “Agentic AI \| 3.982* \| 0.385** \| 0.421** \| 5.174 \| -0.184 \| 0.112** \| 0.634 \| -0.054 \|” |  |

*Why EST66 is the main estimate:* Only estimate of this estimand.

### E67 — In Task1, General AI versus Human-only on Change in CIT: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST67 | main | Table 4, col ∆LLM Avg CIT, row General AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | -0.006 | -0.006 | regression_coefficient | scale points | 0.034 |  | 0.852 | [0.852] |  |  | p. 15 ✓ “General AI \| 0.774 \| 0.229* \| 0.203 \| 6.247 \| 0.020 \| 0.039 \| -0.230 \| -0.006 \|” |  |

*Why EST67 is the main estimate:* Only estimate of this estimand.

### E68 — In Task1, Agentic AI versus Human-only on Change in CIT: LLM evaluation, for High Mng Exp (>= 10 years), at post-intervention change

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST68 | main | Table 4, col ∆LLM Avg CIT, row Agentic AI | OLS cross-sectional regression on first differences with controls per High-MngExp balance table |  |  |  |  |  |  | 184 | -0.054 | -0.054 | regression_coefficient | scale points | 0.038 |  | 0.157 | [0.157] |  |  | p. 15 ✓ “Agentic AI \| 3.982* \| 0.385** \| 0.421** \| 5.174 \| -0.184 \| 0.112** \| 0.634 \| -0.054 \|” |  |

*Why EST68 is the main estimate:* Only estimate of this estimand.

### E69 — In Task1, Agentic AI versus General AI on Task delegation (autopilot behavior), for PhD subsample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST69 | main | text | Subgroup comparison of per-arm percentages stated in text |  | 22 |  |  | 34 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 15 ✓ “Highly educated participants (PhDs) under the Agentic AI condition showed elevated autopilot behavior (34% versus 22%) and reduced copilot behavior (36% versus 41%)—delegating the strategy task to AI without iteration.” |  |

*Why EST69 is the main estimate:* Only estimate of this estimand.

### E70 — In Task1, Agentic AI versus General AI on Copilot behavior, for PhD subsample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST70 | main | text | Subgroup comparison of per-arm percentages stated in text |  | 41 |  |  | 36 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 15 ✓ “Highly educated participants (PhDs) under the Agentic AI condition showed elevated autopilot behavior (34% versus 22%) and reduced copilot behavior (36% versus 41%)—delegating the strategy task to AI without iteration.” |  |

*Why EST70 is the main estimate:* Only estimate of this estimand.

### E71 — In Task1, Agentic AI versus General AI on Copilot behavior, for High Mng Exp (>= 10 years)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST71 | main | text | Subgroup comparison of per-arm percentages stated in text |  | 26 |  |  | 36 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 15 ✓ “Experienced managers showed the opposite: elevated copilot behavior in Agentic AI (36% versus 26%).” |  |

*Why EST71 is the main estimate:* Only estimate of this estimand.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 9 ✓) |
| identification_strategy | "random_assignment" (p. 9 ✓) |
| experimental_design | "across_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 9 ✓) |
| period_start_year | 2024 (p. 9 ✓) |
| period_start_month | 12 |
| period_end_year | 2024 (p. 9 ✓) |
| period_end_month | 12 |
| sample_size | 976 (p. 9 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Food waste strategy challenge" |
| task_label | "ideation" (p. 9 ✓) |
| soc_major_group | "11" (p. 9 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-only" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "managers on Prolific" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States", "United Kingdom"] (p. 9 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Participants independently reviewed their work without any assistance." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "General AI" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "managers on Prolific" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States", "United Kingdom"] (p. 9 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Standard GPT-4o accessed via a standard chat interface without specialized prompting or routing logic." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Agentic AI" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "managers on Prolific" (p. 9 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States", "United Kingdom"] (p. 9 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Three-assistant agentic AI system (orchestrator routing, theory brainstormer, and theory coach)." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | true (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 108 result row(s) (37 reference-arm rows, 108 marked main). Quotes found: 231/231.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Change in subjective probability of success (ΔSPS) | full sample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 1, col ∆SPS, row General AI |
| T1 | T1 | C | Change in subjective probability of success (ΔSPS) | full sample | post-intervention change | main | ✓ |  |  |  | 1.705* | 0.896 | 0.057 | Table 1, col ∆SPS, row General AI |
| T1 | T2 | C | Change in subjective probability of success (ΔSPS) | full sample | post-intervention change | main | ✓ |  |  |  | 3.280*** | 0.922 | 0.0 | Table 1, col ∆SPS, row Agentic AI |
| T1 | C |  | Change in confidence in theory (ΔCIT) | full sample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 1, col ∆CIT, row General AI |
| T1 | T1 | C | Change in confidence in theory (ΔCIT) | full sample | post-intervention change | main | ✓ |  |  |  | 0.205*** | 0.064 | 0.001 | Table 1, col ∆CIT, row General AI |
| T1 | T2 | C | Change in confidence in theory (ΔCIT) | full sample | post-intervention change | main | ✓ |  |  |  | 0.229*** | 0.063 | 0.0 | Table 1, col ∆CIT, row Agentic AI |
| T1 | C |  | Change in overall theory quality: human expert evaluations | full sample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 1, col ∆Expert Quality, row General AI |
| T1 | T1 | C | Change in overall theory quality: human expert evaluations | full sample | post-intervention change | main | ✓ |  |  |  | 0.255*** | 0.092 | 0.006 | Table 1, col ∆Expert Quality, row General AI |
| T1 | T2 | C | Change in overall theory quality: human expert evaluations | full sample | post-intervention change | main | ✓ |  |  |  | -0.033 | 0.085 | 0.699 | Table 1, col ∆Expert Quality, row Agentic AI |
| T1 | C |  | Change in SPS: human evaluation | full sample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 1, col ∆Expert PS, row General AI |
| T1 | T1 | C | Change in SPS: human evaluation | full sample | post-intervention change | main | ✓ |  |  |  | 6.224*** | 2.016 | 0.002 | Table 1, col ∆Expert PS, row General AI |
| T1 | T2 | C | Change in SPS: human evaluation | full sample | post-intervention change | main | ✓ |  |  |  | -0.851 | 1.799 | 0.636 | Table 1, col ∆Expert PS, row Agentic AI |
| T1 | C |  | Change in CIT: human evaluation | full sample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 1, col ∆Expert CIT, row General AI |
| T1 | T1 | C | Change in CIT: human evaluation | full sample | post-intervention change | main | ✓ |  |  |  | -0.008 | 0.062 | 0.903 | Table 1, col ∆Expert CIT, row General AI |
| T1 | T2 | C | Change in CIT: human evaluation | full sample | post-intervention change | main | ✓ |  |  |  | -0.101* | 0.061 | 0.098 | Table 1, col ∆Expert CIT, row Agentic AI |
| T1 | C |  | Change in overall theory quality: LLM evaluations | full sample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 1, col ∆LLM Avg Quality, row General AI |
| T1 | T1 | C | Change in overall theory quality: LLM evaluations | full sample | post-intervention change | main | ✓ |  |  |  | 0.100*** | 0.023 | 0.0 | Table 1, col ∆LLM Avg Quality, row General AI |
| T1 | T2 | C | Change in overall theory quality: LLM evaluations | full sample | post-intervention change | main | ✓ |  |  |  | 0.037 | 0.023 | 0.107 | Table 1, col ∆LLM Avg Quality, row Agentic AI |
| T1 | C |  | Change in SPS: LLM evaluation | full sample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 1, col ∆LLM Avg PS, row General AI |
| T1 | T1 | C | Change in SPS: LLM evaluation | full sample | post-intervention change | main | ✓ |  |  |  | 0.331* | 0.189 | 0.08 | Table 1, col ∆LLM Avg PS, row General AI |
| T1 | T2 | C | Change in SPS: LLM evaluation | full sample | post-intervention change | main | ✓ |  |  |  | 0.494*** | 0.191 | 0.01 | Table 1, col ∆LLM Avg PS, row Agentic AI |
| T1 | C |  | Change in CIT: LLM evaluation | full sample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 1, col ∆LLM Avg CIT, row General AI |
| T1 | T1 | C | Change in CIT: LLM evaluation | full sample | post-intervention change | main | ✓ |  |  |  | -0.010 | 0.013 | 0.451 | Table 1, col ∆LLM Avg CIT, row General AI |
| T1 | T2 | C | Change in CIT: LLM evaluation | full sample | post-intervention change | main | ✓ |  |  |  | -0.049*** | 0.014 | 0.001 | Table 1, col ∆LLM Avg CIT, row Agentic AI |
| T1 | C |  | Change in Automation Bias | full sample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 2, col All observations: ∆Automation Bias, row General AI |
| T1 | T1 | C | Change in Automation Bias | full sample | post-intervention change | main | ✓ |  |  |  | 0.371*** | 0.08 | 0.0 | Table 2, col All observations: ∆Automation Bias, row General AI |
| T1 | T2 | C | Change in Automation Bias | full sample | post-intervention change | main | ✓ |  |  |  | 0.183** | 0.085 | 0.031 | Table 2, col All observations: ∆Automation Bias, row Agentic AI |
| T1 | C |  | Change in Algo Aversion | full sample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 2, col All observations: ∆Algo Aversion, row General AI |
| T1 | T1 | C | Change in Algo Aversion | full sample | post-intervention change | main | ✓ |  |  |  | -0.344*** | 0.084 | 0.0 | Table 2, col All observations: ∆Algo Aversion, row General AI |
| T1 | T2 | C | Change in Algo Aversion | full sample | post-intervention change | main | ✓ |  |  |  | -0.151 | 0.093 | 0.103 | Table 2, col All observations: ∆Algo Aversion, row Agentic AI |
| T1 | C |  | Change in Automation Bias | PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 2, col PhD subsample: ∆Automation Bias, row General AI |
| T1 | T1 | C | Change in Automation Bias | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.587** | 0.28 | 0.038 | Table 2, col PhD subsample: ∆Automation Bias, row General AI |
| T1 | T2 | C | Change in Automation Bias | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.105 | 0.264 | 0.691 | Table 2, col PhD subsample: ∆Automation Bias, row Agentic AI |
| T1 | C |  | Change in Algo Aversion | PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 2, col PhD subsample: ∆Algo Aversion, row General AI |
| T1 | T1 | C | Change in Algo Aversion | PhD subsample | post-intervention change | main | ✓ |  |  |  | -0.054 | 0.249 | 0.83 | Table 2, col PhD subsample: ∆Algo Aversion, row General AI |
| T1 | T2 | C | Change in Algo Aversion | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.199 | 0.273 | 0.467 | Table 2, col PhD subsample: ∆Algo Aversion, row Agentic AI |
| T1 | C |  | Change in Automation Bias | Non-PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 2, col Non-PhD subsample: ∆Automation Bias, row General AI |
| T1 | T1 | C | Change in Automation Bias | Non-PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.330*** | 0.082 | 0.0 | Table 2, col Non-PhD subsample: ∆Automation Bias, row General AI |
| T1 | T2 | C | Change in Automation Bias | Non-PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.163* | 0.09 | 0.071 | Table 2, col Non-PhD subsample: ∆Automation Bias, row Agentic AI |
| T1 | C |  | Change in Algo Aversion | Non-PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 2, col Non-PhD subsample: ∆Algo Aversion, row General AI |
| T1 | T1 | C | Change in Algo Aversion | Non-PhD subsample | post-intervention change | main | ✓ |  |  |  | -0.401*** | 0.089 | 0.0 | Table 2, col Non-PhD subsample: ∆Algo Aversion, row General AI |
| T1 | T2 | C | Change in Algo Aversion | Non-PhD subsample | post-intervention change | main | ✓ |  |  |  | -0.214** | 0.1 | 0.033 | Table 2, col Non-PhD subsample: ∆Algo Aversion, row Agentic AI |
| T1 | C |  | Change in Automation Bias | High Mng Exp (>= 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 2, col High Mng Exp (≥10 years): ∆Automation Bias, row General AI |
| T1 | T1 | C | Change in Automation Bias | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 0.319* | 0.184 | 0.085 | Table 2, col High Mng Exp (≥10 years): ∆Automation Bias, row General AI |
| T1 | T2 | C | Change in Automation Bias | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 0.116 | 0.204 | 0.573 | Table 2, col High Mng Exp (≥10 years): ∆Automation Bias, row Agentic AI |
| T1 | C |  | Change in Algo Aversion | High Mng Exp (>= 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 2, col High Mng Exp (≥10 years): ∆Algo Aversion, row General AI |
| T1 | T1 | C | Change in Algo Aversion | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | -0.180 | 0.199 | 0.368 | Table 2, col High Mng Exp (≥10 years): ∆Algo Aversion, row General AI |
| T1 | T2 | C | Change in Algo Aversion | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | -0.059 | 0.213 | 0.782 | Table 2, col High Mng Exp (≥10 years): ∆Algo Aversion, row Agentic AI |
| T1 | C |  | Change in Automation Bias | Low Mng Exp (< 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 2, col Low Mng Exp (<10 years): ∆Automation Bias, row General AI |
| T1 | T1 | C | Change in Automation Bias | Low Mng Exp (< 10 years) | post-intervention change | main | ✓ |  |  |  | 0.416*** | 0.09 | 0.0 | Table 2, col Low Mng Exp (<10 years): ∆Automation Bias, row General AI |
| T1 | T2 | C | Change in Automation Bias | Low Mng Exp (< 10 years) | post-intervention change | main | ✓ |  |  |  | 0.222** | 0.094 | 0.018 | Table 2, col Low Mng Exp (<10 years): ∆Automation Bias, row Agentic AI |
| T1 | C |  | Change in Algo Aversion | Low Mng Exp (< 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 2, col Low Mng Exp (<10 years): ∆Algo Aversion, row General AI |
| T1 | T1 | C | Change in Algo Aversion | Low Mng Exp (< 10 years) | post-intervention change | main | ✓ |  |  |  | -0.395*** | 0.094 | 0.0 | Table 2, col Low Mng Exp (<10 years): ∆Algo Aversion, row General AI |
| T1 | T2 | C | Change in Algo Aversion | Low Mng Exp (< 10 years) | post-intervention change | main | ✓ |  |  |  | -0.187* | 0.1 | 0.062 | Table 2, col Low Mng Exp (<10 years): ∆Algo Aversion, row Agentic AI |
| T1 | C |  | Change in subjective probability of success (ΔSPS) | PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 3, col ∆SPS, row General AI |
| T1 | T1 | C | Change in subjective probability of success (ΔSPS) | PhD subsample | post-intervention change | main | ✓ |  |  |  | 4.713** | 2.218 | 0.036 | Table 3, col ∆SPS, row General AI |
| T1 | T2 | C | Change in subjective probability of success (ΔSPS) | PhD subsample | post-intervention change | main | ✓ |  |  |  | 8.422*** | 2.326 | 0.0 | Table 3, col ∆SPS, row Agentic AI |
| T1 | C |  | Change in confidence in theory (ΔCIT) | PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 3, col ∆CIT, row General AI |
| T1 | T1 | C | Change in confidence in theory (ΔCIT) | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.115 | 0.173 | 0.508 | Table 3, col ∆CIT, row General AI |
| T1 | T2 | C | Change in confidence in theory (ΔCIT) | PhD subsample | post-intervention change | main | ✓ |  |  |  | -0.064 | 0.203 | 0.754 | Table 3, col ∆CIT, row Agentic AI |
| T1 | C |  | Change in overall theory quality: human expert evaluations | PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 3, col ∆Expert Quality, row General AI |
| T1 | T1 | C | Change in overall theory quality: human expert evaluations | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.547* | 0.329 | 0.099 | Table 3, col ∆Expert Quality, row General AI |
| T1 | T2 | C | Change in overall theory quality: human expert evaluations | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.164 | 0.241 | 0.498 | Table 3, col ∆Expert Quality, row Agentic AI |
| T1 | C |  | Change in SPS: human evaluation | PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 3, col ∆Expert PS, row General AI |
| T1 | T1 | C | Change in SPS: human evaluation | PhD subsample | post-intervention change | main | ✓ |  |  |  | 15.882** | 7.368 | 0.033 | Table 3, col ∆Expert PS, row General AI |
| T1 | T2 | C | Change in SPS: human evaluation | PhD subsample | post-intervention change | main | ✓ |  |  |  | 4.983 | 5.663 | 0.381 | Table 3, col ∆Expert PS, row Agentic AI |
| T1 | C |  | Change in CIT: human evaluation | PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 3, col ∆Expert CIT, row General AI |
| T1 | T1 | C | Change in CIT: human evaluation | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.318* | 0.189 | 0.095 | Table 3, col ∆Expert CIT, row General AI |
| T1 | T2 | C | Change in CIT: human evaluation | PhD subsample | post-intervention change | main | ✓ |  |  |  | -0.003 | 0.224 | 0.988 | Table 3, col ∆Expert CIT, row Agentic AI |
| T1 | C |  | Change in overall theory quality: LLM evaluations | PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 3, col ∆LLM Avg Quality, row General AI |
| T1 | T1 | C | Change in overall theory quality: LLM evaluations | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.186** | 0.082 | 0.024 | Table 3, col ∆LLM Avg Quality, row General AI |
| T1 | T2 | C | Change in overall theory quality: LLM evaluations | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.078 | 0.067 | 0.243 | Table 3, col ∆LLM Avg Quality, row Agentic AI |
| T1 | C |  | Change in SPS: LLM evaluation | PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 3, col ∆LLM Avg PS, row General AI |
| T1 | T1 | C | Change in SPS: LLM evaluation | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.139 | 0.605 | 0.819 | Table 3, col ∆LLM Avg PS, row General AI |
| T1 | T2 | C | Change in SPS: LLM evaluation | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.314 | 0.548 | 0.568 | Table 3, col ∆LLM Avg PS, row Agentic AI |
| T1 | C |  | Change in CIT: LLM evaluation | PhD subsample | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 3, col ∆LLM Avg CIT, row General AI |
| T1 | T1 | C | Change in CIT: LLM evaluation | PhD subsample | post-intervention change | main | ✓ |  |  |  | 0.025 | 0.039 | 0.527 | Table 3, col ∆LLM Avg CIT, row General AI |
| T1 | T2 | C | Change in CIT: LLM evaluation | PhD subsample | post-intervention change | main | ✓ |  |  |  | -0.019 | 0.045 | 0.671 | Table 3, col ∆LLM Avg CIT, row Agentic AI |
| T1 | C |  | Change in subjective probability of success (ΔSPS) | High Mng Exp (>= 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 4, col ∆SPS, row General AI |
| T1 | T1 | C | Change in subjective probability of success (ΔSPS) | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 0.774 | 1.773 | 0.663 | Table 4, col ∆SPS, row General AI |
| T1 | T2 | C | Change in subjective probability of success (ΔSPS) | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 3.982* | 2.158 | 0.067 | Table 4, col ∆SPS, row Agentic AI |
| T1 | C |  | Change in confidence in theory (ΔCIT) | High Mng Exp (>= 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 4, col ∆CIT, row General AI |
| T1 | T1 | C | Change in confidence in theory (ΔCIT) | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 0.229* | 0.137 | 0.097 | Table 4, col ∆CIT, row General AI |
| T1 | T2 | C | Change in confidence in theory (ΔCIT) | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 0.385** | 0.152 | 0.012 | Table 4, col ∆CIT, row Agentic AI |
| T1 | C |  | Change in overall theory quality: human expert evaluations | High Mng Exp (>= 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 4, col ∆Expert Quality, row General AI |
| T1 | T1 | C | Change in overall theory quality: human expert evaluations | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 0.203 | 0.218 | 0.353 | Table 4, col ∆Expert Quality, row General AI |
| T1 | T2 | C | Change in overall theory quality: human expert evaluations | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 0.421** | 0.21 | 0.046 | Table 4, col ∆Expert Quality, row Agentic AI |
| T1 | C |  | Change in SPS: human evaluation | High Mng Exp (>= 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 4, col ∆Expert PS, row General AI |
| T1 | T1 | C | Change in SPS: human evaluation | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 6.247 | 4.806 | 0.195 | Table 4, col ∆Expert PS, row General AI |
| T1 | T2 | C | Change in SPS: human evaluation | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 5.174 | 4.053 | 0.203 | Table 4, col ∆Expert PS, row Agentic AI |
| T1 | C |  | Change in CIT: human evaluation | High Mng Exp (>= 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 4, col ∆Expert CIT, row General AI |
| T1 | T1 | C | Change in CIT: human evaluation | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 0.020 | 0.147 | 0.891 | Table 4, col ∆Expert CIT, row General AI |
| T1 | T2 | C | Change in CIT: human evaluation | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | -0.184 | 0.15 | 0.223 | Table 4, col ∆Expert CIT, row Agentic AI |
| T1 | C |  | Change in overall theory quality: LLM evaluations | High Mng Exp (>= 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 4, col ∆LLM Avg Quality, row General AI |
| T1 | T1 | C | Change in overall theory quality: LLM evaluations | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 0.039 | 0.059 | 0.506 | Table 4, col ∆LLM Avg Quality, row General AI |
| T1 | T2 | C | Change in overall theory quality: LLM evaluations | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 0.112** | 0.051 | 0.029 | Table 4, col ∆LLM Avg Quality, row Agentic AI |
| T1 | C |  | Change in SPS: LLM evaluation | High Mng Exp (>= 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 4, col ∆LLM Avg PS, row General AI |
| T1 | T1 | C | Change in SPS: LLM evaluation | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | -0.230 | 0.452 | 0.611 | Table 4, col ∆LLM Avg PS, row General AI |
| T1 | T2 | C | Change in SPS: LLM evaluation | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | 0.634 | 0.48 | 0.188 | Table 4, col ∆LLM Avg PS, row Agentic AI |
| T1 | C |  | Change in CIT: LLM evaluation | High Mng Exp (>= 10 years) | post-intervention change | reference | ✓ |  |  |  |  |  |  | Table 4, col ∆LLM Avg CIT, row General AI |
| T1 | T1 | C | Change in CIT: LLM evaluation | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | -0.006 | 0.034 | 0.852 | Table 4, col ∆LLM Avg CIT, row General AI |
| T1 | T2 | C | Change in CIT: LLM evaluation | High Mng Exp (>= 10 years) | post-intervention change | main | ✓ |  |  |  | -0.054 | 0.038 | 0.157 | Table 4, col ∆LLM Avg CIT, row Agentic AI |
| T1 | T1 |  | Task delegation (autopilot behavior) | PhD subsample |  | reference | ✓ |  | 22 |  |  |  |  | text |
| T1 | T2 | T1 | Task delegation (autopilot behavior) | PhD subsample |  | main | ✓ |  | 34 |  |  |  |  | text |
| T1 | T1 |  | Copilot behavior | PhD subsample |  | reference | ✓ |  | 41 |  |  |  |  | text |
| T1 | T2 | T1 | Copilot behavior | PhD subsample |  | main | ✓ |  | 36 |  |  |  |  | text |
| T1 | T1 |  | Copilot behavior | High Mng Exp (>= 10 years) |  | reference | ✓ |  | 26 |  |  |  |  | text |
| T1 | T2 | T1 | Copilot behavior | High Mng Exp (>= 10 years) |  | main | ✓ |  | 36 |  |  |  |  | text |

### Checks: 0 failing, 295 warnings

- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.896 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.922 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.064 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:p_value` number_on_page_not_in_quote: p_value = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 975 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.092 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 975 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:p_value` number_on_page_not_in_quote: p_value = 0.699 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 2.016 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:p_value` number_on_page_not_in_quote: p_value = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 1.799 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:p_value` number_on_page_not_in_quote: p_value = 0.636 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:p_value` number_on_page_not_in_quote: p_value = 0.903 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.061 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.023 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.023 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:p_value` number_on_page_not_in_quote: p_value = 0.107 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.189 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.191 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.013 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:p_value` number_on_page_not_in_quote: p_value = 0.451 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:p_value` number_on_page_not_in_quote: p_value = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:p_value` number_on_page_not_in_quote: p_value = 0.031 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.084 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 976 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.093 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:p_value` number_on_page_not_in_quote: p_value = 0.103 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 113 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.28 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:p_value` number_on_page_not_in_quote: p_value = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 113 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.264 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:p_value` number_on_page_not_in_quote: p_value = 0.691 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 113 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.249 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:p_value` number_on_page_not_in_quote: p_value = 0.83 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 113 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 12 of 12
- estimands: 71 in both runs, 0 only here, 0 only in r2
- estimates: 71 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 22/24
- design cells over 0 runs and the primary: 41 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
