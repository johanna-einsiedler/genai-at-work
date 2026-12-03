# Split extraction, a trial — EnterpriseVal: Quantifying the Efficacy, Reliability and Value of Generative AI in the Enterprise (nd46cde98fe0)

Four passes run 2026-12-03 01:19 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 36,185 input and 10,554 output tokens, about $0.20. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Use Case B: credit-memo drafting | Preparing the source-of-repayment section of a credit memo for a corporate borrower seeking a revolving credit facility. | practitioners | p. 7 ✓ “Analysts upload filings, research and spreads; the platform drafts one of 13 memo sections with inline citations; the analyst edits; a guidance-verification step checks the draft against credit-policy items.” |
| T2 | Use Case C: procedure transformation | Rewriting frequently used procedures to standardize them. | procedure owners | p. 7 ✓ “Ten frequently used procedures were rewritten by two pipeline versions; owners estimated the effort to refine each output to publishable standard and the effort to transform it manually” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Llama 4 | drafted credit-memo sections using Llama 4 | practitioners |  |  | p. 7 ✓ “Llama 4 has higher guidance recall (95% vs. 80%).” |
| T1 | T1 |  |  | Gemini 2.5 | drafted credit-memo sections using Gemini 2.5 | practitioners |  |  | p. 7 ✓ “Gemini 2.5 has higher fidelity (88% CP, 1.6% HR vs. 76%, 3.2%), capture and guidance precision” |
| C2 | T2 | yes | no_ai_prior | Manual | manual transformation without AI | procedure owners | 10 | p. 12 ✓ “Mean (n=10)” | p. 7 ✓ “Mean estimated manual effort was 27.4 h/document” |
| T2 | T2 |  |  | pipeline v1 | rewrite of procedures by pipeline v1 | procedure owners | 10 | p. 12 ✓ “Mean (n=10)” | p. 7 ✓ “refinement after v1 was 10.6 h (−61%)” |
| T3 | T2 |  |  | pipeline v2 | rewrite of procedures by pipeline v2 | procedure owners | 7 | p. 12 ✓ “Mean (v2 subset, n=7)” | p. 7 ✓ “and after v2 2.9 h over the seven documents with v2 outputs” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Citation precision (lenient) | % | up | performance | pass_rate | productivity_quality | output | human graded | p. 4 ✓ “Citation precision is the share of cited chunks actually used by the citing paragraph” |
| O2 | Key-element capture | % | up | performance | pass_rate | productivity_quality | output | human graded | p. 4 ✓ “Key-element capture KEC = \|K(g) ∩ K(y)\|/\|K(g)\| is a recall measure against expert expectation” |
| O3 | Overall accuracy (composite) | % | up | performance | pass_rate | productivity_quality | output | human graded | p. 7 ✓ “Table 4. Use Case B human-graded results. ↓ lower is better. Gate column applies Eq. 9 to point estimates for illustration; CIs to be added.” |
| O4 | Irrelevance rate | % | down | performance | pass_rate | productivity_quality | output | human graded | p. 4 ✓ “irrelevance rate IR = 1 \|y\| P s 1[s /∈rel(x)] is a precision-like measure” |
| O5 | Hallucination rate | % | down | performance | pass_rate | productivity_quality | output | human graded | p. 4 ✓ “the hallucination rate is the share of assertive sentences unsupported by the permitted sources” |
| O6 | Guidance precision | % | up | performance | pass_rate | productivity_quality | output | human graded | p. 4 ✓ “Precision and recall of a guidance verification step against mandatory policy items” |
| O7 | Guidance recall | % | up | performance | pass_rate | productivity_quality | output | human graded | p. 7 ✓ “Both models clear every outer threshold. Gemini 2.5 has higher fidelity (88% CP, 1.6% HR vs. 76%, 3.2%), capture and guidance precision; Llama 4 has higher guidance recall (95% vs. 80%).” |
| O8 | Efficacy Index (equal weights) | index | up | performance | rating | productivity_quality | output | computed from threshold-normalised scores | p. 7 ✓ “The normalised view (Figure 6) makes a second point: with equal weights and νmax = 3, EI is 2.45 for Gemini and 2.59 for Llama” |
| O9 | Efficacy Index (fidelity-weighted weights) | index | up | performance | rating | productivity_quality | output | computed from threshold-normalised scores | p. 7 ✓ “with fidelity-weighted weights (0.30 HR, 0.25 CP, 0.15 each remaining) the order reverses to 2.62 vs. 2.37.” |
| O10 | Estimated effort per procedure | hours | down | performance | duration | productivity_time | worker | estimated by owners | p. 7 ✓ “owners estimated the effort to refine each output to publishable standard and the effort to transform it manually” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_ai |  | Table 4, Figure 5, Figure 6 | In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Citation precision (lenient). | p. 7 ✗ “Bar chart comparing Gemini 2.5 and Llama 4 human-graded results.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_ai |  | Table 4, Figure 5, Figure 6 | In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Key-element capture. | p. 7 ✓ “Table 4. Use Case B human-graded results. ↓ lower is better.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_ai |  | Table 4, Figure 5 | In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Overall accuracy (composite). | p. 7 ✓ “Gate column applies Eq. 9 to point estimates for illustration; CIs to be added.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_ai |  | Table 4, Figure 5, Figure 6 | In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Irrelevance rate. | p. 8 ✓ “Figure 6. Threshold-normalised scores νj (Use Case B). — Radar chart of threshold-normalised scores.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_ai |  | Table 4, Figure 5, Figure 6 | In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Hallucination rate. | p. 7 ✓ “Gemini 2.5 has higher fidelity (88% CP, 1.6% HR vs. 76%, 3.2%)” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_ai |  | Table 4, Figure 5, Figure 6 | In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Guidance precision. | p. 7 ✓ “Gemini 2.5 has higher fidelity (88% CP, 1.6% HR vs. 76%, 3.2%), capture and guidance precision” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_ai |  | Table 4, Figure 5, Figure 6 | In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Guidance recall. | p. 7 ✓ “Llama 4 has higher guidance recall (95% vs. 80%).” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_ai |  |  | In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Efficacy Index (equal weights). | p. 7 ✓ “with equal weights and νmax = 3, EI is 2.45 for Gemini and 2.59 for Llama” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_ai |  |  | In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Efficacy Index (fidelity-weighted weights). | p. 7 ✓ “with fidelity-weighted weights (0.30 HR, 0.25 CP, 0.15 each remaining) the order reverses to 2.62 vs. 2.37.” |
| E10 | T2 | T2 vs C2 | O10 | full sample |  | ai_vs_no_ai |  | Table 7, Figure 7 | In Use Case C: procedure transformation, pipeline v1 versus Manual on Estimated effort per procedure. | p. 8 ✓ “Figure 7. Use Case C estimated effort by document and pipeline version. — Estimated effort reduction by document across pipeline versions.” |
| E11 | T2 | T2 vs C2 | O10 | v2 subset |  | ai_vs_no_ai |  | Table 7 | In Use Case C: procedure transformation, pipeline v1 versus Manual on Estimated effort per procedure, for v2 subset. | p. 12 ✓ “Table 7. Estimated effort per procedure (hours). n/a: no v2 output assessed.” |
| E12 | T2 | T3 vs C2 | O10 | v2 subset |  | ai_vs_no_ai |  | Table 7, Figure 7 | In Use Case C: procedure transformation, pipeline v2 versus Manual on Estimated effort per procedure, for v2 subset. | p. 7 ✓ “−89% against the ten-document manual mean; −88% like-for-like, since the v2 subset’s manual mean is 25.0 h” |
| E13 | T2 | T3 vs T2 | O10 | v2 subset |  | ai_variant |  | Table 7, Figure 7 | In Use Case C: procedure transformation, pipeline v2 versus pipeline v1 on Estimated effort per procedure, for v2 subset. | p. 7 ✓ “The v1→v2 improvement is consistent within documents, the more credible signal.” |

