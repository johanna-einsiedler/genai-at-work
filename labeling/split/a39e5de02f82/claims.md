# The abstract's claims — Decision Making on Draft: Human-AI Collaboration in Supply Chains (a39e5de02f82)

Two calls run 2026-11-17 13:01 with gemini-3.1-pro-preview, prompt version de773e57b5; 10,877 input and 2,779 output tokens, about $0.06. The abstract from the pool (not found in the PDF); the introduction pp. 1–3 (6,682 characters, ending at heading: 2. Related Literature), 39 sentences.

8 sentences, 3 results: 0 with a number, 3 without (1 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 3 consistent, 0 partial, 0 none; 1/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative AI is increasingly embedded in operational systems, yet little is known about how advice format shapes human decision making in dynamic, interdependent settings. |  |  |  |  |  |  |
| A2 | method | We study this question in the Beer Game, a canonical supply-chain experiment in which participants repeatedly place orders under delays, local information, and cross-role interdependence. |  |  |  |  |  |  |
| A3 | method | In a live classroom experiment, upstream and downstream supply-chain segments were randomly assigned to no AI, a qualitative AI advisor that provides logic-based guidance, or a quantitative AI advisor that provides numerical recommendations. |  |  |  |  |  |  |
| A4 | result | We found that the qualitative AI improved costs, reduced bullwhip-related behavioral distortions, and moved participants closer to a benchmark ordering policy. |  | I31 (p. 3): “First, qualitative AI assistance improves operational performance more reliably than quantitative AI assistance.” I32 (p. 3): “Qualitative AI reduces costs, attenuates bullwhip-related ordering distortions, and moves participants closer to an adaptive benchmark policy.” | S1_E1_est1, S1_E1_est2, S1_E15_est1, S1_E17_est1, S1_E19_est1 | consistent |  |  |
| A5 | result | Although quantitative AI performed similar to no AI on average, more intense AI engagement led to better outcomes. |  | I33 (p. 3): “Quantitative AI does not improve performance, although it performs better when participants engage more intensively with the advisor.” | S1_E2_est2, S1_E8_est1, S1_E20_est1 | consistent |  |  |
| A6 | result | AI usage also generated spillovers, raising costs for immediate neighbor roles. |  | I35 (p. 3): “Second, the effects of AI in supply chains are not restricted to the focal user.” I36 (p. 3): “AI treatment generated meaningful local spillovers in Study 1, increasing costs for neighboring roles and highlighting the importance of evaluating AI interventions at the workflow or system level rather than only at the treated-user level.” | S1_E3_est1, S1_E4_est1 | consistent | 1, (I36): exact in S1_E3_est1.quote |  ⚑ every stated number printed, but not called exact |
| A7 | implication | Our findings suggest that the value of AI depends on advice form, user engagement, and system context. |  |  |  |  |  |  |
| A8 | other | We contribute to the literature by identifying advice specificity as a consequential design choice in human-AI collaboration and by showing that AI deployment in interdependent systems should be evaluated as a workflow design problem, not only as an individual productivity tool. |  |  |  |  |  |  |

## Main estimates no claim rests on

- S1_E2_est1: In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for the full sample. — 48.42 * (Table 1, col (1) DV: Cost, row T2: Quantitative AI)
- S1_E5_est1: In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for L2 Qualitative Neighbors. — −6.842 (Table 1, col (2) DV: Cost, row L2 Qualitative Neighbors (QualNeighbors (2)))
- S1_E6_est1: In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for L2 Quantitative Neighbors. — −41.16 (Table 1, col (2) DV: Cost, row L2 Quantitative Neighbors (QuantNeighbors (2)))
- S1_E7_est1: In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for by AI Engagement. — −0.0708 (Table B4, col (1) DV: Cost, row Qualitative AI × AI Engagement)
- S1_E11_est1: In Beer Game Study 1, Qualitative AI versus Control on Order Volume, for the full sample. — 68.71 ** (Table 2, col (2) DV: Order, row T1: Qualitative AI)
- S1_E12_est1: In Beer Game Study 1, Quantitative AI versus Control on Order Volume, for the full sample. — 76.40 ** (Table 2, col (2) DV: Order, row T2: Quantitative AI)
- S1_E13_est1: In Beer Game Study 1, Qualitative AI versus Control on Responsiveness to Inventory/Backlog, for the full sample. — 0.1107 (Table 2, col (2) DV: Order, row Inventory/Backlog × Qualitative)
- S1_E14_est1: In Beer Game Study 1, Quantitative AI versus Control on Responsiveness to Inventory/Backlog, for the full sample. — −0.3018 . (Table 2, col (2) DV: Order, row Inventory/Backlog × Quantitative)
- S1_E16_est1: In Beer Game Study 1, Quantitative AI versus Control on Responsiveness to Outstanding Orders, for the full sample. — −0.2239 * (Table 2, col (2) DV: Order, row Outstanding Orders × Quantitative)
- S1_E18_est1: In Beer Game Study 1, Quantitative AI versus Control on Responsiveness to Downstream Demand, for the full sample. — 0.3449 (Table 2, col (2) DV: Order, row Downstream Demand × Quantitative)
- S1_E21_est1: In Beer Game Study 1, Quantitative AI versus Qualitative AI on Perceived Helpfulness, for the full sample. — 0.6441 * (Table B2, col (1) DV: Helpfulness, row Quantitative AI)
- S2_E1_est1: In Beer Game Study 2, Std. Algorithm versus Control on Weekly Cost, for the full sample. — −5.954 ** (Table 3, col (1) DV: Cost, row T1: Std. Algorithm)
- S2_E2_est1: In Beer Game Study 2, Std. Algorithm with AI versus Control on Weekly Cost, for the full sample. — −8.634 *** (Table 3, col (1) DV: Cost, row T2: Std. Algorithm with AI)
- S2_E3_est1: In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Weekly Cost, for the full sample. — −2.680 * (Table 3, col (1) DV: Cost, row T2 − T1)
- S2_E4_est1: In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Weekly Cost, for Controlling for recommendation adherence. — −1.939 . (Table 4, col (1) DV: Weekly Cost, row T2: Std. Algorithm + AI)
- S2_E8_est1: In Beer Game Study 2, Std. Algorithm versus Control on Order Volume, for the full sample. — −2.637 (Table 5, col (2) DV: Order, row T1: Std. Algorithm)
- S2_E9_est1: In Beer Game Study 2, Std. Algorithm with AI versus Control on Order Volume, for the full sample. — 0.0189 (Table 5, col (2) DV: Order, row T2: Std. Algorithm with AI)
- S2_E10_est1: In Beer Game Study 2, Std. Algorithm versus Control on Responsiveness to Inventory/Backlog, for the full sample. — −0.0598 (Table 5, col (2) DV: Order, row Inventory/Backlog × T1)
- S2_E11_est1: In Beer Game Study 2, Std. Algorithm with AI versus Control on Responsiveness to Inventory/Backlog, for the full sample. — −0.0687 . (Table 5, col (2) DV: Order, row Inventory/Backlog × T2)
- S2_E12_est1: In Beer Game Study 2, Std. Algorithm versus Control on Responsiveness to Outstanding Orders, for the full sample. — −0.1424 * (Table 5, col (2) DV: Order, row Outstanding Orders × T1)
- S2_E13_est1: In Beer Game Study 2, Std. Algorithm with AI versus Control on Responsiveness to Outstanding Orders, for the full sample. — −0.2156 *** (Table 5, col (2) DV: Order, row Outstanding Orders × T2)
- S2_E14_est1: In Beer Game Study 2, Std. Algorithm versus Control on Responsiveness to Downstream Demand, for the full sample. — 0.8019 * (Table 5, col (2) DV: Order, row Downstream Demand × T1)
- S2_E15_est1: In Beer Game Study 2, Std. Algorithm with AI versus Control on Responsiveness to Downstream Demand, for the full sample. — 0.7978 ** (Table 5, col (2) DV: Order, row Downstream Demand × T2)
- S2_E18_est1: In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Standard Algorithm Deviation, for the full sample. — −3.886 *** (Table 6, col (1) DV: Benchmark Dev., row T2: Std. Algorithm with AI)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| S1_E1_est1 | main | In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for the full sample. | −38.72 ** | A4 |
| S1_E1_est2 | supporting | In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for the full sample. | −154.3 * | A4 |
| S1_E15_est1 | main | In Beer Game Study 1, Qualitative AI versus Control on Responsiveness to Outstanding Orders, for the full sample. | −0.3530 *** | A4 |
| S1_E17_est1 | main | In Beer Game Study 1, Qualitative AI versus Control on Responsiveness to Downstream Demand, for the full sample. | 0.9657 *** | A4 |
| S1_E19_est1 | robustness | In Beer Game Study 1, Qualitative AI versus Control on Absolute Order Deviation from Benchmark, for the full sample. | −62.22 * | A4 |
| S1_E2_est2 | supporting | In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for the full sample. | 13.52 | A5 |
| S1_E8_est1 | main | In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for by AI Engagement. | −0.3330 . | A5 |
| S1_E20_est1 | robustness | In Beer Game Study 1, Quantitative AI versus Control on Absolute Order Deviation from Benchmark, for the full sample. | −9.224 | A5 |
| S1_E3_est1 | main | In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for L1 Qualitative Neighbors. | 102.1 * | A6 |
| S1_E4_est1 | main | In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for L1 Quantitative Neighbors. | 50.71 * | A6 |
