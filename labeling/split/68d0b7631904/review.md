# Split extraction, a trial — Accepted with Minor Revisions: Value of AI-Assisted Scientific Writing (68d0b7631904)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 127,967 input and 62,235 output tokens, about $1.00. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Editing scientific abstracts | Authors are provided with research excerpts and a draft abstract (either human-written or AI-generated), and edit the abstract within a custom interface to make it submission-ready for a hypothetical conference publication. | Authors (domain experts in computer science) | p. 2 ✓ “Authors edit the abstracts, and we quantify author reliance based on the extent of their modifications to make them submission-ready for a hypothetical conference publication.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-written, No Info | Authors are provided with human-written original abstracts from selected published research papers and are not informed of the source. | Authors in the Human-noInfo treatment | 225 | p. 10 ✓ “human-written (𝑀= 309.98, 𝑆𝐷= 353.40, 𝑁= 225” | p. 9 ✓ “Authors in Human-noInfo treatment edit the original abstracts from the selected published research paper” |
| T1 | T1 |  |  | AI-generated, No Info | Authors are provided with AI-generated abstracts of the selected published research paper and are not informed of the source. | Authors in the AI-noInfo treatment | 225 | p. 10 ✓ “condition (𝑀= 245.09, 𝑆𝐷= 306.50, 𝑁= 225” | p. 9 ✓ “authors in the AI-noInfo treatment edit the pre-populated AI-generated abstracts of the selected published research paper.” |
| C2 | T1 | yes | no_ai_concurrent | Human-written, With Info | Authors are provided with human-written abstracts and are informed that the abstract was written by a human expert. | Authors in the Human-withInfo treatment | 219 | p. 10 ✓ “than when source information is disclosed (M = 247.87, SD = 294.86, N = 219)” | p. 2 ✓ “we also provide the authors with human-written abstracts under the same source information conditions.” |
| T2 | T1 |  |  | AI-generated, With Info | Authors are provided with AI-generated abstracts and are informed of the source. | Authors in the AI-withInfo treatment | 222 | p. 10 ✓ “AI-withInfo (M = 210.50, SD = 228.27, N = 222)” | p. 2 ✓ “authors are informed that the original abstract provided to them was AI-generated” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Character-level edit distance | characters | neutral | behaviour |  | other | output | edit distance score measures the character-level Levenshtein distance between the original and edited abstract. | p. 9 ✓ “edit distance score measures the character-level Levenshtein distance between the original and edited abstract.” |
| O2 | Perceived readability | score (0-100) | up | subjective |  | secondary_outcome | worker | rate the readability of the provided abstracts, using a slider scale where 0 indicates no readability and 100 indicates complete readability. | p. 6 ✓ “rate the readability of the provided abstracts, using a slider scale where 0 indicates no readability and 100 indicates complete readability.” |
| O3 | Confidence in edits (post-edit) | score (0-50) | up | subjective |  | secondary_outcome | worker | evaluate the edited abstract, which now includes their own revisions, and indicate how likely they believe it is to receive at least two Accept decisions from reviewers. | p. 6 ✓ “evaluate the edited abstract, which now includes their own revisions, and indicate how likely they believe it is to receive at least two Accept decisions from reviewers.” |
| O14 | Original confidence (pre-edit) | score (0-50) | up | subjective |  | secondary_outcome | worker | evaluate the provided abstract and indicate how likely they believe it is to receive at least two Accept decisions by the reviewers. | p. 6 ✓ “evaluate the provided abstract and indicate how likely they believe it is to receive at least two Accept decisions by the reviewers.” |
| O4 | Confidence change | points | up | subjective |  | secondary_outcome | worker | confidence change—the difference between confidence in the edited and original abstract. | p. 11 ✓ “confidence change—the difference between confidence in the edited and original abstract.” |
| O5 | Acceptance rate | proportion | up | performance | pass_rate | productivity_quality | output | final decision ("Accept"/"Reject") using the majority voting rule. | p. 9 ✓ “three independent "Accept"/"Reject" decisions are collected, and we compute a final decision ("Accept"/"Reject") using the majority voting rule.” |
| O6 | Nominalization Density change | difference in index | neutral | performance | other | productivity_quality | output | Nominalization Density detects when actions are hidden in nouns; | p. 12 ✓ “Nominalization Density detects when actions are hidden in nouns;” |
| O7 | Topic-Continuity Index change | difference in index | neutral | performance | other | productivity_quality | output | Topic-Continuity Index represents cohesion & coherence by tracking whether successive sentences maintains the same topic; | p. 12 ✓ “Topic-Continuity Index represents cohesion & coherence by tracking whether successive sentences maintains the same topic;” |
| O8 | New-at-End Score change | difference in index | neutral | performance | other | productivity_quality | output | New-at-End Score tests whether novel information is delivered in the stress position; | p. 12 ✓ “New-at-End Score tests whether novel information is delivered in the stress position;” |
| O9 | Passive-Voice Share change | difference in proportion | neutral | performance | other | productivity_quality | output | Passive-Voice Share reveals disguised agency of the main sentence character; | p. 12 ✓ “Passive-Voice Share reveals disguised agency of the main sentence character;” |
| O10 | Initial-Momentum change | difference in index | neutral | performance | other | productivity_quality | output | Initial-Momentum, and 7) Pre-Main-Clause Length jointly estimates the sentence shape objective of reaching the subject and verb quickly. | p. 12 ✓ “Subject-Onset Distance, 6) Initial-Momentum, and 7) Pre-Main-Clause Length jointly estimates the sentence shape objective of reaching the subject and verb quickly.” |
| O11 | Subject-Onset Distance change | difference in index | neutral | performance | other | productivity_quality | output | Each metric can be computed with a part-of-speech tagger and first-order dependency labels | p. 12 ✓ “For each of 36 stylistic metrics, we computed the change from the original to the edited version” |
| O12 | Pre-Main-Clause Length change | difference in index | neutral | performance | other | productivity_quality | output | jointly estimates the sentence shape objective of reaching the subject and verb quickly. | p. 12 ✓ “jointly estimates the sentence shape objective of reaching the subject and verb quickly.” |
| O13 | Probability that edited abstract is no longer classified as AI | proportion | neutral | performance | pass_rate | productivity_quality | output | use Pangram, an automated AI detection tool, to find cases where author’s edit made the edited abstract more human-written. | p. 13 ✓ “use Pangram, an automated AI detection tool, to find cases where author’s edit made the edited abstract more human-written.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Character-level edit distance, for full sample. | p. 9 ✓ “the authors made significantly smaller edits to AI-generated abstracts compared to human-written ones, on average, about 63 characters fewer” |
| E2 | T1 | T1 vs C | O1 | doctorate-level |  | ai_vs_no_ai |  | Figure 5 | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Character-level edit distance, for doctorate-level. | p. 9 ✓ “Authors with doctoral degrees made substantially more edits to AI-generated abstracts (p = 0.012; joint Wald test), reversing the average effect.” |
| E3 | T1 | T1 vs C | O1 | undergraduate or master's |  | ai_vs_no_ai |  | Figure 5 | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Character-level edit distance, for undergraduate or master's. | p. 9 ✓ “On the contrary, those with undergraduate or master’s degrees made smaller changes (see Figure 5, Middle).” |
| E4 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Perceived readability, for full sample. | p. 10 ✓ “Authors rate AI-generated abstracts as more readable on average (M = 73.01, SD = 19.91) than those written by humans” |
| E5 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Confidence in edits (post-edit), for full sample. | p. 10 ✓ “Authors express consistently higher confidence in their edits on AI-generated abstracts (β = 2.34, p = 0.011 from an OLS) compared to human-generated ones” |
| E6 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  |  | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Acceptance rate, for full sample. | p. 10 ✓ “We find no difference in acceptance probability (AI: β = −0.198, p = 0.346), indicating authors are able to bring the abstracts to an acceptable quality” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Topic-Continuity Index change, for full sample. | p. 12 ✓ “When editing AI-generated versus Human-generated abstracts without disclosure (Human-noInfo vs. AI-noInfo), authors produced lower Topic-Continuity Index” |
| E8 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Nominalization Density change, for full sample. | p. 13 ✓ “Cyprus Nominalization Density ( ΔAI −Δ Human =− 0.0036; 𝑝= 0.0007” |
| E9 | T1 | T2 vs T1 | O1 | full sample |  | ai_variant |  | Figure 6 | In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Character-level edit distance, for full sample. | p. 10 ✓ “Edits were moderately higher (p = .176) in the no-information condition (M = 245.09, SD = 306.50, N = 225) than when AI origin was disclosed” |
| E10 | T1 | T2 vs T1 | O1 | willing to use AI |  | ai_variant |  | Figure 6 | In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Character-level edit distance, for willing to use AI. | p. 11 ✓ “Specifically, participants who reported they would use AI to edit/generate exhibited a lower editing tendency (p = 0.030) compared when authors who would not” |
| E11 | T1 | T2 vs T1 | O1 | not willing to use AI |  | ai_variant |  | Figure 6 | In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Character-level edit distance, for not willing to use AI. | p. 11 ✓ “among those not willing to use AI, disclosure had little impact;” |
| E12 | T1 | T2 vs T1 | O14 | full sample |  | ai_variant |  | Figure 6 | In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Original confidence (pre-edit), for full sample. | p. 11 ✓ “Authors show slightly higher original confidence when AI authorship remains undisclosed (β ≈ −0.15, p = .08)” |
| E13 | T1 | T2 vs T1 | O4 | full sample |  | ai_variant |  | Figure 6 | In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Confidence change, for full sample. | p. 11 ✓ “as well as confidence change did not differ significantly.” |
| E14 | T1 | T2 vs T1 | O2 | full sample |  | ai_variant |  | Figure 6 | In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Perceived readability, for full sample. | p. 11 ✓ “We find disclosure of AI authorship slightly reduces perceived readability (p = .06)” |
| E15 | T1 | T2 vs T1 | O5 | full sample |  | ai_variant |  | Figure 7 | In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Acceptance rate, for full sample. | p. 11 ✓ “For edited abstracts from AI treatments, acceptance rates are 0.706 in AI-noInfo versus 0.773 in AI-withInfo, indicating a modest increase under disclosure” |
| E16 | T1 | T2 vs T1 | O13 | full sample |  | ai_variant |  |  | In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Probability that edited abstract is no longer classified as AI, for full sample. | p. 13 ✓ “Authors edited abstracts in the disclosure condition (AI-withInfo) to make the abstract more human-like (23% cases, N = 225)” |
| E17 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Character-level edit distance, for full sample. | p. 11 ✓ “authors tend to make larger edits to human-authored original abstracts (M = 247.87, SD = 294.86) than to AI-authored ones” |
| E18 | T1 | T2 vs C2 | O1 | believe others would use GPT |  | ai_vs_no_ai |  |  | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Character-level edit distance, for believe others would use GPT. | p. 11 ✓ “First, authors who believe others would use GPT show a larger human-versus-AI difference β = +193.86, p = 0.005.” |
| E19 | T1 | T2 vs C2 | O1 | believe others would not use GPT |  | ai_vs_no_ai |  |  | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Character-level edit distance, for believe others would not use GPT. | p. 11 ✓ “Second, authors who reported they would not use GPT exhibit a smaller human-versus-AI difference β = −189.80, p = 0.028.” |
| E20 | T1 | T2 vs C2 | O14 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Original confidence (pre-edit), for full sample. | p. 11 ✓ “With disclosure (Human-withInfo vs. AI-withInfo), neither original confidence nor confidence change differed significantly” |
| E21 | T1 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Confidence change, for full sample. | p. 11 ✓ “neither original confidence nor confidence change differed significantly (p > .10), indicating that once source information is provided” |
| E22 | T1 | T2 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Acceptance rate, for full sample. | p. 12 ✓ “Comparing acceptance of edited abstracts from Human-withInfo (0.736) versus AI-withInfo (0.773) yields no significant difference.” |
| E23 | T1 | T2 vs C2 | O7 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Topic-Continuity Index change, for full sample. | p. 13 ✓ “All six metrics show significant changes: Topic-Continuity Index (p = 0.0032), New-at-End-Score (p = 0.0032), Passive-Voice Share” |
| E24 | T1 | T2 vs C2 | O8 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on New-at-End Score change, for full sample. | p. 13 ✓ “New-at-End-Score (p = 0.0032), Passive-Voice Share (p = 0.021), Initial-Momentum (p = 0.024),” |
| E25 | T1 | T2 vs C2 | O9 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Passive-Voice Share change, for full sample. | p. 13 ✓ “Passive-Voice Share (p = 0.021), Initial-Momentum (p = 0.024), Subject-Onset Distance (p = 0.036)” |
| E26 | T1 | T2 vs C2 | O10 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Initial-Momentum change, for full sample. | p. 13 ✓ “Initial-Momentum (p = 0.024), Subject-Onset Distance (p = 0.036), and Pre-Main-Clause Length (p = 0.044).” |
| E27 | T1 | T2 vs C2 | O11 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Subject-Onset Distance change, for full sample. | p. 13 ✓ “Subject-Onset Distance (p = 0.036), and Pre-Main-Clause Length (p = 0.044).” |
| E28 | T1 | T2 vs C2 | O12 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Pre-Main-Clause Length change, for full sample. | p. 13 ✓ “and Pre-Main-Clause Length (p = 0.044).” |

## b. The exhibits as printed

### Table 1 (p. 5) — Abstracts from papers across venues

Cells found on the page: 24/24 (table_cells).

| Venue | Count | Average Citation | Year |
|---|---|---|---|
| NeurIPS | 6 | 18.83 | 2024 |
| CVPR | 6 | 24.17 | 2024 |
| ACL | 6 | 30.33 | 2024 |
| SIGCOMM | 6 | 5.83 | 2024 |
| VLDB | 5 | 2.60 | 2024 |
| IEEE S&P | 6 | 19.83 | 2024 |
| ICSE | 5 | 10.80 | 2024 |
| ASPLOS | 5 | 15.40 | 2024 |

### Table 2 (p. 18) — Author comment sentiment analyzed.

Cells found on the page: 9/9 (table_cells).

| Topic | Positive | Negative | Positive Rate |
|---|---|---|---|
| Study | 62 | 9 | 0.873 |
| Abstract | 7 | 3 | 0.700 |
| AI | 2 | 2 | 0.500 |

### Table 3 (p. 19) — List of selected papers with venues & years

Cells found on the page: 60/60 (table_cells).

| Title | Venue | Citation | Year |
|---|---|---|---|
| An Analysis of Robustness of Non-Lipschitz Networks | NeurIPS | 16 | 2024 |
| RedCode: Risky Code Execution and Generation Benchmark for Code Agents | NeurIPS | 37 | 2024 |
| InstructVideo: Instructing Video Diffusion Models with Human Feedback | CVPR | 62 | 2024 |
| Locally Adaptive Neural 3D Morphable Models | CVPR | 3 | 2024 |
| ToolSword: Unveiling Safety Issues of Large Language Models in Tool Learning Across Three Stages | ACL | 41 | 2024 |
| To be Continuous, or to be Discrete, Those are Bits of Questions | ACL | 4 | 2024 |
| Prudentia: Findings of an Internet Fairness Watchdog | SIGCOMM | 5 | 2024 |
| Rodeo: Making Refinements for Diverse Top-k Queries | VLDB | 2 | 2024 |
| Titan: Efficient Multi-target Directed Greybox Fuzzing | IEEE S&P | 20 | 2024 |
| C-FRAME: Characterizing and measuring in-the-wild CAPTCHA attacks | IEEE S&P | 3 | 2024 |
| An Architecture For Edge Networking Services | SIGCOMM | 5 | 2024 |
| ModsNet: Performance-aware Top-k Model Search using Exemplar Datasets | VLDB | 2 | 2024 |
| Learning-based Widget Matching for Migrating GUI Test Cases | ICSE | 29 | 2024 |
| Harp: Leveraging Quasi-Sequential Characteristics to Accelerate Sequence-to-Graph Mapping of Long Reads | ASPLOS | 4 | 2024 |
| GraphTrail: Translating GNN Predictions into Human-Interpretable Logical Rules | NeurIPS | 7 | 2024 |
| RainbowCake: Mitigating Cold-starts in Serverless with Layer-wise Container Caching and Sharing | ASPLOS | 50 | 2024 |
| Mining Pull Requests to Detect Process Anomalies in Open Source Software Development | ICSE | 1 | 2024 |
| Uncertainty-aware Action Decoupling Transformer for Action Anticipation | CVPR | 17 | 2024 |
| DocLLM: A Layout-Aware Generative Language Model for Multimodal Document Understanding | ACL | 91 | 2024 |
| More is Merrier: Relax the Non-Collusion Assumption in Multi-Server PIR | IEEE S&P | 8 | 2024 |
| An exabyte a day: throughput-oriented, large scale, managed data transfers with Effingo | SIGCOMM | 21 | 2024 |
| FedSQ: A Secure System for Federated Vector Similarity Queries | VLDB | 5 | 2024 |
| Formal Mechanised Semantics of CHERI C: Capabilities, Undefined Behaviour, and Provenance | ASPLOS | 11 | 2024 |
| Code Impact Beyond Disciplinary Boundaries: Constructing A Multidisciplinary Dependency Graph and Analyzing Cross-Boundary Impact | ICSE | 3 | 2024 |
| Optimistic Critic Reconstruction and Constrained Fine-Tuning for General Offline-to-Online RL | NeurIPS | 1 | 2024 |
| DREAM: Diffusion Rectification and Estimation-Adaptive Models | CVPR | 8 | 2024 |
| Pareto Optimal Learning for Estimating Large Language Model Errors | ACL | 5 | 2024 |
| Distribution Preserving Backdoor Attack in Self-supervised Learning | IEEE S&P | 37 | 2024 |
| NegotiaToR: Towards A Simple Yet Effective On-demand Reconfigurable Datacenter Network | SIGCOMM | 13 | 2024 |
| Composable Data Management: An Execution Overview | VLDB | 3 | 2024 |
| WASP: Workload-Aware Self-Replicating Page-Tables for NUMA Servers | ASPLOS | 8 | 2024 |
| Predicting Performance and Accuracy of Mixed-Precision Programs for Precision Tuning | ICSE | 11 | 2024 |
| DiffuserLite: Towards Real-time Diffusion Planning | NeurIPS | 28 | 2024 |
| DeCoTR: Enhancing Depth Completion with 2D and 3D Attentions | CVPR | 7 | 2024 |
| Hard Prompts Made Interpretable: Sparse Entropy Regularization for Prompt Tuning with RL | ACL | 4 | 2024 |
| eAUDIT: A Fast, Scalable and Deployable Audit Data Collection System | IEEE S&P | 31 | 2024 |
| Fast, Scalable, and Accurate Rate Limiter for RDMA NICs | SIGCOMM | 6 | 2024 |
| SpannerLib: Embedding Declarative Information Extraction in an Imperative Workflow | VLDB | 1 | 2024 |
| ACES: Accelerating Sparse Matrix Multiplication with Adaptive Execution Flow and Concurrency-Aware Cache Optimizations | ASPLOS | 4 | 2024 |
| ACAV: A Framework for Automatic Causality Analysis in Autonomous Vehicle Accident Recordings | ICSE | 10 | 2024 |
| ChaosBench: A Multi-Channel, Physics-Based Benchmark for Subseasonal-to-Seasonal Climate Prediction | NeurIPS | 24 | 2024 |
| ViLa-MIL: Dual-scale Vision-Language Multiple Instance Learning for Whole Slide Image Classification | CVPR | 48 | 2024 |
| Generative Cross-Modal Retrieval: Memorizing Images in Multimodal Language Models for Retrieval and Beyond | ACL | 37 | 2024 |
| SoK: The Long Journey of Exploiting and Defending the Legacy of King Harald Bluetooth | IEEE S&P | 20 | 2024 |
| OptimusPrime: Unleash Dataplane Programmability through a Transformable Architecture | SIGCOMM | 3 | 2024 |

### Figure 1 (p. 2) — Curious case of scientific writing: We find that expert authors (e.g., with PhD) make most edits when provided with human-written counterparts of AI-generated abstracts, especially so when the source of abstracts remains unattributed. With attribution, we see an opposite trend: authors made careful stylistic edits when the abstract was known to be AI-generated, which often raises the chance of getting the abstract accepted.

The figure shows edit distances across four conditions for scientific abstracts.

| label | value |
|---|---|
| AI-generated, No Info | Edit Distance: 99 |
| AI-generated, w Info | Edit Distance: 120 |
| Human-written, No Info | Edit Distance: 300 |
| Human-written, w Info | Edit Distance: 100 |

Numbers found on the page: 4/4.

### Figure 2 (p. 5) — Experimental workflow: Authors from a shared pool were randomly assigned to one of four treatments varying abstract source (AI-generated vs. human-written) and information disclosure (with vs. without source information). Authors revised abstracts in the editing interface. Each edited abstract was randomly assigned to three reviewers for their individual verdict. Reviewers only see the final edited version of the abstracts. A majority vote decides the final verdict.

Diagram of experimental workflow.

### Figure 3 (p. 7) — An example of the first detailed pictorial representation where experimenters show the authors the author panel and provide them explicit information that edits need to be made directly in the interface. We conducted several pilot studies where we found that the recruited authors were copy-pasting the provided abstract and making edits elsewhere. Providing these graphic instructions and additional screening questions helped mitigate this problem and enabled capturing keystroke-level edits for every abstract.

Screenshot of instructions provided to authors.

### Figure 4 (p. 7) — Illustration of prohibited actions during the abstract editing task. Authors in the second schematic illustration are instructed not to copy the provided abstract into external tools (e.g., text authors, AI assistants), make edits outside the designated experimental interface, or paste modified content back into the system. We inform authors that such actions violate the experimental protocol and may lead to exclusion from the study.

Schematic illustration of prohibited actions.

### Figure 5 (p. 9) — Patterns of editing effort in Study 1 (N = 495 abstracts). Left: Distribution of Levenshtein edit distance in two conditions: Human-noInfo (blue) and AI-noInfo (red). Black squares mark the sample means ± 95 % CI; the Welch unequal-variance test indicates a statistically reliable reduction in edits for AI abstracts (p = 0.0293). Middle: Mean edit distance by the authors’ highest education level. Authors with undergraduate or graduate degrees make markedly larger edits to human text than to AI text, whereas doctorate-level editors show the opposite. Right: Scatter-plot of abstract’s perceived readability (0–100) vs the author’s confidence in their edits (0–100). The positive slopes show that authors feel more confident when an abstract reads more smoothly; readability, not AI, as the source explains authors’ higher confidence in the AI-noInfo condition.

Plots of editing effort, editing distance by education, and readability vs confidence.

### Figure 6 (p. 11) — Treatment effects on editing behavior, heterogeneity, and confidence in Study 2 (N = 495 abstracts). Left: Mean character-level edit distance (±SE) for each treatment condition. Disclosing human authorship (Human-withInfo) significantly reduced edits relative to the no-disclosure baseline (Human-noInfo; 𝑝 = .045), whereas the analogous AI contrast was smaller and nonsignificant. Middle: For AI-generated abstracts, the disclosure effect depends on whether authors say they would personally use generative AI. Among those not willing to use AI, disclosure had little impact; among those willing to use AI, edit intensity fell markedly in the AI-withInfo condition, highlighting that individual AI adoption attitudes shape editing effort. Right: Disclosure of source as AI slightly lowers self-reported pre-edit confidence in acceptance but does not alter the post-edit confidence gains observed across all conditions.

Bar charts depicting editing distances and confidence changes across conditions.

### Figure 7 (p. 12) — Reviewer decisions differ in AI conditions

Diagram illustrating reviewer decisions.

### Figure 8 (p. 14) — Mean stylistic differences (Δ) between edited and original abstracts across conditions. Shaded bands denote uncertainty distributions around 95% CIs.

Plots of stylistic differences across treatments.

### Figure 9 (p. 17) — This is how the authors view the abstracts. The left non-editable, copy-paste disabled panel includes the excerpts from a selected research paper, and the right panel is the embedded Firepad editor where the authors can make changes.

Screenshot of the experimental editing interface.

### Figure 10 (p. 18) — Screening questions to assess the authors’ understanding of the task.

Screenshot of screening questionnaire.

### Figure 11 (p. 18) — Word cloud for authors’ comments.

Word cloud graphic.

### Figure 12 (p. 18) — Word cloud for distinguishing factors between AI and human texts, from both authors and reviewers.

Word cloud graphic.

### Figure 13 (p. 20) — GPT-4o Prompt we used to extract research findings from papers. The output of the model (after verification) is used as the excerpt to generate the abstract.

Screenshot of prompt.

### Figure 14 (p. 20) — An example of research findings fed as input to LLMs to generate abstracts. It is generated using the paper “Locally Adaptive Neural 3D Morphable Models” published at CVPR.

Screenshot of example findings.

### Figure 15 (p. 21) — GPT-4o Prompt we used to generate abstract given research findings (excerpts).

Screenshot of prompt.

### Figure 16 (p. 21) — An example of AI-generated abstract.

Screenshot of AI-generated abstract.

### Figure 17 (p. 22) — An example of human-written abstract from the published papers.

Screenshot of human-written abstract.

### Numbers stated in the text

- p. 4 ✓ “We select 45 published papers from top-tier conference venues in CS.” — number of published papers selected
- p. 6 ✓ “Authors are informed that if their selected percentage bracket matches the actual percentage (as calculated by the experimenter), they will receive a bonus of $0.50.” — bonus amount for correct belief estimation
- p. 6 ✓ “Every author is presented with three independent research excerpts and their respective provided abstracts.” — number of excerpts per author
- p. 6 ✓ “The main goal of the authors is to receive at least two Accept decisions by the reviewers on their edited abstracts.” — required accept decisions for goal
- p. 6 ✓ “Responses for both questions are recorded on a slider scale ranging from 0 (not likely at all) to 50 (highly likely).” — range of slider scale for confidence
- p. 6 ✓ “An author edits three instances of provided abstracts and submits respective confidence questions for the three edited abstracts.” — number of provided abstracts per author
- p. 6 ✓ “Authors earn a fixed participation fee of $15 for participating in this study and completing all the tasks.” — participation fee for authors
- p. 6 ✓ “We additionally incentivize the participants to receive a bonus pay of $15 if a randomly selected abstract out of the three edited abstracts receives at least two Accept decisions from the reviewers.” — bonus pay condition for authors
- p. 6 ✓ “E.g., if an author marks 20 on the slider for the edited abstract and it receives at least two Accept decisions from the reviewers, the authors earn a bonus of $0.20.” — example slider score and corresponding bonus
- p. 6 ✓ “An author can receive a maximum of $0.50 from each of the confidence questions.” — maximum bonus per confidence question
- p. 6 ✓ “In total, an author could earn a guaranteed amount of $15, with the possibility of an additional maximum bonus reward of $16.50 (i.e., a maximum total of $31.50).” — total possible earnings for an author
- p. 6 ✓ “The average and median time taken for this task were both 1 hour and 8 minutes; our payments justify the stipulated hourly rates on Prolific.” — average and median time taken
- p. 7 ✓ “We recruit 300 authors via the online crowd-sourcing platform Prolific.” — total authors recruited
- p. 7 ✓ “For our analysis, we exclude 3 authors owing to malformed responses, resulting in 297 authors.” — final number of authors analyzed
- p. 7 ✓ “The median total approval number for our authors is 336.0 approvals, with a minimum of 0 and a maximum of 5560 approvals.” — author approval statistics
- p. 7 ✓ “88.51% of authors have their registered first language as English.” — percentage of authors with English as first language
- p. 7 ✓ “On average, the authors’ ages (self-reported) range from 25 to 40, and 42.42% of the authors are female (self-reported).” — author demographics
- p. 7 ✓ “80.00% of authors are currently maintaining their student status, with 55.56% of authors having at least an undergraduate degree with a major/minor in CS.” — author education statistics
- p. 8 ✓ “Each reviewer is presented with a set of 20 abstract pairs—the original abstract that accompanied a selected research paper and the respective edited abstract by an author.” — number of abstract pairs per reviewer
- p. 8 ✓ “The reviewers answer using a slider that ranges from 0 (no justice, worse than the original abstract) to 100 (better than the original abstract), with the default set at 50 (i.e., both abstracts can be considered equally good and one is not better than the other).” — range of slider scale for reviewer answers
- p. 8 ✓ “Reviewers earn a fixed participation fee of $25 for participating in this study and completing all the tasks, irrespective of their decisions in the tasks.” — participation fee for reviewers
- p. 8 ✓ “We then compute the median of the three ratings, and if a reviewer’s score falls within 10 points above or below this median, they receive the $8 bonus.” — bonus structure for reviewers
- p. 8 ✓ “Unlike Task 1 incentive for authors, reviewers earn a bonus of $2 from Task 1, task remaining identical.” — bonus amount for reviewer Task 1
- p. 8 ✓ “The first quartile of time taken for the reviewing task is also 1 hour and 8 minutes.” — first quartile time for reviewing
- p. 8 ✓ “We have a total of 159 reviewers.” — total number of reviewers
- p. 8 ✓ “We recruited the reviewers from the current student population at universities who are currently pursuing their graduate and doctoral studies to review 891 abstracts.” — total abstracts to be reviewed
- p. 8 ✓ “174 students signed up for reviewing using the distributed recruitment form.” — initial number of student reviewers signed up
- p. 8 ✓ “However, only 118 finally took part and completed the study15.” — final number of student reviewers who completed
- p. 8 ✓ “41 remaining reviewers were recruited on Prolific.” — number of reviewers recruited via Prolific
- p. 8 ✓ “32.70% of the reviewers are female (self-reported), 73.59% of reviewers hold at least a master’s degree, 89.94% of reviewers either have a publication or are in progress, with 66.04% having prior knowledge regarding the topics discussed in the abstracts.” — reviewer demographic and background stats
- p. 8 ✓ “We have 112 reviewers who provided a Google Scholar or Semantic Scholar link.” — reviewers providing scholar links
- p. 8 ✓ “The median number of publications is 6.5, with a minimum of 1 and a maximum of 61.” — reviewer publication counts
- p. 8 ✓ “The median number of citations is 32.5, with a minimum of 0 and a maximum of 4974.” — reviewer citation counts
- p. 8 ✓ “For reviewers recruited on Prolific, the median total approval number is 367, with a minimum of 2 and a maximum of 6795 approvals.” — prolific reviewer approval stats
- p. 9 ✓ “We use ordinary least squares (OLS) regression with heteroskedasticity-consistent standard errors to estimate that the authors made significantly smaller edits to AI-generated abstracts compared to human-written ones, on average, about 63 characters fewer (see Figure 5, Left).” — average difference in character edits
- p. 9 ✓ “Authors with doctoral degrees made substantially more edits to AI-generated abstracts (𝑝 = 0.012; joint Wald test), reversing the average effect.” — p-value for effect of doctoral authors
- p. 9 ✓ “The model finds negligible between-abstract variance (intra-class correlation = 0), suggesting that most variation comes from idiosyncratic styles rather than intrinsic differences in abstract quality.” — intra-class correlation value
- p. 9 ✓ “In an auxiliary model using perceived readability as a moderator, higher perceived readability strongly predicts lighter editing (𝑝 < 0.001).” — p-value predicting lighter editing from readability
- p. 10 ✓ “The main treatment effect remains robust and negative (𝛽 = −64.9, 𝑝 = 0.038).” — main treatment effect statistics
- p. 10 ✓ “Authors who claim they could distinguish AI-generated writing made larger edits on average (𝑀 = 257.03, 𝑆𝐷 = 316.38, 𝑁 = 198) than those who could not (𝑀 = 157.56, 𝑆𝐷 = 204.57, 𝑁 = 27), the difference being statistically significant (𝑝 = 0.033; Welch’s t-test).” — edit sizes based on distinguishing AI text
- p. 10 ✓ “The effect of AI distinguishability remains positive but becomes statistically insignificant (𝛽 = 97.15, 𝑝 = 0.124, 𝑁 = 135), which indicates the initial difference is partly explained by correlated covariates.” — adjusted effect of AI distinguishability
- p. 10 ✓ “Authors with higher pre-edit confidence tend to make smaller edits (𝛽 = −6.20, 𝑝 = 0.074), while perceived readability does not significantly predict edit distance (𝑝 = 0.990).” — effect of pre-edit confidence and readability
- p. 10 ✓ “Authors express consistently higher confidence in their edits on AI-generated abstracts (𝛽 = 2.34, 𝑝 = 0.011 from an OLS) compared to human-generated ones when they remain unaware of the source of the text.” — confidence in edits on AI abstracts
- p. 10 ✓ “When we add perceived readability as a covariate, the coefficient on the AI indicator drops by nearly half and becomes statistically insignificant (𝛽 = 1.25, 𝑝 = 0.123), while perceived readability itself emerges as a strong positive predictor of confidence (𝛽 = 0.22, 𝑝 < 10−18), as shown in Figure 5, Right.” — effect of adding readability as a covariate
- p. 10 ✓ “Authors rate AI-generated abstracts as more readable on average (𝑀 = 73.01, 𝑆𝐷 = 19.91) than those written by humans (𝑀 = 67.94, 𝑆𝐷 = 22.80), and perceived readability is moderately correlated with confidence (𝑟 = 0.48).” — readability ratings and correlation with confidence
- p. 10 ✓ “Even after including demographic controls (gender and education), perceived readability remains a strong and stable predictor of confidence (𝛽 = 0.19, 𝑝 < 10−9), whereas the AI effect remains modest and only marginally significant (𝛽 = 2.24, 𝑝 = 0.024).” — predictive strength of readability on confidence
- p. 10 ✓ “We find no difference in acceptance probability (AI: 𝛽 = −0.198, 𝑝 = 0.346), indicating authors are able to bring the abstracts to an acceptable quality when starting from either AI- or human-authored versions when the source is undisclosed.” — acceptance probability effect
- p. 10 ✓ “Authors make substantially larger edits when they were not told that the abstract was human-written (𝑀 = 309.98, 𝑆𝐷 = 353.40, 𝑁 = 225).” — edit sizes on undisclosed human texts
- p. 10 ✓ “In contrast, than when source information is disclosed (𝑀 = 247.87, 𝑆𝐷 = 294.86, 𝑁 = 219), there emerges a statistically significant difference, 𝑡(431.96) = 2.01, 𝑝 = .045 (see Figure 6, Left).” — edit sizes when source is disclosed
- p. 10 ✓ “Edits were moderately higher (𝑝 = .176) in the no-information condition (𝑀 = 245.09, 𝑆𝐷 = 306.50, 𝑁 = 225) than when AI origin was disclosed (𝑀 = 210.50, 𝑆𝐷 = 228.27, 𝑁 = 222).” — edit sizes for AI texts with vs without disclosure
- p. 11 ✓ “Comparing the two conditions where the source information was disclosed always, authors tend to make larger edits to human-authored original abstracts (𝑀 = 247.87, 𝑆𝐷 = 294.86) than to AI-authored ones (𝑀 = 210.50, 𝑆𝐷 = 228.27).” — edit size comparison across disclosed sources
- p. 11 ✓ “This difference was, however, not significant, 𝑡(410.46) = 1.49, 𝑝 = .138.” — significance test of edit size difference across sources
- p. 11 ✓ “For Human-noInfo vs. Human-withInfo (𝑁 = 444), none of the demographic or AI-perception covariates showed a reliable interaction with disclosure conditions.” — sample size for human disclosure comparison
- p. 11 ✓ “For AI-noInfo vs. AI-withInfo (𝑁 = 447), we observe a significant moderation by author’s willingness to use AI.” — sample size for AI disclosure comparison
- p. 11 ✓ “Specifically, participants who reported they would use AI to edit/generate exhibited a lower editing tendency (𝑝 = 0.030) compared when authors who would not (see Figure 6, Middle).” — effect of willingness to use AI on edits
- p. 11 ✓ “For Human-withInfo vs. AI-withInfo (𝑁 = 441), two AI-perception moderators significantly differentiate the source effect.” — sample size for cross-source comparison
- p. 11 ✓ “First, authors who believe others would use GPT show a larger human-versus-AI difference 𝛽 = +193.86, 𝑝 = 0.005.” — effect among authors believing others use GPT
- p. 11 ✓ “Second, authors who reported they would not use GPT exhibit a smaller human-versus-AI difference 𝛽 = −189.80, 𝑝 = 0.028.” — effect among authors reporting they would not use GPT
- p. 11 ✓ “Authors show slightly higher original confidence when AI authorship remains undisclosed (𝛽 ≈ −0.15, 𝑝 = .08), as well as confidence change did not differ significantly.” — confidence effect when AI undisclosed
- p. 11 ✓ “With disclosure (Human-withInfo vs. AI-withInfo), neither original confidence nor confidence change differed significantly (𝑝 > .10), indicating that once source information is provided, perceived human or AI authorship alone does not affect confidence.” — confidence effect in disclosure condition
- p. 11 ✓ “We find disclosure of AI authorship slightly reduces perceived readability (𝑝 = .06), and readability positively predicts original confidence (𝑝 = .02).” — effect of AI disclosure on readability and confidence
- p. 11 ✓ “The Sobel test for the indirect effect remains marginal (𝑧 = 1.72, 𝑝 = .085).” — Sobel test result for indirect effect
- p. 12 ✓ “The acceptance rates remain nearly identical, with no statistical significance, across edited abstracts from human treatments: 0.730 in Human-noInfo versus 0.736 in Human-withInfo (Δ = −.006).” — acceptance rates for human treatments
- p. 12 ✓ “For edited abstracts from AI treatments, acceptance rates are 0.706 in AI-noInfo versus 0.773 in AI-withInfo, indicating a modest increase under disclosure (Δ = −.068, 𝑝 = 0.081).” — acceptance rates for AI treatments
- p. 12 ✓ “Keeping disclosure effect constant, comparing acceptance of edited abstracts from Human-withInfo (0.736) versus AI-withInfo (0.773) yields no significant difference.” — acceptance comparison across source types with disclosure
- p. 12 ✓ “We operationalize 36 computational linguistic metrics encompassing broad themes of writing: Action, Characters, Cohesion & Coherence, Emphasis, and Sentence Shape.” — number of linguistic metrics operationalized
- p. 12 ✓ “When editing AI-generated versus Human-generated abstracts without disclosure (Human-noInfo vs. AI-noInfo), authors produced lower TopicContinuity Index (ΔAI −Δ Human =+ 0.051; 𝑝= 0.0002) and higher 17https://spacy.io” — stylistic metric changes without disclosure
- p. 13 ✓ “All six metrics show significant changes: Topic-Continuity Index (𝑝 = 0.0032), New-at-End-Score (𝑝 = 0.0032), Passive-Voice Share (𝑝 = 0.021), Initial-Momentum (𝑝 = 0.024), Subject-Onset Distance (𝑝 = 0.036), and Pre-Main-Clause Length (𝑝 = 0.044).” — p-values for six stylistic metrics
- p. 13 ✓ “Authors edited abstracts in the disclosure condition (AI-withInfo) to make the abstract more human-like (23% cases, 𝑁 = 225), i.e., can no longer be classified as AI-generated, as compared to no-disclosure condition (AI-noInfo; 18% cases, 𝑁 = 225), although this difference is not statistically significant.” — percentage of AI abstracts edited to human-like
- p. 13 ✓ “Conclusively, character-level edit distance emerges as a strong predictor of AI detection outcomes (𝑝 < 0.001).” — predictive strength of edit distance on AI detection
- p. 13 ✓ “We interviewed 6 authors across all four treatment conditions who successfully completed the editing task.” — number of authors interviewed
- p. 13 ✓ “Each interview, conducted over Zoom, lasted for 15 minutes, for which they were compensated with a $10 flat fee.” — duration and compensation of interviews
- p. 17 ✓ “139 authors out of 297 left a comment, and 54 left a comment indicating “no comment”.” — count of author comments
- p. 17 ✓ “Remaining 85 comments are divided into three topics: study (study design), abstract (experiences with the abstracts provided), and AI (opinions regarding the AI usage trend).” — number of classified substantive comments

## c. The estimates mapped to the estimands

### E1 — In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Character-level edit distance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | text | OLS regression with heteroskedasticity-consistent standard errors | 225 | 309.98 | 353.4 | 225 | 245.09 | 306.5 |  | 63 | -63.0 | regression_coefficient | outcome_units |  |  |  |  |  |  | p. 9 ✓ “We use ordinary least squares (OLS) regression with heteroskedasticity-consistent standard errors to estimate that the authors made significantly smaller edits to AI-generated abstracts compared to human-written ones, on average, about 63 characters fewer (see Figure 5, Left).” |  |
| est_2 | robustness | text | Main treatment effect, potentially with covariates |  |  |  |  |  |  |  | −64.9 | -64.9 | regression_coefficient | outcome_units |  |  | 0.038 |  |  |  | p. 10 ✓ “The main treatment effect remains robust and negative (𝛽 = −64.9, 𝑝 = 0.038).” |  |

*Why est_1 is the main estimate:* the authors lead with this OLS estimate in the text for the main effect

### E2 — In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Character-level edit distance, for doctorate-level.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | text | Joint Wald test for subgroup |  |  |  |  |  |  |  |  |  | mean_difference | outcome_units |  |  | 0.012 |  |  |  | p. 9 ✓ “Authors with doctoral degrees made substantially more edits to AI-generated abstracts (𝑝 = 0.012; joint Wald test), reversing the average effect.” |  |

*Why est_3 is the main estimate:* the only estimate of this subgroup's effect reported

### E3 — In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Character-level edit distance, for undergraduate or master's.

*No estimate mapped.*

### E4 — In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Perceived readability, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | Descriptive comparison of means |  | 67.94 | 22.8 |  | 73.01 | 19.91 |  |  |  | mean_difference | outcome_units |  |  |  |  |  |  | p. 10 ✓ “Authors rate AI-generated abstracts as more readable on average (𝑀 = 73.01, 𝑆𝐷 = 19.91) than those written by humans (𝑀 = 67.94, 𝑆𝐷 = 22.80)” |  |

*Why est_4 is the main estimate:* the descriptive means of perceived readability reported in the text

### E5 — In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Confidence in edits (post-edit), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | text | OLS regression without additional covariates |  |  |  |  |  |  |  | 2.34 | 2.34 | regression_coefficient | outcome_units |  |  | 0.011 |  |  |  | p. 10 ✓ “Authors express consistently higher confidence in their edits on AI-generated abstracts (𝛽 = 2.34, 𝑝 = 0.011 from an OLS) compared to human-generated ones when they remain unaware of the source of the text.” |  |
| est_6 | robustness | text | OLS regression controlling for perceived readability |  |  |  |  |  |  |  | 1.25 | 1.25 | regression_coefficient | outcome_units |  |  | 0.123 |  |  |  | p. 10 ✓ “When we add perceived readability as a covariate, the coefficient on the AI indicator drops by nearly half and becomes statistically insignificant (𝛽 = 1.25, 𝑝 = 0.123)” |  |
| est_7 | robustness | text | OLS regression including demographic controls (gender and education) and perceived readability |  |  |  |  |  |  |  | 2.24 | 2.24 | regression_coefficient | outcome_units |  |  | 0.024 |  |  |  | p. 10 ✓ “Even after including demographic controls (gender and education), perceived readability remains a strong and stable predictor of confidence (𝛽 = 0.19, 𝑝 < 10−9), whereas the AI effect remains modest and only marginally significant (𝛽 = 2.24, 𝑝 = 0.024).” |  |

*Why est_5 is the main estimate:* the initial unconditional OLS regression reported in the text

### E6 — In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Acceptance rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | text | Effect of AI on acceptance probability |  |  |  |  |  |  |  | −0.198 | -0.198 | regression_coefficient | outcome_units |  |  | 0.346 |  |  |  | p. 10 ✓ “We find no difference in acceptance probability (AI: 𝛽 = −0.198, 𝑝 = 0.346), indicating authors are able to bring the abstracts to an acceptable quality when starting from either AI- or human-authored versions when the source is undisclosed.” |  |

*Why est_8 is the main estimate:* the single estimate stated in the text for acceptance probability difference

### E7 — In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Topic-Continuity Index change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | text | Difference between AI-generated and Human-generated in no-disclosure |  |  |  |  |  |  |  | + 0.051 | 0.051 | mean_difference | outcome_units |  |  | 0.0002 |  |  |  | p. 12 ✓ “When editing AI-generated versus Human-generated abstracts without disclosure (Human-noInfo vs. AI-noInfo), authors produced lower TopicContinuity Index (ΔAI −Δ Human =+ 0.051; 𝑝= 0.0002)” |  |

*Why est_9 is the main estimate:* the stated difference in stylistic metric

### E8 — In Editing scientific abstracts, AI-generated, No Info versus Human-written, No Info on Nominalization Density change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | text | Difference between AI-generated and Human-generated in no-disclosure |  |  |  |  |  |  |  | − 0.0036 | -0.0036 | mean_difference | outcome_units |  |  | 0.0007 |  |  |  | p. 13 ✓ “Cyprus Nominalization Density ( ΔAI −Δ Human =− 0.0036; 𝑝= 0.0007” |  |

*Why est_10 is the main estimate:* the stated difference in stylistic metric

### E9 — In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Character-level edit distance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | text | Comparison of edit distance between AI-withInfo and AI-noInfo | 225 | 245.09 | 306.5 | 222 | 210.5 | 228.27 |  |  |  | mean_difference | outcome_units |  |  | 0.176 |  |  |  | p. 10 ✓ “Edits were moderately higher (𝑝 = .176) in the no-information condition (𝑀 = 245.09, 𝑆𝐷 = 306.50, 𝑁 = 225) than when AI origin was disclosed (𝑀 = 210.50, 𝑆𝐷 = 228.27, 𝑁 = 222).” |  |

*Why est_11 is the main estimate:* the comparison of edits for AI origin disclosed versus undisclosed

### E10 — In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Character-level edit distance, for willing to use AI.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | text | Subgroup comparison among those willing to use AI |  |  |  |  |  |  |  |  |  | mean_difference | outcome_units |  |  | 0.03 |  |  |  | p. 11 ✓ “Specifically, participants who reported they would use AI to edit/generate exhibited a lower editing tendency (𝑝 = 0.030) compared when authors who would not (see Figure 6, Middle).” |  |

*Why est_12 is the main estimate:* the stated difference in tendency for this subgroup

### E11 — In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Character-level edit distance, for not willing to use AI.

*No estimate mapped.*

### E12 — In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Original confidence (pre-edit), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | text | Linear model for original confidence under disclosure |  |  |  |  |  |  |  | −0.15 | -0.15 | regression_coefficient | outcome_units |  |  | 0.08 |  |  |  | p. 11 ✓ “Authors show slightly higher original confidence when AI authorship remains undisclosed (𝛽 ≈ −0.15, 𝑝 = .08)” |  |

*Why est_13 is the main estimate:* regression estimate of disclosure for original confidence

### E13 — In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Confidence change, for full sample.

*No estimate mapped.*

### E14 — In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Perceived readability, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | text | Difference in perceived readability from AI authorship disclosure |  |  |  |  |  |  |  |  |  | mean_difference | outcome_units |  |  | 0.06 |  |  |  | p. 11 ✓ “We find disclosure of AI authorship slightly reduces perceived readability (𝑝 = .06)” |  |

*Why est_14 is the main estimate:* the reported p-value for readability reduction upon AI disclosure

### E15 — In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Acceptance rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | text | Comparison of acceptance rates across AI treatments |  | 0.706 |  |  | 0.773 |  |  | −.068 | -0.068 | mean_difference | outcome_units |  |  | 0.081 |  |  |  | p. 12 ✓ “For edited abstracts from AI treatments, acceptance rates are 0.706 in AI-noInfo versus 0.773 in AI-withInfo, indicating a modest increase under disclosure (Δ = −.068, 𝑝 = 0.081).” |  |

*Why est_15 is the main estimate:* the main effect on acceptance rates for AI disclosure

### E16 — In Editing scientific abstracts, AI-generated, With Info versus AI-generated, No Info on Probability that edited abstract is no longer classified as AI, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | text | Difference in classification as non-AI-generated | 225 | 18.0 |  | 225 | 23.0 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 13 ✓ “Authors edited abstracts in the disclosure condition (AI-withInfo) to make the abstract more human-like (23% cases, 𝑁 = 225), i.e., can no longer be classified as AI-generated, as compared to no-disclosure condition (AI-noInfo; 18% cases, 𝑁 = 225), although this difference is not statistically significant.” |  |

*Why est_16 is the main estimate:* the direct proportion text on probability the text is classified as human

### E17 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Character-level edit distance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | text | Significance test for difference in edit distance across AI vs Human when disclosed |  | 247.87 | 294.86 |  | 210.5 | 228.27 |  |  |  | mean_difference | outcome_units |  |  | 0.138 |  | t(410.46) = 1.49 |  | p. 11 ✓ “This difference was, however, not significant, 𝑡(410.46) = 1.49, 𝑝 = .138.” |  |

*Why est_17 is the main estimate:* the statistical test for difference in editing when source info is disclosed

### E18 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Character-level edit distance, for believe others would use GPT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | text | Difference among authors believing others use GPT |  |  |  |  |  |  |  | +193.86 | 193.86 | regression_coefficient | outcome_units |  |  | 0.005 |  |  |  | p. 11 ✓ “First, authors who believe others would use GPT show a larger human-versus-AI difference 𝛽 = +193.86, 𝑝 = 0.005.” |  |

*Why est_18 is the main estimate:* regression on subgroups by belief of others' GPT usage

### E19 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Character-level edit distance, for believe others would not use GPT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | text | Difference among authors believing others would not use GPT |  |  |  |  |  |  |  | −189.80 | -189.8 | regression_coefficient | outcome_units |  |  | 0.028 |  |  |  | p. 11 ✓ “Second, authors who reported they would not use GPT exhibit a smaller human-versus-AI difference 𝛽 = −189.80, 𝑝 = 0.028.” |  |

*Why est_19 is the main estimate:* regression on subgroups by belief of others' GPT usage

### E20 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Original confidence (pre-edit), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | text | Difference in original confidence under disclosure conditions |  |  |  |  |  |  |  |  |  | mean_difference | outcome_units |  |  |  | > .10 |  |  | p. 11 ✓ “With disclosure (Human-withInfo vs. AI-withInfo), neither original confidence nor confidence change differed significantly (𝑝 > .10)” |  |

*Why est_20 is the main estimate:* stated lack of significance between human/AI conditions when disclosed

### E21 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Confidence change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | text | Difference in confidence change under disclosure conditions |  |  |  |  |  |  |  |  |  | mean_difference | outcome_units |  |  |  | > .10 |  |  | p. 11 ✓ “With disclosure (Human-withInfo vs. AI-withInfo), neither original confidence nor confidence change differed significantly (𝑝 > .10)” |  |

*Why est_21 is the main estimate:* stated lack of significance between human/AI conditions when disclosed

### E22 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Acceptance rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | text | Difference in acceptance for Human-withInfo vs AI-withInfo |  | 0.736 |  |  | 0.773 |  |  |  |  | mean_difference | outcome_units |  |  |  |  |  |  | p. 12 ✓ “Keeping disclosure effect constant, comparing acceptance of edited abstracts from Human-withInfo (0.736) versus AI-withInfo (0.773) yields no significant difference.” |  |

*Why est_22 is the main estimate:* descriptive comparison of acceptance across human/AI disclosed

### E23 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Topic-Continuity Index change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | text | Difference in Topic-Continuity Index under disclosure condition |  |  |  |  |  |  |  |  |  | mean_difference | outcome_units |  |  | 0.0032 |  |  |  | p. 13 ✓ “All six metrics show significant changes: Topic-Continuity Index (𝑝 = 0.0032), New-at-End-Score (𝑝 = 0.0032), Passive-Voice Share (𝑝 = 0.021), Initial-Momentum (𝑝 = 0.024), Subject-Onset Distance (𝑝 = 0.036), and Pre-Main-Clause Length (𝑝 = 0.044).” |  |

*Why est_23 is the main estimate:* the p-value for differences in stylist metrics between human and AI when disclosed

### E24 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on New-at-End Score change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | text | Difference in New-at-End Score under disclosure condition |  |  |  |  |  |  |  |  |  | mean_difference | outcome_units |  |  | 0.0032 |  |  |  | p. 13 ✓ “All six metrics show significant changes: Topic-Continuity Index (𝑝 = 0.0032), New-at-End-Score (𝑝 = 0.0032), Passive-Voice Share (𝑝 = 0.021), Initial-Momentum (𝑝 = 0.024), Subject-Onset Distance (𝑝 = 0.036), and Pre-Main-Clause Length (𝑝 = 0.044).” |  |

*Why est_24 is the main estimate:* the p-value for differences in stylist metrics between human and AI when disclosed

### E25 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Passive-Voice Share change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | text | Difference in Passive-Voice Share under disclosure condition |  |  |  |  |  |  |  |  |  | mean_difference | outcome_units |  |  | 0.021 |  |  |  | p. 13 ✓ “All six metrics show significant changes: Topic-Continuity Index (𝑝 = 0.0032), New-at-End-Score (𝑝 = 0.0032), Passive-Voice Share (𝑝 = 0.021), Initial-Momentum (𝑝 = 0.024), Subject-Onset Distance (𝑝 = 0.036), and Pre-Main-Clause Length (𝑝 = 0.044).” |  |

*Why est_25 is the main estimate:* the p-value for differences in stylist metrics between human and AI when disclosed

### E26 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Initial-Momentum change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | text | Difference in Initial-Momentum under disclosure condition |  |  |  |  |  |  |  |  |  | mean_difference | outcome_units |  |  | 0.024 |  |  |  | p. 13 ✓ “All six metrics show significant changes: Topic-Continuity Index (𝑝 = 0.0032), New-at-End-Score (𝑝 = 0.0032), Passive-Voice Share (𝑝 = 0.021), Initial-Momentum (𝑝 = 0.024), Subject-Onset Distance (𝑝 = 0.036), and Pre-Main-Clause Length (𝑝 = 0.044).” |  |

*Why est_26 is the main estimate:* the p-value for differences in stylist metrics between human and AI when disclosed

### E27 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Subject-Onset Distance change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | text | Difference in Subject-Onset Distance under disclosure condition |  |  |  |  |  |  |  |  |  | mean_difference | outcome_units |  |  | 0.036 |  |  |  | p. 13 ✓ “All six metrics show significant changes: Topic-Continuity Index (𝑝 = 0.0032), New-at-End-Score (𝑝 = 0.0032), Passive-Voice Share (𝑝 = 0.021), Initial-Momentum (𝑝 = 0.024), Subject-Onset Distance (𝑝 = 0.036), and Pre-Main-Clause Length (𝑝 = 0.044).” |  |

*Why est_27 is the main estimate:* the p-value for differences in stylist metrics between human and AI when disclosed

### E28 — In Editing scientific abstracts, AI-generated, With Info versus Human-written, With Info on Pre-Main-Clause Length change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | text | Difference in Pre-Main-Clause Length under disclosure condition |  |  |  |  |  |  |  |  |  | mean_difference | outcome_units |  |  | 0.044 |  |  |  | p. 13 ✓ “All six metrics show significant changes: Topic-Continuity Index (𝑝 = 0.0032), New-at-End-Score (𝑝 = 0.0032), Passive-Voice Share (𝑝 = 0.021), Initial-Momentum (𝑝 = 0.024), Subject-Onset Distance (𝑝 = 0.036), and Pre-Main-Clause Length (𝑝 = 0.044).” |  |

*Why est_28 is the main estimate:* the p-value for differences in stylist metrics between human and AI when disclosed

### Estimands without a number

- E3: Text describes the trend for undergraduate or master's students (smaller changes) but prints no numbers or p-values, referring only to Figure 5 which lacks printed numbers.
- E11: Text mentions that among those not willing to use AI, disclosure had little impact, but prints no values.
- E13: Text notes that confidence change did not differ significantly between AI-withInfo and AI-noInfo but provides no numbers.

### Effect estimates in the exhibits that belong to no estimand

- text, Authors make substantially larger edits when they were not told that the abstract was human-written... In contrast, than when source information is disclosed... there emerges a statistically significant difference...: Difference in edit distance between Human-noInfo and Human-withInfo
- text, The acceptance rates remain nearly identical, with no statistical significance, across edited abstracts from human treatments: 0.730 in Human-noInfo versus 0.736 in Human-withInfo...: Difference in acceptance rate between Human-noInfo and Human-withInfo
- text, Authors who claim they could distinguish AI-generated writing made larger edits on average...: Subgroup comparison of edit distance for AI-noInfo by ability to distinguish AI
- text, The effect of AI distinguishability remains positive but becomes statistically insignificant (𝛽 = 97.15, 𝑝 = 0.124)...: Regression coefficient of AI distinguishability on edit distance controlling for covariates
- text, Authors with higher pre-edit confidence tend to make smaller edits (𝛽 = −6.20, 𝑝 = 0.074)...: Regression coefficient of pre-edit confidence on edit distance
- text, perceived readability itself emerges as a strong positive predictor of confidence (𝛽 = 0.22, 𝑝 < 10−18): Regression coefficient of perceived readability on confidence
- text, perceived readability is moderately correlated with confidence (𝑟 = 0.48).: Correlation between perceived readability and confidence
- text, In an auxiliary model using perceived readability as a moderator, higher perceived readability strongly predicts lighter editing (𝑝 < 0.001).: Effect of perceived readability on edit distance
- text, For Human-noInfo vs. Human-withInfo (𝑁 = 444), none of the demographic or AI-perception covariates showed a reliable interaction with disclosure conditions.: Lack of interaction effects for Human-noInfo vs Human-withInfo
- text, readability positively predicts original confidence (𝑝 = .02).: Predictive effect of readability on original confidence
- text, The Sobel test for the indirect effect remains marginal (𝑧 = 1.72, 𝑝 = .085).: Mediation effect of perceived readability
- text, Conclusively, character-level edit distance emerges as a strong predictor of AI detection outcomes (𝑝 < 0.001).: Predictive effect of edit distance on AI detection classification

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 7 ✓) |
| identification_strategy | "random_assignment" (p. 9 ✓) |
| experimental_design | "across_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 297 (p. 7 ✓) |
| preregistered | "yes" (p. 7 ✓) |
| preregistration_id | "AEA RCT Registry: https://doi.org/10.1257/rct.16740-1.0" (p. 7 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 6 ✓) |
| focus_topic | "other" [proposed: human-AI collaboration] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The experiment has 297 authors writing abstracts, and 159 reviewers grading them." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Editing scientific abstracts" |
| task_label | "writing_editing" (p. 2 ✓) |
| soc_major_group | "15" (p. 4 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Participants edit abstracts on a custom platform." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-written, No Info" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "authors" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | 225 (p. 10 ✓) |
| arm_description | "Authors are provided with human-written original abstracts from selected published research papers and are not informed of the source." (p. 9 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-generated, No Info" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "authors" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | 225 (p. 10 ✓) |
| arm_description | "Authors are provided with AI-generated abstracts of the selected published research paper and are not informed of the source." (p. 9 ✓) |
| arm_notes | "" |
| ai_model | "GPT-4o" (p. 5 ✓) |
| ai_role | "human_review" (p. 9 ✓) |
| ai_use_required | "required" (p. 9 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Human-written, With Info" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "authors" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | 219 (p. 10 ✓) |
| arm_description | "Authors are provided with human-written abstracts and are informed that the abstract was written by a human expert." (p. 2 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-generated, With Info" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "authors" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | 222 (p. 10 ✓) |
| arm_description | "Authors are provided with AI-generated abstracts and are informed of the source." (p. 2 ✓) |
| arm_notes | "" |
| ai_model | "GPT-4o" (p. 5 ✓) |
| ai_role | "human_review" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 53 result row(s) (25 reference-arm rows, 50 marked main). Quotes found: 143/143.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Character-level edit distance | full sample |  | reference | ✓ | 225 | 309.98 | 353.4 |  |  |  | text |
| T1 | T1 | C | Character-level edit distance | full sample |  | main | ✓ | 225 | 245.09 | 306.5 | 63 |  |  | text |
| T1 | T1 | C | Character-level edit distance | full sample |  | robustness |  |  |  |  | −64.9 |  | 0.038 | text |
| T1 | C |  | Character-level edit distance | doctorate-level |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Character-level edit distance | doctorate-level |  | main | ✓ |  |  |  |  |  | 0.012 | text |
| T1 | C |  | Perceived readability | full sample |  | reference | ✓ |  | 67.94 | 22.8 |  |  |  | text |
| T1 | T1 | C | Perceived readability | full sample |  | main | ✓ |  | 73.01 | 19.91 |  |  |  | text |
| T1 | C |  | Confidence in edits (post-edit) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Confidence in edits (post-edit) | full sample |  | main | ✓ |  |  |  | 2.34 |  | 0.011 | text |
| T1 | T1 | C | Confidence in edits (post-edit) | full sample |  | robustness |  |  |  |  | 1.25 |  | 0.123 | text |
| T1 | T1 | C | Confidence in edits (post-edit) | full sample |  | robustness |  |  |  |  | 2.24 |  | 0.024 | text |
| T1 | C |  | Acceptance rate | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Acceptance rate | full sample |  | main | ✓ |  |  |  | −0.198 |  | 0.346 | text |
| T1 | C |  | Topic-Continuity Index change | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Topic-Continuity Index change | full sample |  | main | ✓ |  |  |  | + 0.051 |  | 0.0002 | text |
| T1 | C |  | Nominalization Density change | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Nominalization Density change | full sample |  | main | ✓ |  |  |  | − 0.0036 |  | 0.0007 | text |
| T1 | T1 |  | Character-level edit distance | full sample |  | reference | ✓ | 225 | 245.09 | 306.5 |  |  |  | text |
| T1 | T2 | T1 | Character-level edit distance | full sample |  | main | ✓ | 222 | 210.5 | 228.27 |  |  | 0.176 | text |
| T1 | T1 |  | Character-level edit distance | willing to use AI |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Character-level edit distance | willing to use AI |  | main | ✓ |  |  |  |  |  | 0.03 | text |
| T1 | T1 |  | Original confidence (pre-edit) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Original confidence (pre-edit) | full sample |  | main | ✓ |  |  |  | −0.15 |  | 0.08 | text |
| T1 | T1 |  | Perceived readability | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Perceived readability | full sample |  | main | ✓ |  |  |  |  |  | 0.06 | text |
| T1 | T1 |  | Acceptance rate | full sample |  | reference | ✓ |  | 0.706 |  |  |  |  | text |
| T1 | T2 | T1 | Acceptance rate | full sample |  | main | ✓ |  | 0.773 |  | −.068 |  | 0.081 | text |
| T1 | T1 |  | Probability that edited abstract is no longer classified as AI | full sample |  | reference | ✓ | 225 | 18.0 |  |  |  |  | text |
| T1 | T2 | T1 | Probability that edited abstract is no longer classified as AI | full sample |  | main | ✓ | 225 | 23.0 |  |  |  |  | text |
| T1 | C2 |  | Character-level edit distance | full sample |  | reference | ✓ |  | 247.87 | 294.86 |  |  |  | text |
| T1 | T2 | C2 | Character-level edit distance | full sample |  | main | ✓ |  | 210.5 | 228.27 |  |  | 0.138 | text |
| T1 | C2 |  | Character-level edit distance | believe others would use GPT |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Character-level edit distance | believe others would use GPT |  | main | ✓ |  |  |  | +193.86 |  | 0.005 | text |
| T1 | C2 |  | Character-level edit distance | believe others would not use GPT |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Character-level edit distance | believe others would not use GPT |  | main | ✓ |  |  |  | −189.80 |  | 0.028 | text |
| T1 | C2 |  | Original confidence (pre-edit) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Original confidence (pre-edit) | full sample |  | main | ✓ |  |  |  |  |  | > .10 | text |
| T1 | C2 |  | Confidence change | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Confidence change | full sample |  | main | ✓ |  |  |  |  |  | > .10 | text |
| T1 | C2 |  | Acceptance rate | full sample |  | reference | ✓ |  | 0.736 |  |  |  |  | text |
| T1 | T2 | C2 | Acceptance rate | full sample |  | main | ✓ |  | 0.773 |  |  |  |  | text |
| T1 | C2 |  | Topic-Continuity Index change | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Topic-Continuity Index change | full sample |  | main | ✓ |  |  |  |  |  | 0.0032 | text |
| T1 | C2 |  | New-at-End Score change | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | New-at-End Score change | full sample |  | main | ✓ |  |  |  |  |  | 0.0032 | text |
| T1 | C2 |  | Passive-Voice Share change | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Passive-Voice Share change | full sample |  | main | ✓ |  |  |  |  |  | 0.021 | text |
| T1 | C2 |  | Initial-Momentum change | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Initial-Momentum change | full sample |  | main | ✓ |  |  |  |  |  | 0.024 | text |
| T1 | C2 |  | Subject-Onset Distance change | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Subject-Onset Distance change | full sample |  | main | ✓ |  |  |  |  |  | 0.036 | text |
| T1 | C2 |  | Pre-Main-Clause Length change | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Pre-Main-Clause Length change | full sample |  | main | ✓ |  |  |  |  |  | 0.044 | text |

### Checks: 6 failing, 56 warnings

- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 245.09 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 306.5 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 210.5 does not appear in its quote
- **fail** `tasks[0].results[30].stats:sd` number_not_in_quote: sd = 228.27 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 891 exceeds sample_size 297
- **fail** `tasks[0].results[26]` sign_disagrees: effect_value -0.068 has the opposite sign of mean difference 0.067
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 225 is on the cited page but not in the quote
- **warn** `tasks[0].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T1']
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O3
- **info** `estimates[est_2]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_3]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_5]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_6]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_7]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_8]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_9]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_10]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_12]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_13]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_18]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_18]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_19]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_19]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 14 of 14
- estimands: 28 in both runs, 0 only here, 0 only in r2
- estimates: 28 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 32/32
- design cells over 0 runs and the primary: 49 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also other (1)