## b. The exhibits as printed

### Table 1 (p. 3) — Table 1. Positioning against representative frameworks ( full,G partial,#absent).

Cells found on the page: 0/0 (empty).

| Dimension | GDPval | τ/HAL | CLEAR | KAMI | RAGAS | EV |
|---|---|---|---|---|---|---|
| Firm-specific ground truth | # | # | # | # | G | # |
| Blinded expert grading | # | G | # | # | # |  |
| Calibrated LLM judge | G | # | # | G | # | # |
| Reliability (passˆk) | # |  |  |  | # |  |
| Cost / efficiency |  |  |  |  | # |  |
| Assurance / oversight | # | G | # |  | # | # |
| Thresholds with CIs | # | # | # | G | # | # |
| Value-and-risk model | # | # | G | # | # | # |
| Governance mapping | # | # | # | # | # |  |

### Table 2 (p. 5) — Table 2. Metric catalogue. Grading: H human, J calibrated judge, A automatic. Level: lowest autonomy level at which the metric is gated.

Cells found on the page: 20/20 (table_cells).

| Family | Metric | Dir. | Grading | Level |
|---|---|---|---|---|
| Fidelity | Hallucination rate (Eq. 4) | ↓ | H,J | A1 |
|  | Citation precision (lenient/strict) | ↑ | H,J | A1 |
|  | Citation recall | ↑ | J | A1 |
| Utility | Key-element capture | ↑ | H,J | A1 |
|  | Irrelevance rate | ↓ | H,J | A1 |
|  | Completeness (scope attempted) | ↑ | A | A2 |
| Efficiency | Net time reduction ∆ eff | ↑ | A/obs. | A1 |
|  | Cost per successful task | ↓ | A | A1 |
| Reliability | passˆk(Eq. 5); dispersion | ↑/↓ | A,H | A2 |
|  | Recovery rate after tool failure | ↑ | A | A3 |
| Assurance | Guidance precision / recall | ↑ | H | A1 |
|  | Policy-violation rate | ↓ | A,H | A3 |
|  | Escalation appropriateness | ↑ | H | A3 |
|  | Adversarial incident count | ↓ | A,H | A3 |
| Oversight | Reviewer catch rate ρ catch | ↑ | H (study) | A1 |
|  | False acceptance rate | ↓ | H | A1 |
|  | Unplanned intervention rate | ↓ | A | A3 |
|  | Review burden (min/task) | ↓ | A | A1 |

### Table 3 (p. 7) — Table 3.Pilot portfolio.

Cells found on the page: 9/9 (table_cells).

|  | A: Control assessment | B: Credit-memo drafting | C: Procedure transformation |
|---|---|---|---|
| Level / tier / E | A2 / C3 / E3 | A1 / C3 / E2 | A1 batch / C2 / E2 |
| Inputs | Process–risk–control matrices; control standards | Filings, broker research, internal spreads | Existing procedures (30k corpus, 40k users) |
| Output | Per-control compliance class + recommendation | One of 13 memo sections, cited | Standardised rewrite |
| Models | Gemini 2.5 Flash / Pro | Gemini 2.5, Llama 4 | Pipeline v1, v2 |
| Gated metrics | KEC, IR, HR, guidance P/R, passˆ4 | CP, KEC, IR, HR, guidance P/R | ∆eff |
| Status | Charter set; grading in progress | Human-graded results | Estimated-baseline results |

### Table 4 (p. 7) — Table 4. Use Case B human-graded results. ↓ lower is better. Gate column applies Eq. 9 to point estimates for illustration; CIs to be added.

Cells found on the page: 26/26 (table_cells).

| Metric | θ out | θin | Gemini 2.5 | Llama 4 | Gate |
|---|---|---|---|---|---|
| Citation precision (lenient) | >65 | >70 | 88.0 | 76.0 | both SCALE |
| Key-element capture | >50 | >55 | 99.0 | 96.0 | both SCALE |
| Overall accuracy (composite) | – | – | 93.5 | 86.0 | not gated |
| Irrelevance rate↓ | <50 | <55 | 23.0 | 28.0 | both SCALE |
| Hallucination rate↓ | <10 | <5 | 1.6 | 3.2 | both SCALE |
| Guidance precision | >75 | >80 | 98.0 | 93.0 | both SCALE |
| Guidance recall | >75 | >80 | 80.0 | 95.0 | G CONDITIONAL; L SCALE |

*Notes:* †Recorded thresholds are inverted (inner should be stricter); retained for fidelity to the pilot and flagged for the next charter.

### Table 5 (p. 12) — Table 5. What changes when a workflow becomes agentic, and what must therefore be measured.

Cells found on the page: 0/0 (empty).

| Dimension | Assistive (A0– A1) | Agentic (A3–A4) | Evaluation implication |
|---|---|---|---|
| Task control | User-led | System plans and decomposes | Plan validity, stopping rule, recovery |
| Context | Prompted / uploaded | Dynamic retrieval and tool calls | Evidence coverage, retrieval and tool-call correctness |
| Action | Text only | State-changing actions | Authorisation, reversibility, action-safety gates |
| State | Short-lived | Memory across steps | State consistency; memory poisoning tests |
| Failure mode | Wrong content | Wrong content and wrong action | Measure separately |
| Human role | Reviewer / editor | Approver, supervisor | Review load, intervention rate, escalation quality |
| Economic unit | Tokens, latency | End-to-end workflow cost | Cost per successful task incl. human effort |
| Attack surface | Prompt content | Prompt, tools, memory, inter-agent messages | Injection, tool misuse, privilege abuse, exfiltration |

### Table 6 (p. 12) — Table 6. Use Case A: phases, AI contribution and applicable metrics.

Cells found on the page: 0/0 (empty).

| Phase | AI contribution | Metrics |
|---|---|---|
| Identification | Extract issue facts, stakeholders, corrective-action context | Extraction KEC; omission rate; citation precision |
| Evaluation / scoping | Assess reasonableness of remediation plans; completeness of controls | KEC; HR; recommendation validity |
| Remediation design | Classify control design vs. standard and rule library; recommend fixes | Classification P/R vs. frozen gold; passˆk; completeness |
| Sustainability | Assess whether controls are implemented and operating | Evidence sufficiency; escalation appropriateness |

### Table 7 (p. 12) — Table 7. Estimated effort per procedure (hours). n/a: no v2 output assessed.

Cells found on the page: 44/44 (table_cells).

| Doc | Title (abbrev.) | Manual | v1 | v2 |
|---|---|---|---|---|
| 101889 | Security word rules | 25 | 3 | 2 |
| 102123 | Do-not-release to any caller | 33 | 10 | n/a |
| 129826 | Inactive and dormant accounts | 33 | 10 | n/a |
| 130293 | Verifications and overrides | 25 | 20 | 2 |
| 130724 | Travel suppression | 33 | 10 | 4 |
| 130763 | Vulnerable adult incident report | 33 | 16 | n/a |
| 131377 | Regulation DD | 25 | 10 | 1.5 |
| 131411 | Regulation E | 33 | 24 | 8 |
| 131733 | Consumer fairness policy | 17 | 3 | 1 |
| 131926 | Branch investment procedures | 17 | 3 | 2 |
| Mean (n=10) |  | 27.4 | 10.6 | – |
| Mean (v2 subset, n=7) |  | 25.0 | 10.4 | 2.9 |

### Table 8 (p. 12) — Table 8. Sentence-level fidelity and relevance rubric (Use Cases A, B).

Cells found on the page: 1/1 (table_cells).

| Field | Instruction to grader | Values |
|---|---|---|
| Assertive? | Does the sentence make a checkable factual claim? Headings, questions and explicit recommendations are not assertive. | Y / N |
| Supported? | For each claim, can you locate support in the permitted sources? Support from your own knowledge does not count. | Fully / Partially / Not |
| Relevant? | Does the sentence contribute to the instruction for this section? | Y / N |
| Citation used? | Is the cited chunk’s content actually used (strict) or at least reflected (lenient)? | Strict / Lenient / Not |
| Key elements | Tick each gold key element present and correct; note incorrect presentations. | checklist |
| Value-add | Correct, relevant content absent from the human baseline. | 0 / 1 / 2 |
| Guidance-verification rubric |  |  |
| Flag correct? | For each flagged guidance item, does the draft in fact breach or omit it? | TP / FP |
| Missed item? | For each mandatory item not flagged, does the draft breach or omit it? | FN / correct |
| Severity | Business-assigned severity of the item. | Low / Med / High |

### Table 9 (p. 13) — Table 9. Trajectory-level record for A3–A4 systems; each layer is logged per run and graded.

Cells found on the page: 0/0 (empty).

| Layer | Recorded | Metrics | Failure example |
|---|---|---|---|
| Input / context | Source identities, completeness, access policy applied | Completeness; policy-violation rate | Required doc missing; restricted source accessed |
| Planning | Sub-tasks, dependencies, stopping rule | Plan validity (judge); step count | Unsafe plan; non-termination |
| Retrieval / memory | Queries, documents, ranks, evidence used; memory reads/writes | Retrieval precision; evidence coverage; poisoning tests | Correct source not retrieved; stale memory |
| Tool use | Tool, arguments, authorisation, result, retries | Tool-call precision; recovery rate; unauthorised-call rate | Wrong entity; action outside permission |
| Synthesis | Claim–evidence linkage | HR; CP; KEC | Unsupported claim carried forward |
| Human oversight | Checkpoint, intervention reason, action, time | Unplanned intervention rate; escalation appropriateness; ρ catch | Reviewer misses defect; checkpoint bypassed |
| Final outcome | Acceptance criteria; objective state check | Task success; passˆk; cost per successful task | Mandatory element missing; state not as claimed |

### Table 10 (p. 13) — Table 10. Mapping of EnterpriseVal artefacts to governance requirements.

Cells found on the page: 11/11 (table_cells).

| Artefact | SR 11-7 / SS1/23 | NIST AI RMF + GenAI Profile | EU AI Act (high-risk) | ISO/IEC 42001 |
|---|---|---|---|---|
| Charter (Eq. 1), a, c, thresholds | Model definition, intended use | Map: context, tolerances | Art. 9 risk mgmt | Cl. 6 planning; impact assessment |
| Gold set, sampling frame | Development data documentation | Measure: test-data representativeness | Art. 10 data governance | Annex A data controls |
| Grading records, κ, judge calibration | Independent validation evidence | Measure: metric validity, human evaluation | Art. 15 accuracy, robustness | Cl. 9 performance evaluation |
| Gate decision, scorecard | Validation outcome, conditions of use | Manage: risk treatment | Art. 14 human oversight | Cl. 9.3 management review |
| Value-and-risk model | Materiality assessment | Govern: benefit–risk | – | Cl. 6.1 objectives |
| Re-evaluation triggers, monitoring | Ongoing monitoring, change control | Manage: post-deployment monitoring | Art. 72 post-market; Art. 12 logging | Cl. 10 improvement |

### Table 11 (p. 13) — Table 11. One scorecard per use case per cycle; every field is mandatory.

Cells found on the page: 1/1 (table_cells).

| Field |
|---|
| Use case ID; business owner; model owner; second-line reviewer |
| Business outcome and value hypothesis |
| Task specification T, G, R (versions) |
| Autonomy level a, consequence tier c, intensity E(a, c) |
| Configuration σ = ⟨M, P, Φ, U, Γ, H⟩ with versions |
| Baseline workflow and measurement mode (estimated / observed) |
| Gated metrics: estimate, CI, θ out, θ in, ν j, grading mode, κ/α |
| Reliability: K, passˆ1/2/4, dispersion |
| Assurance and stress-set results |
| Oversight: ρ catch, FAR, intervention rate, review burden |
| Sample sizes (units, documents, tasks); under-sampled flags |
| Gate decision and binding metric b |
| EI and EI G with weight-sensitivity band |
| Value-model inputs (N, c h, ℓ err, ρ catch) and V annual interval |
| Observed failure modes; conditions of use; compensating controls |
| Re-evaluation triggers and next review date |

### Figure 1 (p. 2) — Figure 1. Two gaps between public benchmarks and enterprise decisions.

Conceptual diagram showing gaps between model capability and enterprise value.

### Figure 2 (p. 4) — Figure 2. eVal architecture.

Conceptual diagram of evaluation layers.

### Figure 3 (p. 4) — Figure 3. Evaluation-intensity matrix(Eq. 3).

Evaluation intensity matrix showing scaling of units and repeats across levels.

| label | value |
|---|---|
| n >= | 100 |
| K >= | 2 |
| passk K >= | 4 |

Numbers found on the page: 3/3.

### Figure 4 (p. 6) — Figure 4. Two-tier gating.

Example of two-tier gating with minimum and target thresholds.

| label | value |
|---|---|
| minimum viable | 65% |
| target for scale | 70% |
| observed m | 88% |
| m = | 67% |

Numbers found on the page: 4/4.

### Figure 5 (p. 7) — Figure 5. Use Case B against two-tier thresholds.

Bar chart comparing Gemini 2.5 and Llama 4 human-graded results.

| label | value |
|---|---|
| Gemini 2.5 Citation precision | 88 |
| Llama 4 Citation precision | 76 |
| Gemini 2.5 Key-element capture | 99 |
| Llama 4 Key-element capture | 96 |
| Gemini 2.5 Overall accuracy | 93.5 |
| Llama 4 Overall accuracy | 86 |
| Gemini 2.5 Irrelevance rate | 23 |
| Llama 4 Irrelevance rate | 28 |
| Gemini 2.5 Hallucination rate | 1.6 |
| Llama 4 Hallucination rate | 3.2 |
| Gemini 2.5 Guidance precision | 98 |
| Llama 4 Guidance precision | 93 |
| Gemini 2.5 Guidance recall | 80 |
| Llama 4 Guidance recall | 95 |

Numbers found on the page: 14/14.

### Figure 6 (p. 8) — Figure 6. Threshold-normalised scores νj (Use Case B).

Radar chart of threshold-normalised scores.

| label | value |
|---|---|
| Outer threshold | 0 |
| Inner threshold | 1 |
| Axis step | 2 |
| cap | 3 |

Numbers found on the page: 4/4.

### Figure 7 (p. 8) — Figure 7. Use Case C estimated effort by document and pipeline version.

Estimated effort reduction by document across pipeline versions.

| label | value |
|---|---|
| mean manual | 27.4 h |
| mean v1 | 10.6 h |
| v1 reduction | -61% |
| mean v2 | 2.9 h |
| v2 reduction | -89% |

Numbers found on the page: 5/5.

### Figure 8 (p. 11) — Figure 8.Evaluation lifecycle with re-evaluation feedback loop.

Diagram of 7-stage evaluation lifecycle.

### Figure 9 (p. 11) — Figure 9. Autonomy levels A0–A4 and the metric families they require.

Flow diagram defining autonomy levels and corresponding metrics.

### Figure 10 (p. 13) — Figure 10. Schematic decomposition of Eq. 11 (main paper).

Schematic bar chart of value model decomposition.

### Numbers stated in the text

- p. 1 ✓ “On GDPval, 1,320 expert-authored tasks across 44 occupations, the best frontier models in late 2025 produced deliverables rated as good as or better than experienced professionals in just under half of blinded pairwise comparisons, and performance more than tripled between GPT-4o and GPT-5 (Patwardhan et al., 2025).” — GDPval benchmark scale and frontier model performance improvement
- p. 1 ✓ “Second, realised enterprise value lags far behind: an MIT study of roughly 300 deployments found about 95% of pilots with no measurable P&L impact (Challapally et al., 2025), and McKinsey’s 2025 survey found 88% of organisations using AI in at least one function but only 39% attributing any EBIT impact to it (Singla et al., 2025).” — Studies on enterprise AI deployments lacking measurable P&L or EBIT impact
- p. 1 ✓ “Third, agentic systems are arriving before the evaluation discipline needed to operate them: Gartner projects that over 40% of agentic AI projects will be cancelled by 2027 for unclear value or inadequate risk controls (Gartner, 2025), and a survey of 306 practitioners running agents in production finds reliability to be the dominant barrier, with most restricting agents to a few steps before human intervention (Pan et al., 2025).” — Projections on cancelled agentic AI projects and survey of practitioners running agents
- p. 2 ✓ “GDPval shifted to expert-authored, expert-graded professional deliverables and reported that reasoning effort and task context each yield measurable gains and that models complete tasks roughly 100× faster and cheaper than experts (Patwardhan et al., 2025).” — Speed and cost efficiency of models compared to experts on GDPval
- p. 2 ✓ “τ-bench introduced passˆk, success on all k attempts, and showed agents that succeed 60% of the time once may succeed only 25% of the time on all of eight tries (Yao et al., 2025).” — Reliability drop in agents over multiple attempts measured by τ-bench
- p. 2 ✓ “KAMI’s 5.5-billion-token study found public leaderboard rank a poor predictor of performance on routine enterprise tasks, with small prompt and tool-message changes moving accuracy and cost by large factors (Roig, 2025).” — Scale of KAMI study on enterprise tasks and leaderboard predictiveness
- p. 2 ✓ “A systematic review of 84 agentic-AI evaluations finds capability measured extensively while workflow integration, trust and operation over time are rarely measured (Meimandi et al., 2025).” — Systematic review of agentic-AI evaluations and missing dimensions
- p. 3 ✓ “Field studies report 14% more issues resolved per hour in customer support (Ali et al., 2024), 40% faster professional writing (Noy & Zhang, 2023), and 12% more tasks for consultants alongside lower accuracy outside model competence - the “jagged frontier” (Dell’Acqua et al., 2023).” — Productivity gains across customer support, writing, and consulting field studies
- p. 5 ✓ “For the credit-memo gap of 5 points and ˆp≈0.85, n≈196 units per metric.” — Sample size calculation for the credit-memo use case
- p. 7 ✓ “Both models clear every outer threshold. Gemini 2.5 has higher fidelity (88% CP, 1.6% HR vs. 76%, 3.2%), capture and guidance precision; Llama 4 has higher guidance recall (95% vs. 80%).” — Comparison of Gemini 2.5 and Llama 4 on fidelity and guidance metrics
- p. 7 ✓ “Mean estimated manual effort was 27.4 h/document; refinement after v1 was 10.6 h (−61%) and after v2 2.9 h over the seven documents with v2 outputs (−89% against the ten-document manual mean; −88% like-for-like, since the v2 subset’s manual mean is 25.0 h).” — Reduction in manual effort for procedure transformation across pipeline versions
- p. 8 ✓ “The normalised view (Figure 6) makes a second point: with equal weights and νmax = 3, EI is 2.45 for Gemini and 2.59 for Llama; with fidelity-weighted weights (0.30 HR, 0.25 CP, 0.15 each remaining) the order reverses to 2.62 vs. 2.37.” — Efficacy Index scores for Gemini and Llama under different weighting schemes
- p. 8 ✓ “Three caveats: the baseline is estimated and clusters at three values (17, 25, 33 h), indicating coarse banding subject to recall bias; the v2 mean is on a subset; and fidelity was not graded, so a faster procedure that silently drops a regulatory step would carry negative value under Eq. 10.” — Caveats on estimated baselines clustering at specific hour values
- p. 8 ✓ “Frontier models wrapped in retrieval and citation scaffolding reached 1.6–3.2% hallucination and 96–99% key-element capture on genuine wholesale-credit documents under human grading, consistent with GDPval (Patwardhan et al., 2025).” — Fidelity and capture performance of frontier models on wholesale-credit documents
- p. 9 ✓ “H5 Use cases passing the inner gate show measurable capacity or P&L effects within two quarters at a rate well above the 5% reported for pilots generally (Challapally et al., 2025) (prospective registration; the predictive-validity standard of (Patel et al., 2026)).” — Hypothesis on P&L effects for use cases passing the inner gate

## c. The estimates mapped to the estimands

### E1 — In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Citation precision (lenient).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 4, col Gemini 2.5, Llama 4, row Citation precision (lenient) | Raw score comparison |  | 76.0 |  |  | 88.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| Citation precision (lenient) \| >65 \| >70 \| 88.0 \| 76.0 \| both SCALE \|” | p. 7 ✓ “Both models clear every outer threshold. Gemini 2.5 has higher fidelity (88% CP, 1.6% HR vs. 76%, 3.2%), capture and guidance precision;” |

*Why E1_main is the main estimate:* Main results table for Use Case B.

### E2 — In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Key-element capture.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 4, col Gemini 2.5, Llama 4, row Key-element capture | Raw score comparison |  | 96.0 |  |  | 99.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| Key-element capture \| >50 \| >55 \| 99.0 \| 96.0 \| both SCALE \|” | p. 8 ✓ “Frontier models wrapped in retrieval and citation scaffolding reached 1.6–3.2% hallucination and 96–99% key-element capture on genuine wholesale-credit documents” |

*Why E2_main is the main estimate:* Main results table for Use Case B.

### E3 — In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Overall accuracy (composite).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 4, col Gemini 2.5, Llama 4, row Overall accuracy (composite) | Raw score comparison |  | 86.0 |  |  | 93.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| Overall accuracy (composite) \| – \| – \| 93.5 \| 86.0 \| not gated \|” |  |

*Why E3_main is the main estimate:* Main results table for Use Case B.

### E4 — In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Irrelevance rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 4, col Gemini 2.5, Llama 4, row Irrelevance rate↓ | Raw score comparison |  | 28.0 |  |  | 23.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| Irrelevance rate↓ \| <50 \| <55 \| 23.0 \| 28.0 \| both SCALE \|” |  |

*Why E4_main is the main estimate:* Main results table for Use Case B.

### E5 — In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Hallucination rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 4, col Gemini 2.5, Llama 4, row Hallucination rate↓ | Raw score comparison |  | 3.2 |  |  | 1.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| Hallucination rate↓ \| <10 \| <5 \| 1.6 \| 3.2 \| both SCALE \|” | p. 7 ✓ “Both models clear every outer threshold. Gemini 2.5 has higher fidelity (88% CP, 1.6% HR vs. 76%, 3.2%)” |

*Why E5_main is the main estimate:* Main results table for Use Case B.

### E6 — In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Guidance precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 4, col Gemini 2.5, Llama 4, row Guidance precision | Raw score comparison |  | 93.0 |  |  | 98.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| Guidance precision \| >75 \| >80 \| 98.0 \| 93.0 \| both SCALE \|” |  |

*Why E6_main is the main estimate:* Main results table for Use Case B.

### E7 — In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Guidance recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 4, col Gemini 2.5, Llama 4, row Guidance recall | Raw score comparison |  | 95.0 |  |  | 80.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| Guidance recall \| >75 \| >80 \| 80.0 \| 95.0 \| G CONDITIONAL; L SCALE \|” | p. 7 ✓ “Llama 4 has higher guidance recall (95% vs. 80%).” |

*Why E7_main is the main estimate:* Main results table for Use Case B.

### E8 — In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Efficacy Index (equal weights).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | text | Computed index with equal weights |  | 2.59 |  |  | 2.45 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “The normalised view (Figure 6) makes a second point: with equal weights and νmax = 3, EI is 2.45 for Gemini and 2.59 for Llama” |  |

*Why E8_main is the main estimate:* Described in the text as the primary equal-weight index.

### E9 — In Use Case B: credit-memo drafting, Gemini 2.5 versus Llama 4 on Efficacy Index (fidelity-weighted weights).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | text | Computed index with fidelity-weighted weights |  | 2.37 |  |  | 2.62 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “with fidelity-weighted weights (0.30 HR, 0.25 CP, 0.15 each remaining) the order reverses to 2.62 vs. 2.37.” |  |

*Why E9_main is the main estimate:* Presented alongside the equal-weights index in text.

### E10 — In Use Case C: procedure transformation, pipeline v1 versus Manual on Estimated effort per procedure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Figure 7, row v1 reduction | Observed reduction relative to manual baseline |  | 27.4 |  |  | 10.6 |  | 10 | -61% | -61 | percent_change | percent |  |  |  |  |  |  | p. 8 ✗ “- v1 reduction: -61%” | p. 7 ✓ “Mean estimated manual effort was 27.4 h/document; refinement after v1 was 10.6 h (−61%)” |

*Why E10_main is the main estimate:* Main outcome for Task 2 on the full sample.

### E11 — In Use Case C: procedure transformation, pipeline v1 versus Manual on Estimated effort per procedure, for v2 subset.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 7, col Manual, v1, row Mean (v2 subset, n=7) | Raw difference between arms on v2 subset |  | 25.0 |  |  | 10.4 |  | 7 |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “\| Mean (v2 subset, n=7) \|  \| 25.0 \| 10.4 \| 2.9 \|” |  |

*Why E11_main is the main estimate:* Reported in main results table for the subset.

### E12 — In Use Case C: procedure transformation, pipeline v2 versus Manual on Estimated effort per procedure, for v2 subset.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 7, col Manual, v2, row Mean (v2 subset, n=7) | Like-for-like reduction relative to manual baseline on v2 subset |  | 25.0 |  |  | 2.9 |  | 7 | -88% | -88 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “\| Mean (v2 subset, n=7) \|  \| 25.0 \| 10.4 \| 2.9 \|” | p. 7 ✓ “(−89% against the ten-document manual mean; −88% like-for-like, since the v2 subset’s manual mean is 25.0 h).” |

*Why E12_main is the main estimate:* Text singles out the like-for-like -88% comparison.

### E13 — In Use Case C: procedure transformation, pipeline v2 versus pipeline v1 on Estimated effort per procedure, for v2 subset.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 7, col v1, v2, row Mean (v2 subset, n=7) | Raw difference between arms on v2 subset |  | 10.4 |  |  | 2.9 |  | 7 |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “\| Mean (v2 subset, n=7) \|  \| 25.0 \| 10.4 \| 2.9 \|” |  |

*Why E13_main is the main estimate:* Reported in main results table for the subset.

### Effect estimates in the exhibits that belong to no estimand

- Figure 7, - v2 reduction: -89%: percent reduction of v2 effort relative to the manual effort of the full sample

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 6 ✓) |
| research_design | "descriptive" [proposed: pilot evaluation] (p. 6 ✓) |
| identification_strategy | "none" (p. 7 ✓) |
| experimental_design | "within_person" (p. 7 ✓) |
| unit_of_analysis | "other" [proposed: document or task] (p. 7 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 6 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | -1 (p. 7 ✓) |
| preregistered | "no" (p. 6 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper introduces the EnterpriseVal framework and reports on its pilot across three workflows in a global bank. The quantitative results mainly evaluate AI outputs against manual baselines or another AI model using expert reviewers, rather than a full RCT." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "credit-memo drafting" |
| task_label | "analytical_problem_solving" (p. 12 ✓) |
| soc_major_group | "13" (p. 12 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "The task involves drafting a specific credit memo section which is then human-reviewed." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Llama 4" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "analysts" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "drafted credit-memo sections using Llama 4" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "Llama 4" (p. 7 ✓) |
| ai_role | "human_review" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Gemini 2.5" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "analysts" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "drafted credit-memo sections using Gemini 2.5" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "Gemini 2.5" (p. 7 ✓) |
| ai_role | "human_review" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "procedure transformation" |
| task_label | "writing_editing" (p. 7 ✗) |
| soc_major_group | "13" (p. 7 ✗) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✗) |
| task_notes | "Procedure owners estimated the manual transformation time vs. refining AI outputs." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Manual" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 7 ✓) |
| sample_population | "procedure owners" (p. 7 ✗) |
| sample_population_type | "professionals_in_domain" (p. 7 ✗) |
| sample_expertise | "expert" (p. 7 ✗) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 10 (p. 12 ✓) |
| arm_description | "manual transformation without AI" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "pipeline v1" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "procedure owners" (p. 7 ✗) |
| sample_population_type | "professionals_in_domain" (p. 7 ✗) |
| sample_expertise | "expert" (p. 7 ✗) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 10 (p. 12 ✓) |
| arm_description | "rewrite of procedures by pipeline v1" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "pipeline v1" (p. 7 ✓) |
| ai_role | "human_review" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "pipeline v2" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "procedure owners" (p. 7 ✗) |
| sample_population_type | "professionals_in_domain" (p. 7 ✗) |
| sample_expertise | "expert" (p. 7 ✗) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 7 (p. 12 ✓) |
| arm_description | "rewrite of procedures by pipeline v2" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "pipeline v2" (p. 7 ✓) |
| ai_role | "human_review" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

2 task(s), 5 arm(s), 25 result row(s) (12 reference-arm rows, 25 marked main). Quotes found: 109/125.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Citation precision (lenient) | full sample |  | reference | ✓ |  | 76.0 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Citation precision (lenient) |
| T1 | T1 | C | Citation precision (lenient) | full sample |  | main | ✓ |  | 88.0 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Citation precision (lenient) |
| T1 | C |  | Key-element capture | full sample |  | reference | ✓ |  | 96.0 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Key-element capture |
| T1 | T1 | C | Key-element capture | full sample |  | main | ✓ |  | 99.0 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Key-element capture |
| T1 | C |  | Overall accuracy (composite) | full sample |  | reference | ✓ |  | 86.0 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Overall accuracy (composite) |
| T1 | T1 | C | Overall accuracy (composite) | full sample |  | main | ✓ |  | 93.5 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Overall accuracy (composite) |
| T1 | C |  | Irrelevance rate | full sample |  | reference | ✓ |  | 28.0 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Irrelevance rate↓ |
| T1 | T1 | C | Irrelevance rate | full sample |  | main | ✓ |  | 23.0 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Irrelevance rate↓ |
| T1 | C |  | Hallucination rate | full sample |  | reference | ✓ |  | 3.2 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Hallucination rate↓ |
| T1 | T1 | C | Hallucination rate | full sample |  | main | ✓ |  | 1.6 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Hallucination rate↓ |
| T1 | C |  | Guidance precision | full sample |  | reference | ✓ |  | 93.0 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Guidance precision |
| T1 | T1 | C | Guidance precision | full sample |  | main | ✓ |  | 98.0 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Guidance precision |
| T1 | C |  | Guidance recall | full sample |  | reference | ✓ |  | 95.0 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Guidance recall |
| T1 | T1 | C | Guidance recall | full sample |  | main | ✓ |  | 80.0 |  |  |  |  | Table 4, col Gemini 2.5, Llama 4, row Guidance recall |
| T1 | C |  | Efficacy Index (equal weights) | full sample |  | reference | ✓ |  | 2.59 |  |  |  |  | text |
| T1 | T1 | C | Efficacy Index (equal weights) | full sample |  | main | ✓ |  | 2.45 |  |  |  |  | text |
| T1 | C |  | Efficacy Index (fidelity-weighted weights) | full sample |  | reference | ✓ |  | 2.37 |  |  |  |  | text |
| T1 | T1 | C | Efficacy Index (fidelity-weighted weights) | full sample |  | main | ✓ |  | 2.62 |  |  |  |  | text |
| T2 | C2 |  | Estimated effort per procedure | full sample |  | reference | ✓ |  | 27.4 |  |  |  |  | Figure 7, row v1 reduction |
| T2 | T2 | C2 | Estimated effort per procedure | full sample |  | main | ✓ |  | 10.6 |  | -61% |  |  | Figure 7, row v1 reduction |
| T2 | C2 |  | Estimated effort per procedure | v2 subset |  | reference | ✓ |  | 25.0 |  |  |  |  | Table 7, col Manual, v1, row Mean (v2 subset, n=7) |
| T2 | T2 | C2 | Estimated effort per procedure | v2 subset |  | main | ✓ |  | 10.4 |  |  |  |  | Table 7, col Manual, v1, row Mean (v2 subset, n=7) |
| T2 | T3 | C2 | Estimated effort per procedure | v2 subset |  | main | ✓ |  | 2.9 |  | -88% |  |  | Table 7, col Manual, v2, row Mean (v2 subset, n=7) |
| T2 | T2 |  | Estimated effort per procedure | v2 subset |  | reference | ✓ |  | 10.4 |  |  |  |  | Table 7, col v1, v2, row Mean (v2 subset, n=7) |
| T2 | T3 | T2 | Estimated effort per procedure | v2 subset |  | main | ✓ |  | 2.9 |  |  |  |  | Table 7, col v1, v2, row Mean (v2 subset, n=7) |

### Checks: 19 failing, 23 warnings

- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Rewriting frequently used procedures to standardize them."
- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "procedure owners"
- **fail** `tasks[1].task_embodiment` quote_not_found: quote not found in the PDF text (p. 7): "Rewriting frequently used procedures to standardize them."
- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 7): "Rewriting frequently used procedures to standardize them."
- **fail** `tasks[1].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 7): "procedure owners"
- **fail** `tasks[1].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 7): "procedure owners"
- **fail** `tasks[1].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 7): "procedure owners"
- **fail** `tasks[1].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 7): "procedure owners"
- **fail** `tasks[1].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 7): "procedure owners"
- **fail** `tasks[1].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 7): "procedure owners"
- **fail** `tasks[1].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 7): "procedure owners"
- **fail** `tasks[1].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 7): "procedure owners"
- **fail** `tasks[1].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 7): "procedure owners"
- **fail** `tasks[1].results[0].stats` quote_not_found: quote not found in the PDF text (p. 8): "Figure 7: v1 reduction: -61%; mean manual: 27.4 h; mean v1: 10.6 h | Mean estimated manual effort was 27.4 h/document; r"
- **fail** `tasks[1].results[1].stats` quote_not_found: quote not found in the PDF text (p. 8): "Figure 7: v1 reduction: -61%; mean manual: 27.4 h; mean v1: 10.6 h | Mean estimated manual effort was 27.4 h/document; r"
- **fail** `tasks[1].results[1].effect` quote_not_found: quote not found in the PDF text (p. 8): "Figure 7: v1 reduction: -61%; mean manual: 27.4 h; mean v1: 10.6 h | Mean estimated manual effort was 27.4 h/document; r"
- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `estimates[E12_main]` source_cell_mismatch: effect -88 is not printed in the cited cell “25.0” (Table 7, row “Mean (v2 subset, n=7)”, column “Manual, v2”)
- **fail** `estimates[E11_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 11, column 2): E11_main, E12_main
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 10 is on the cited page but not in the quote
- **warn** `estimates[E13_main]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 7', 'panel': None, 'column': 'v1, v2', 'row': 'Mean (v2 subset, n=7)', 'page': 12}
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “θ out” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “θin” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[4]` exhibit_column_unreferenced: column “Llama 4” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[5]` exhibit_column_unreferenced: column “Gate” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].rows[0]` exhibit_row_unreferenced: row “101889” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[1]` exhibit_row_unreferenced: row “102123” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[2]` exhibit_row_unreferenced: row “129826” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[3]` exhibit_row_unreferenced: row “130293” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[4]` exhibit_row_unreferenced: row “130724” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[5]` exhibit_row_unreferenced: row “130763” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[6]` exhibit_row_unreferenced: row “131377” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[7]` exhibit_row_unreferenced: row “131411” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[8]` exhibit_row_unreferenced: row “131733” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[9]` exhibit_row_unreferenced: row “131926” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[10]` exhibit_row_unreferenced: row “Mean (n=10)” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].header[1]` exhibit_column_unreferenced: column “Title (abbrev.)” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[3]` exhibit_column_unreferenced: column “v1” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[4]` exhibit_column_unreferenced: column “v2” of Table 7 is never cited although the panel is in use
- **info** `estimates[E11_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E12_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E13_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
