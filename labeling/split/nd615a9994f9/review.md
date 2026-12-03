# Split extraction, a trial — Design and Implementation of a Generative AI–Based Digital Art Creation Assistant System (nd615a9994f9)

Four passes run 2026-12-03 05:33 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 63,065 input and 74,803 output tokens, about $1.02. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | System Benchmarking | Benchmarking the proposed AI system against baseline models for latency, style match, and quality. | System components and generated images | p. 5 ✓ “We compare our system to three baselines: a traditional graphics toolchain (manual painting with brush presets), a vanilla Stable Diffusion model with default configuration, and a heavier diffusion model similar to SDXL.” |
| T2 | User Study: Professionals | Professional creators producing concept sketches for character design, environment, and UI mock-up. | 86 professional creators (illustrators, concept artists, and game artists) | p. 5 ✓ “For the professional cohort (n = 86), participants completed two sessions... produce concept sketches for three briefs (character design, environment, and UI mock-up)” |
| T3 | User Study: General Users and Students | General users and students completing simpler tasks such as poster mock-ups and icon designs. | 152 participants with basic digital literacy but no formal art training | p. 5 ✓ “For the general-user cohort (n = 152), tasks were shorter and focused on poster-like compositions and app icons.” |
| T4 | User Study (Pooled) | Pooled over T2 and T3: Evaluation of the system across professional and general users on time, iterations, satisfaction, and learning. | 238 participants (86 professionals and 152 general users) | p. 5 ✓ “Table 4 aggregates key outcomes across both cohorts.” |
| T5 | Ablation Study | Ablation study evaluating style match, latency, and satisfaction on a subset of tasks to test the effects of multi-scale fusion and cross-attention refinement. | System variants and a subset of tasks | p. 6 ✓ “To disentangle the effects of individual components, we conducted an ablation study with three configurations” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | Traditional toolchain | manual painting with brush presets | System components |  |  | p. 5 ✓ “a traditional graphics toolchain (manual painting with brush presets)” |
| C2 | T1 | yes | other_ai | Stable Diffusion baseline | a vanilla Stable Diffusion model with default configuration | System components |  |  | p. 5 ✓ “a vanilla Stable Diffusion model with default configuration” |
| C3 | T1 | yes | other_ai | SDXL-like heavy model | a heavier diffusion model similar to SDXL | System components |  |  | p. 5 ✓ “a heavier diffusion model similar to SDXL” |
| C4 | T1 | yes | other_ai | SANet-like baseline | SANet-like baseline style transfer network | System components |  |  | p. 5 ✓ “Figure 3: Style-transfer match accuracy for SANet-like baseline, attention-enhanced model, and the proposed system, evaluated on 15 curated artistic styles.” |
| C5 | T1 | yes | other_ai | Attention-enhanced model | attention-enhanced model style transfer network | System components |  |  | p. 5 ✓ “Figure 3: Style-transfer match accuracy for SANet-like baseline, attention-enhanced model, and the proposed system, evaluated on 15 curated artistic styles.” |
| T1 | T1 |  |  | Proposed system | the proposed system integrated into one pipeline | System components |  |  | p. 5 ✓ “...and our integrated system.” |
| C6 | T2 | yes | no_ai_prior | Baseline Tools | usual tools | 86 professional creators | 86 | p. 5 ✓ “For the professional cohort (n = 86), participants completed two sessions.” | p. 5 ✓ “In the baseline session, they used their usual tools to produce concept sketches for three briefs” |
| T2 | T2 |  |  | Proposed System | the proposed system integrated into their toolchain | 86 professional creators | 86 | p. 5 ✓ “For the professional cohort (n = 86), participants completed two sessions.” | p. 5 ✓ “In the AI-assisted session, held at least one week later to reduce carry-over effects, they used the proposed system integrated into their toolchain” |
| C7 | T3 | yes | no_ai_prior | Simple design tool and clipart library | simple design tool and clipart library | 152 general users and students | 152 | p. 5 ✓ “For the general-user cohort (n = 152), tasks were shorter and focused on poster-like compositions and app icons.” | p. 5 ✓ “Each participant first performed two tasks with a simple design tool and clipart library” |
| T3 | T3 |  |  | AI assistant | the AI assistant | 152 general users and students | 152 | p. 5 ✓ “For the general-user cohort (n = 152), tasks were shorter and focused on poster-like compositions and app icons.” | p. 5 ✓ “then two tasks with the AI assistant.” |
| C8 | T4 | yes | no_ai_prior | Baseline Tools | baseline tools (usual tools or simple design tool) | 238 participants | 238 | p. 6 ✓ “Table 4: Summary of User Study Outcomes (N = 238)” | p. 6 ✓ “Baseline Tools (Mean ± SD)” |
| T4 | T4 |  |  | Proposed System | the proposed system | 238 participants | 238 | p. 6 ✓ “Table 4: Summary of User Study Outcomes (N = 238)” | p. 6 ✓ “Proposed System (Mean ± SD)” |
| C9 | T5 | yes | other_ai | System without multi-scale feature fusion | system without multi-scale feature fusion | System variants |  |  | p. 6 ✓ “system without multi-scale feature fusion” |
| C10 | T5 | yes | other_ai | System without cross-attention refinement | system without cross-attention refinement | System variants |  |  | p. 6 ✓ “system without cross-attention refinement.” |
| T5 | T5 |  |  | Full system | full system | System variants |  |  | p. 6 ✓ “full system;” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1_1 | Avg. Time per 1024 × 1024 | s | down | performance | duration | productivity_time | output | average generation time for 1024x1024 images | p. 5 ✓ “Metrics include average generation time for 1024×1024 images, style-transfer match, and subjective image quality ratings.” |
| O1_2 | Style Match | % | up | performance | pass_rate | productivity_quality | output | fine-tuning a classifier on style labels and computing perceptual distances | p. 5 ✓ “Style match is measured by fine-tuning a classifier on style labels and by computing perceptual distances between generated images and style exemplars” |
| O1_3 | Mean Quality | scale 1-5 | up | performance | rating | productivity_quality | output | mean quality ratings collected from professional participants on composition, detail, and style coherence | p. 5 ✓ “Mean quality ratings are collected from a subset of professional participants who rate batches of anonymized outputs on composition, detail, and style coherence.” |
| O2_1 | Time to usable draft | min | down | performance | duration | productivity_time | worker | total time to reach a self-declared usable draft | p. 5 ✓ “total time to reach a self-declared “usable draft”;” |
| O2_2 | Number of iterations | count | neutral | behaviour |  | other | worker | images generated or major revisions | p. 5 ✓ “number of iterations (images generated or major revisions);” |
| O2_3 | Satisfaction | 0-100 | up | subjective |  | secondary_outcome | worker | subjective ratings of satisfaction | p. 5 ✓ “subjective ratings of satisfaction, perceived control over style, and perceived learning (for the teaching case).” |
| O2_4 | Perceived control over style | 1-5 | up | subjective |  | secondary_outcome | worker | subjective ratings of perceived control over style | p. 6 ✓ “Perceived control over style (1–5)” |
| O2_5 | Perceived learning | 1-5 | up | subjective |  | secondary_outcome | worker | subjective ratings of perceived learning | p. 6 ✓ “Perceived learning (students only)” |
| O5_1 | Style match | metric | up | performance | pass_rate | productivity_quality | output | measured on a subset of tasks for ablation | p. 6 ✓ “We measured style match, latency, and satisfaction on a subset of tasks.” |
| O5_2 | Latency | s | down | performance | duration | productivity_time | output | measured on a subset of tasks for ablation | p. 6 ✓ “Results are summarized in Figure 5.” |
| O5_3 | Satisfaction | score | up | subjective |  | secondary_outcome | worker | measured on a subset of tasks for ablation | p. 6 ✓ “The ablation confirms that the architectural refinements contribute meaningfully to both objective and subjective metrics, rather than being cosmetic additions.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1_1 | full sample |  | other |  | Table 3 | In System Benchmarking, Proposed system versus Traditional toolchain on Avg. Time per 1024 × 1024. | p. 5 ✓ “We compare our system to three baselines: a traditional graphics toolchain (manual painting with brush presets), a vanilla Stable Diffusion model with default configuration...” |
| E2 | T1 | T1 vs C2 | O1_1 | full sample |  | ai_vs_ai |  | Table 3, Figure 2 | In System Benchmarking, Proposed system versus Stable Diffusion baseline on Avg. Time per 1024 × 1024. | p. 5 ✓ “Table 3 summarizes the system-level metrics.” |
| E3 | T1 | T1 vs C3 | O1_1 | full sample |  | ai_vs_ai |  | Table 3, Figure 2 | In System Benchmarking, Proposed system versus SDXL-like heavy model on Avg. Time per 1024 × 1024. | p. 5 ✓ “Figure 2 visualizes the latency comparison as a bar chart, making clear that the acceleration layer cuts average inference time roughly in half...” |
| E4 | T1 | T1 vs C2 | O1_2 | full sample |  | ai_vs_ai |  | Table 3 | In System Benchmarking, Proposed system versus Stable Diffusion baseline on Style Match. | p. 5 ✓ “Table 3: Quantitative Performance of Generation and Style Transfer” |
| E5 | T1 | T1 vs C3 | O1_2 | full sample |  | ai_vs_ai |  | Table 3 | In System Benchmarking, Proposed system versus SDXL-like heavy model on Style Match. | p. 5 ✓ “These results indicate that the enhanced architecture not only improves throughput but also provides more reliable style control.” |
| E6 | T1 | T1 vs C4 | O1_2 | full sample |  | ai_vs_ai |  | Figure 3 | In System Benchmarking, Proposed system versus SANet-like baseline on Style Match. | p. 5 ✓ “Figure 3 plots style match accuracy across three model configurations: a baseline style transfer network, a stronger attention-based variant, and our integrated system.” |
| E7 | T1 | T1 vs C5 | O1_2 | full sample |  | ai_vs_ai |  | Figure 3 | In System Benchmarking, Proposed system versus Attention-enhanced model on Style Match. | p. 5 ✓ “Figure 3: Style-transfer match accuracy for SANet-like baseline, attention-enhanced model, and the proposed system, evaluated on 15 curated artistic styles.” |
| E8 | T1 | T1 vs C | O1_3 | full sample |  | other |  | Table 3 | In System Benchmarking, Proposed system versus Traditional toolchain on Mean Quality. | p. 5 ✓ “Mean quality ratings are collected from a subset of professional participants who rate batches of anonymized outputs on composition, detail, and style coherence.” |
| E9 | T1 | T1 vs C2 | O1_3 | full sample |  | ai_vs_ai |  | Table 3 | In System Benchmarking, Proposed system versus Stable Diffusion baseline on Mean Quality. | p. 5 ✓ “Table 3: Quantitative Performance of Generation and Style Transfer columns: Method \| Avg. Time per 1024 ×1024 (s) \| Style Match (%) \| Mean Quality (1–5)” |
| E10 | T1 | T1 vs C3 | O1_3 | full sample |  | ai_vs_ai |  | Table 3 | In System Benchmarking, Proposed system versus SDXL-like heavy model on Mean Quality. | p. 5 ✓ “Table 3: Quantitative Performance of Generation and Style Transfer rows: Traditional toolchain; Stable Diffusion baseline; SDXL-like heavy model; Proposed system (ours)” |
| E11 | T2 | T2 vs C6 | O2_1 | full sample |  | pre_vs_post |  | Figure 4 | In User Study: Professionals, Proposed System versus Baseline Tools on Time to usable draft. | p. 6 ✓ “Figure 4 presents a side-by-side bar chart comparing efficiency gains and satisfaction between professional and general users.” |
| E12 | T2 | T2 vs C6 | O2_3 | full sample |  | pre_vs_post |  | Figure 4 | In User Study: Professionals, Proposed System versus Baseline Tools on Satisfaction. | p. 6 ✓ “Figure 4: User study outcomes for professional creators (n = 86) and general users (n = 152).” |
| E13 | T2 | T2 vs C6 | O2_2 | full sample |  | pre_vs_post |  |  | In User Study: Professionals, Proposed System versus Baseline Tools on Number of iterations. | p. 5 ✓ “For the professional cohort (n = 86), participants completed two sessions.” |
| E14 | T2 | T2 vs C6 | O2_4 | full sample |  | pre_vs_post |  |  | In User Study: Professionals, Proposed System versus Baseline Tools on Perceived control over style. | p. 5 ✓ “In the baseline session, they used their usual tools to produce concept sketches for three briefs (character design, environment, and UI mock-up), each with a 40-minute time limit.” |
| E15 | T3 | T3 vs C7 | O2_1 | full sample |  | pre_vs_post |  | Figure 4 | In User Study: General Users and Students, AI assistant versus Simple design tool and clipart library on Time to usable draft. | p. 5 ✓ “For the general-user cohort (n = 152), tasks were shorter and focused on poster-like compositions and app icons.” |
| E16 | T3 | T3 vs C7 | O2_3 | full sample |  | pre_vs_post |  | Figure 4 | In User Study: General Users and Students, AI assistant versus Simple design tool and clipart library on Satisfaction. | p. 5 ✓ “Each participant first performed two tasks with a simple design tool and clipart library, then two tasks with the AI assistant.” |
| E17 | T3 | T3 vs C7 | O2_2 | full sample |  | pre_vs_post |  |  | In User Study: General Users and Students, AI assistant versus Simple design tool and clipart library on Number of iterations. | p. 5 ✓ “In both cohorts, we measured: total time to reach a self-declared “usable draft”; number of iterations (images generated or major revisions);” |
| E18 | T3 | T3 vs C7 | O2_4 | full sample |  | pre_vs_post |  |  | In User Study: General Users and Students, AI assistant versus Simple design tool and clipart library on Perceived control over style. | p. 5 ✓ “...and subjective ratings of satisfaction, perceived control over style, and perceived learning (for the teaching case).” |
| E19 | T4 | T4 vs C8 | O2_1 | full sample |  | pre_vs_post |  | Table 4 | In User Study (Pooled), Proposed System versus Baseline Tools on Time to usable draft. | p. 5 ✓ “Table 4 aggregates key outcomes across both cohorts.” |
| E20 | T4 | T4 vs C8 | O2_2 | full sample |  | pre_vs_post |  | Table 4 | In User Study (Pooled), Proposed System versus Baseline Tools on Number of iterations. | p. 6 ✓ “Table 4: Summary of User Study Outcomes (N = 238)” |
| E21 | T4 | T4 vs C8 | O2_3 | full sample |  | pre_vs_post |  | Table 4 | In User Study (Pooled), Proposed System versus Baseline Tools on Satisfaction. | p. 6 ✓ “Users achieved usable drafts in roughly two-thirds of the time required with their prior tools, while reporting higher satisfaction and perceived control over style.” |
| E22 | T4 | T4 vs C8 | O2_4 | full sample |  | pre_vs_post |  | Table 4 | In User Study (Pooled), Proposed System versus Baseline Tools on Perceived control over style. | p. 6 ✓ “Third, users perceive greater control over style and report higher satisfaction, especially when the interface exposes clear, interpretable controls and keeps manual editing in the loop.” |
| E23 | T4 | T4 vs C8 | O2_5 | students only |  | pre_vs_post |  | Table 4 | In User Study (Pooled), Proposed System versus Baseline Tools on Perceived learning, for students only. | p. 6 ✓ “Table 4: Summary of User Study Outcomes (N = 238) rows: Time to usable draft (min); Number of iterations; Satisfaction (0–100); Perceived control over style (1–5); Perceived learning (students only)” |
| E24 | T5 | T5 vs C9 | O5_1 | full sample |  | ai_variant |  | Figure 5 | In Ablation Study, Full system versus System without multi-scale feature fusion on Style match. | p. 6 ✓ “To disentangle the effects of individual components, we conducted an ablation study with three configurations: 1. full system;” |
| E25 | T5 | T5 vs C10 | O5_1 | full sample |  | ai_variant |  | Figure 5 | In Ablation Study, Full system versus System without cross-attention refinement on Style match. | p. 6 ✓ “...2. system without multi-scale feature fusion; and 3. system without cross-attention refinement.” |
| E26 | T5 | T5 vs C9 | O5_2 | full sample |  | ai_variant |  | Figure 5 | In Ablation Study, Full system versus System without multi-scale feature fusion on Latency. | p. 6 ✓ “We measured style match, latency, and satisfaction on a subset of tasks.” |
| E27 | T5 | T5 vs C10 | O5_2 | full sample |  | ai_variant |  | Figure 5 | In Ablation Study, Full system versus System without cross-attention refinement on Latency. | p. 6 ✓ “Results are summarized in Figure 5.” |
| E28 | T5 | T5 vs C9 | O5_3 | full sample |  | ai_variant |  | Figure 5 | In Ablation Study, Full system versus System without multi-scale feature fusion on Satisfaction. | p. 6 ✓ “Figure 5: Ablation study of multi-scale fusion and cross-attention refinement.” |
| E29 | T5 | T5 vs C10 | O5_3 | full sample |  | ai_variant |  | Figure 5 | In Ablation Study, Full system versus System without cross-attention refinement on Satisfaction. | p. 6 ✓ “The ablation confirms that the architectural refinements contribute meaningfully to both objective and subjective metrics, rather than being cosmetic additions.” |

## b. The exhibits as printed

### Table 1 (p. 4) — Table 1: Module-Level Design of the Digital Art Creation Assistant

Cells found on the page: 0/0 (empty).

| Module | Main Input | Main Output | Key Functions |
|---|---|---|---|
| Prompt & Context Intake | Text prompt, tags, project metadata | Normalized prompt representation | Prompt cleaning, stop-word removal, tagging |
| Asset Inputs | Sketches, reference images | Image embeddings | Image encoding, content masks |
| Style Bank & Retrieval | Style labels, tags | Style embeddings, examples | Style profile lookup and ranking |
| Stable Diffusion Core | Latents, text and style embeddings | Latent image samples | Conditional denoising with cross-attention |
| Style Transfer Layer | Intermediate features, style embeddings | Stylized features | Attention-based feature modulation |
| Asset Optimization | Generated images | Optimized images | Upscaling, denoising, palette, text enhancement |
| Safety & Content Filters | Optimized images | Filtered/flagged images | NSFW detection, watermarking |
| Creator UI | Images, metadata, logs | User actions, feedback logs | Browsing, comparison, versioning, export |

### Table 2 (p. 4) — Table 2: Teaching Implementation Plan for the AI-Assisted Module

Cells found on the page: 7/7 (table_cells).

| Week | Focus | In-Class Activities | Out-of-Class Tasks | System Use in Experimental Group |
|---|---|---|---|---|
| 1 | Prompt and style awareness | Lecture on prompts and style families; live demo | Collect style references; write 10 prompts | Prompt panel and style bank exploration |
| 2 | Style transfer and iteration | Guided style transfer exercises; group critique | Produce 6–8 style variations from 2 prompts | Text-to-image, style sliders, iteration panel |
| 3 | Composition and storytelling | Lecture on framing; iteration on a chosen narrative | Refine 2–3 scenes with different compositions | Image-to-image, composition variants |
| 4 | Integration and reflection | Critique session; discussion on authorship and ethics | Final piece combining AI and manual painting | Asset export; layered editing in painting SW |

### Table 3 (p. 5) — Table 3: Quantitative Performance of Generation and Style Transfer

Cells found on the page: 11/11 (table_cells).

| Method | Avg. Time per 1024 ×1024 (s) | Style Match (%) | Mean Quality (1–5) |
|---|---|---|---|
| Traditional toolchain | 2.10 (brush preset render) | – | 3.8 |
| Stable Diffusion baseline | 1.50 | 88.2 | 4.1 |
| SDXL-like heavy model | 1.60 | 90.0 | 4.3 |
| Proposed system (ours) | 0.78 | 93.1 | 4.5 |

### Table 4 (p. 6) — Table 4: Summary of User Study Outcomes (N = 238)

Cells found on the page: 17/17 (table_cells).

| Measure | Baseline Tools (Mean ± SD) | Proposed System (Mean ± SD) | Relative Change |
|---|---|---|---|
| Time to usable draft (min) | 46.3 ± 11.2 | 30.4 ± 9.1 | −34.4% |
| Number of iterations | 7.1 ± 3.0 | 12.5 ± 4.6 | +76.1% |
| Satisfaction (0–100) | 73.1 ± 10.5 | 88.6 ± 7.9 | +21.2% |
| Perceived control over style (1–5) | 3.1 ± 0.8 | 4.2 ± 0.7 | +35.5% |
| Perceived learning (students only) | 3.4 ± 0.9 | 4.3 ± 0.6 | +26.5% |

### Figure 1 (p. 3) — Figure 1: System architecture and path framework of the generative AI–assisted digital art creation assistant.

Flowchart of the system architecture and path framework without quantitative data.

### Figure 2 (p. 5) — Figure 2: Stable Diffusion baseline, SDXL-like model, and the proposed system.

Bar chart comparing latency models, missing explicitly readable printed data points.

### Figure 3 (p. 5) — Figure 3: Style-transfer match accuracy for SANet-like baseline, attention-enhanced model, and the proposed system, evaluated on 15 curated artistic styles.

Chart displaying style-transfer match accuracy, missing explicitly readable printed data points.

### Figure 4 (p. 6) — Figure 4: User study outcomes for professional creators (n = 86) and general users (n = 152).

Bar chart comparing user study outcomes, with sample sizes specified in the caption.

| label | value |
|---|---|
| professional creators | n = 86 |
| general users | n = 152 |

Numbers found on the page: 2/2.

### Figure 5 (p. 6) — Figure 5: Ablation study of multi-scale fusion and cross-attention refinement.

Charts presenting the ablation study results on style match, latency, and satisfaction, without explicitly readable printed data points.

### Numbers stated in the text

- p. 2 ✓ “A curated style bank exposes 15 representative artistic styles with interpretable controls, allowing creators to mix and adjust styles without modifying the underlying model.” — number of curated artistic styles exposed by the style bank
- p. 2 ✓ “Third, we report an empirical evaluation involving 86 professional creators and 152 general users, showing that the system improves creation efficiency, increases the number of stylistic variations explored, and yields high satisfaction while maintaining a sense of human authorship [7], [8], [12], [15].” — sample size of the empirical evaluation
- p. 3 ✓ “A style bank stores 15 curated style profiles (e.g., watercolor, cel shading, concept art, comic ink, low-poly).” — number of curated style profiles stored
- p. 4 ✓ “The course runs for 16 weeks; the AI-supported module spans four weeks in the middle of the semester and focuses on style exploration and visual storytelling rather than technical mastery of the model.” — duration of the course and the AI-supported module
- p. 5 ✓ “We recruit 86 professional creators (illustrators, concept artists, and game artists) who complete a set of timed tasks, alternating between their usual workflows and the proposed system.” — sample size of professional creators recruited for the user study
- p. 5 ✓ “We recruit 152 participants with basic digital literacy but no formal art training.” — sample size of general users recruited for the user study
- p. 5 ✓ “All experiments run on the same hardware configuration (single modern GPU with 16 GB VRAM) to ensure fair latency comparisons.” — VRAM specification of the GPU used for experiments
- p. 5 ✓ “For the professional cohort (n = 86), participants completed two sessions.” — sample size of the professional cohort
- p. 5 ✓ “In the baseline session, they used their usual tools to produce concept sketches for three briefs (character design, environment, and UI mock-up), each with a 40-minute time limit.” — number of briefs and time limit per brief in the baseline session
- p. 5 ✓ “For the general-user cohort (n = 152), tasks were shorter and focused on poster-like compositions and app icons.” — sample size of the general-user cohort
- p. 6 ✓ “Empirical evaluation with 86 professional creators and 152 gen-eral users demonstrated the practical impact of the system.” — sample size of the empirical evaluation
- p. 6 ✓ “On the system side, the enhanced architecture supports 15 curated artistic styles with a style-match accuracy of 93.1% and an average generation time of 0.78 s for 1024 ×1024 images.” — system performance metrics including number of styles, match accuracy, and generation time
- p. 6 ✓ “On the human side, users achieved usable drafts in roughly two-thirds of the time required with their prior tools, while reporting higher satisfaction and perceived control over style.” — fraction of time required to achieve usable drafts compared to prior tools

## c. The estimates mapped to the estimands

### E1 — In System Benchmarking, Proposed system versus Traditional toolchain on Avg. Time per 1024 × 1024.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | Table 3, col Avg. Time per 1024 ×1024 (s), row Traditional toolchain | Per-arm levels |  | 2.1 |  |  | 0.78 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Traditional toolchain \| 2.10 (brush preset render) \| – \| 3.8” |  |

*Why est_E1_1 is the main estimate:* Main system evaluation benchmarking

### E2 — In System Benchmarking, Proposed system versus Stable Diffusion baseline on Avg. Time per 1024 × 1024.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table 3, col Avg. Time per 1024 ×1024 (s), row Stable Diffusion baseline | Per-arm levels |  | 1.5 |  |  | 0.78 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Stable Diffusion baseline \| 1.50 \| 88.2 \| 4.1” |  |

*Why est_E2_1 is the main estimate:* Main system evaluation benchmarking

### E3 — In System Benchmarking, Proposed system versus SDXL-like heavy model on Avg. Time per 1024 × 1024.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | Table 3, col Avg. Time per 1024 ×1024 (s), row SDXL-like heavy model | Per-arm levels |  | 1.6 |  |  | 0.78 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “SDXL-like heavy model \| 1.60 \| 90.0 \| 4.3” |  |

*Why est_E3_1 is the main estimate:* Main system evaluation benchmarking

### E4 — In System Benchmarking, Proposed system versus Stable Diffusion baseline on Style Match.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table 3, col Style Match (%), row Stable Diffusion baseline | Per-arm levels |  | 88.2 |  |  | 93.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Stable Diffusion baseline \| 1.50 \| 88.2 \| 4.1” |  |

*Why est_E4_1 is the main estimate:* Main system evaluation benchmarking

### E5 — In System Benchmarking, Proposed system versus SDXL-like heavy model on Style Match.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 3, col Style Match (%), row SDXL-like heavy model | Per-arm levels |  | 90.0 |  |  | 93.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “SDXL-like heavy model \| 1.60 \| 90.0 \| 4.3” |  |

*Why est_E5_1 is the main estimate:* Main system evaluation benchmarking

### E6 — In System Benchmarking, Proposed system versus SANet-like baseline on Style Match.

*No estimate mapped.*

### E7 — In System Benchmarking, Proposed system versus Attention-enhanced model on Style Match.

*No estimate mapped.*

### E8 — In System Benchmarking, Proposed system versus Traditional toolchain on Mean Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table 3, col Mean Quality (1–5), row Traditional toolchain | Per-arm levels |  | 3.8 |  |  | 4.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Traditional toolchain \| 2.10 (brush preset render) \| – \| 3.8” |  |

*Why est_E8_1 is the main estimate:* Main system evaluation benchmarking

### E9 — In System Benchmarking, Proposed system versus Stable Diffusion baseline on Mean Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_1 | main | Table 3, col Mean Quality (1–5), row Stable Diffusion baseline | Per-arm levels |  | 4.1 |  |  | 4.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Stable Diffusion baseline \| 1.50 \| 88.2 \| 4.1” |  |

*Why est_E9_1 is the main estimate:* Main system evaluation benchmarking

### E10 — In System Benchmarking, Proposed system versus SDXL-like heavy model on Mean Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | Table 3, col Mean Quality (1–5), row SDXL-like heavy model | Per-arm levels |  | 4.3 |  |  | 4.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “SDXL-like heavy model \| 1.60 \| 90.0 \| 4.3” |  |

*Why est_E10_1 is the main estimate:* Main system evaluation benchmarking

### E11 — In User Study: Professionals, Proposed System versus Baseline Tools on Time to usable draft.

*No estimate mapped.*

### E12 — In User Study: Professionals, Proposed System versus Baseline Tools on Satisfaction.

*No estimate mapped.*

### E13 — In User Study: Professionals, Proposed System versus Baseline Tools on Number of iterations.

*No estimate mapped.*

### E14 — In User Study: Professionals, Proposed System versus Baseline Tools on Perceived control over style.

*No estimate mapped.*

### E15 — In User Study: General Users and Students, AI assistant versus Simple design tool and clipart library on Time to usable draft.

*No estimate mapped.*

### E16 — In User Study: General Users and Students, AI assistant versus Simple design tool and clipart library on Satisfaction.

*No estimate mapped.*

### E17 — In User Study: General Users and Students, AI assistant versus Simple design tool and clipart library on Number of iterations.

*No estimate mapped.*

### E18 — In User Study: General Users and Students, AI assistant versus Simple design tool and clipart library on Perceived control over style.

*No estimate mapped.*

### E19 — In User Study (Pooled), Proposed System versus Baseline Tools on Time to usable draft.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | Table 4, col Relative Change, row Time to usable draft (min) | Relative change across arms |  | 46.3 | 11.2 |  | 30.4 | 9.1 | 238 | −34.4% | -34.4 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Time to usable draft (min) \| 46.3 ± 11.2 \| 30.4 ± 9.1 \| −34.4%” |  |

*Why est_E19_1 is the main estimate:* Main user study outcome

### E20 — In User Study (Pooled), Proposed System versus Baseline Tools on Number of iterations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | Table 4, col Relative Change, row Number of iterations | Relative change across arms |  | 7.1 | 3.0 |  | 12.5 | 4.6 | 238 | +76.1% | 76.1 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Number of iterations \| 7.1 ± 3.0 \| 12.5 ± 4.6 \| +76.1%” |  |

*Why est_E20_1 is the main estimate:* Main user study outcome

### E21 — In User Study (Pooled), Proposed System versus Baseline Tools on Satisfaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | Table 4, col Relative Change, row Satisfaction (0–100) | Relative change across arms |  | 73.1 | 10.5 |  | 88.6 | 7.9 | 238 | +21.2% | 21.2 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Satisfaction (0–100) \| 73.1 ± 10.5 \| 88.6 ± 7.9 \| +21.2%” |  |

*Why est_E21_1 is the main estimate:* Main user study outcome

### E22 — In User Study (Pooled), Proposed System versus Baseline Tools on Perceived control over style.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | Table 4, col Relative Change, row Perceived control over style (1–5) | Relative change across arms |  | 3.1 | 0.8 |  | 4.2 | 0.7 | 238 | +35.5% | 35.5 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Perceived control over style (1–5) \| 3.1 ± 0.8 \| 4.2 ± 0.7 \| +35.5%” |  |

*Why est_E22_1 is the main estimate:* Main user study outcome

### E23 — In User Study (Pooled), Proposed System versus Baseline Tools on Perceived learning, for students only.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_1 | main | Table 4, col Relative Change, row Perceived learning (students only) | Relative change across arms |  | 3.4 | 0.9 |  | 4.3 | 0.6 | 238 | +26.5% | 26.5 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Perceived learning (students only) \| 3.4 ± 0.9 \| 4.3 ± 0.6 \| +26.5%” |  |

*Why est_E23_1 is the main estimate:* Main user study outcome

### E24 — In Ablation Study, Full system versus System without multi-scale feature fusion on Style match.

*No estimate mapped.*

### E25 — In Ablation Study, Full system versus System without cross-attention refinement on Style match.

*No estimate mapped.*

### E26 — In Ablation Study, Full system versus System without multi-scale feature fusion on Latency.

*No estimate mapped.*

### E27 — In Ablation Study, Full system versus System without cross-attention refinement on Latency.

*No estimate mapped.*

### E28 — In Ablation Study, Full system versus System without multi-scale feature fusion on Satisfaction.

*No estimate mapped.*

### E29 — In Ablation Study, Full system versus System without cross-attention refinement on Satisfaction.

*No estimate mapped.*

### Estimands without a number

- E6: Figure 3 plots style match accuracy but lacks explicitly readable printed data points
- E7: Figure 3 plots style match accuracy but lacks explicitly readable printed data points
- E11: Figure 4 presents user study outcomes for professional creators but lacks readable data points
- E12: Figure 4 presents user study outcomes for professional creators but lacks readable data points
- E13: No specific exhibit or text number presents the separate effect for professional creators on iterations
- E14: No specific exhibit or text number presents the separate effect for professional creators on perceived control over style
- E15: Figure 4 presents user study outcomes for general users but lacks readable data points
- E16: Figure 4 presents user study outcomes for general users but lacks readable data points
- E17: No specific exhibit or text number presents the separate effect for general users on iterations
- E18: No specific exhibit or text number presents the separate effect for general users on perceived control over style
- E24: Figure 5 presents ablation study results without readable data points
- E25: Figure 5 presents ablation study results without readable data points
- E26: Figure 5 presents ablation study results without readable data points
- E27: Figure 5 presents ablation study results without readable data points
- E28: Figure 5 presents ablation study results without readable data points
- E29: Figure 5 presents ablation study results without readable data points

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "quasi_experiment" (p. 5 ✓) |
| identification_strategy | "pre_post" (p. 5 ✓) |
| experimental_design | "within_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 238 (p. 6 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 6 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | "The paper includes system benchmarking, an ablation study, a classroom teaching case, and empirical user studies with professionals and general users." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "System Benchmarking" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "System benchmarking comparing AI configurations on latency, style match, and quality." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Traditional toolchain" |
| is_baseline | true |
| control_type | "other" (p. 5 ✓) |
| sample_population | "System components and generated images" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "manual painting with brush presets" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Stable Diffusion baseline" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "System components and generated images" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "a vanilla Stable Diffusion model with default configuration" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Stable Diffusion" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "SDXL-like heavy model" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "System components and generated images" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "a heavier diffusion model similar to SDXL" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "diffusion model similar to SDXL" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "SANet-like baseline" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "System components and generated images" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "SANet-like baseline style transfer network" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "baseline style transfer network" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Attention-enhanced model" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "System components and generated images" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "attention-enhanced model style transfer network" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "attention-enhanced model" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Proposed system" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "System components and generated images" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "the proposed system integrated into one pipeline" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "generative AI–based digital art creation assistant system" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "User Study: Professionals" |
| task_label | null |
| soc_major_group | "27" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Bundle of three design briefs." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Baseline Tools" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "professional creators (illustrators, concept artists, and game artists)" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 86 (p. 5 ✓) |
| arm_description | "usual tools" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Proposed System" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "professional creators (illustrators, concept artists, and game artists)" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 86 (p. 5 ✓) |
| arm_description | "the proposed system integrated into their toolchain" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "generative AI–based digital art creation assistant system" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "User Study: General Users and Students" |
| task_label | null |
| soc_major_group | "27" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Bundle of two simpler tasks." |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Simple design tool and clipart library" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "participants with basic digital literacy but no formal art training" (p. 5 ✓) |
| sample_population_type | "general_population" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 152 (p. 5 ✓) |
| arm_description | "simple design tool and clipart library" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI assistant" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "participants with basic digital literacy but no formal art training" (p. 5 ✓) |
| sample_population_type | "general_population" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 152 (p. 5 ✓) |
| arm_description | "the AI assistant" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "generative AI–based digital art creation assistant system" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "User Study (Pooled)" |
| task_label | null |
| soc_major_group | "27" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Pooled outcomes for both professional and general users." |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Baseline Tools" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "professional creators and general users" (p. 6 ✓) |
| sample_population_type | "general_population" (p. 6 ✓) |
| sample_expertise | "mixed" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 238 (p. 6 ✓) |
| arm_description | "baseline tools (usual tools or simple design tool)" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Proposed System" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "professional creators and general users" (p. 6 ✓) |
| sample_population_type | "general_population" (p. 6 ✓) |
| sample_expertise | "mixed" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 238 (p. 6 ✓) |
| arm_description | "the proposed system" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "generative AI–based digital art creation assistant system" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Ablation Study" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Ablation study on a subset of tasks." |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "System without multi-scale feature fusion" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "System variants and a subset of tasks" (p. 6 ✓) |
| sample_population_type | "ai_alone" (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "system without multi-scale feature fusion" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "system without multi-scale feature fusion" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C10**

| field | value |
|---|---|
| arm_id | "C10" |
| arm_label | "System without cross-attention refinement" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "System variants and a subset of tasks" (p. 6 ✓) |
| sample_population_type | "ai_alone" (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "system without cross-attention refinement" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "system without cross-attention refinement" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Full system" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "System variants and a subset of tasks" (p. 6 ✓) |
| sample_population_type | "ai_alone" (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "full system" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "generative AI–based digital art creation assistant system" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

5 task(s), 15 arm(s), 26 result row(s) (13 reference-arm rows, 26 marked main). Quotes found: 254/254.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Avg. Time per 1024 × 1024 | full sample |  | reference | ✓ |  | 2.1 |  |  |  |  | Table 3, col Avg. Time per 1024 ×1024 (s), row Traditional toolchain |
| T1 | T1 | C | Avg. Time per 1024 × 1024 | full sample |  | main | ✓ |  | 0.78 |  |  |  |  | Table 3, col Avg. Time per 1024 ×1024 (s), row Traditional toolchain |
| T1 | C2 |  | Avg. Time per 1024 × 1024 | full sample |  | reference | ✓ |  | 1.5 |  |  |  |  | Table 3, col Avg. Time per 1024 ×1024 (s), row Stable Diffusion baseline |
| T1 | T1 | C2 | Avg. Time per 1024 × 1024 | full sample |  | main | ✓ |  | 0.78 |  |  |  |  | Table 3, col Avg. Time per 1024 ×1024 (s), row Stable Diffusion baseline |
| T1 | C3 |  | Avg. Time per 1024 × 1024 | full sample |  | reference | ✓ |  | 1.6 |  |  |  |  | Table 3, col Avg. Time per 1024 ×1024 (s), row SDXL-like heavy model |
| T1 | T1 | C3 | Avg. Time per 1024 × 1024 | full sample |  | main | ✓ |  | 0.78 |  |  |  |  | Table 3, col Avg. Time per 1024 ×1024 (s), row SDXL-like heavy model |
| T1 | C2 |  | Style Match | full sample |  | reference | ✓ |  | 88.2 |  |  |  |  | Table 3, col Style Match (%), row Stable Diffusion baseline |
| T1 | T1 | C2 | Style Match | full sample |  | main | ✓ |  | 93.1 |  |  |  |  | Table 3, col Style Match (%), row Stable Diffusion baseline |
| T1 | C3 |  | Style Match | full sample |  | reference | ✓ |  | 90.0 |  |  |  |  | Table 3, col Style Match (%), row SDXL-like heavy model |
| T1 | T1 | C3 | Style Match | full sample |  | main | ✓ |  | 93.1 |  |  |  |  | Table 3, col Style Match (%), row SDXL-like heavy model |
| T1 | C |  | Mean Quality | full sample |  | reference | ✓ |  | 3.8 |  |  |  |  | Table 3, col Mean Quality (1–5), row Traditional toolchain |
| T1 | T1 | C | Mean Quality | full sample |  | main | ✓ |  | 4.5 |  |  |  |  | Table 3, col Mean Quality (1–5), row Traditional toolchain |
| T1 | C2 |  | Mean Quality | full sample |  | reference | ✓ |  | 4.1 |  |  |  |  | Table 3, col Mean Quality (1–5), row Stable Diffusion baseline |
| T1 | T1 | C2 | Mean Quality | full sample |  | main | ✓ |  | 4.5 |  |  |  |  | Table 3, col Mean Quality (1–5), row Stable Diffusion baseline |
| T1 | C3 |  | Mean Quality | full sample |  | reference | ✓ |  | 4.3 |  |  |  |  | Table 3, col Mean Quality (1–5), row SDXL-like heavy model |
| T1 | T1 | C3 | Mean Quality | full sample |  | main | ✓ |  | 4.5 |  |  |  |  | Table 3, col Mean Quality (1–5), row SDXL-like heavy model |
| T4 | C8 |  | Time to usable draft | full sample |  | reference | ✓ |  | 46.3 | 11.2 |  |  |  | Table 4, col Relative Change, row Time to usable draft (min) |
| T4 | T4 | C8 | Time to usable draft | full sample |  | main | ✓ |  | 30.4 | 9.1 | −34.4% |  |  | Table 4, col Relative Change, row Time to usable draft (min) |
| T4 | C8 |  | Number of iterations | full sample |  | reference | ✓ |  | 7.1 | 3.0 |  |  |  | Table 4, col Relative Change, row Number of iterations |
| T4 | T4 | C8 | Number of iterations | full sample |  | main | ✓ |  | 12.5 | 4.6 | +76.1% |  |  | Table 4, col Relative Change, row Number of iterations |
| T4 | C8 |  | Satisfaction | full sample |  | reference | ✓ |  | 73.1 | 10.5 |  |  |  | Table 4, col Relative Change, row Satisfaction (0–100) |
| T4 | T4 | C8 | Satisfaction | full sample |  | main | ✓ |  | 88.6 | 7.9 | +21.2% |  |  | Table 4, col Relative Change, row Satisfaction (0–100) |
| T4 | C8 |  | Perceived control over style | full sample |  | reference | ✓ |  | 3.1 | 0.8 |  |  |  | Table 4, col Relative Change, row Perceived control over style (1–5) |
| T4 | T4 | C8 | Perceived control over style | full sample |  | main | ✓ |  | 4.2 | 0.7 | +35.5% |  |  | Table 4, col Relative Change, row Perceived control over style (1–5) |
| T4 | C8 |  | Perceived learning | students only |  | reference | ✓ |  | 3.4 | 0.9 |  |  |  | Table 4, col Relative Change, row Perceived learning (students only) |
| T4 | T4 | C8 | Perceived learning | students only |  | main | ✓ |  | 4.3 | 0.6 | +26.5% |  |  | Table 4, col Relative Change, row Perceived learning (students only) |

### Checks: 8 failing, 22 warnings

- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 0.78 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 0.78 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 0.78 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 93.1 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 93.1 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 4.5 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 4.5 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 4.5 does not appear in its quote
- **warn** `tasks[3].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 238 is on the cited page but not in the quote
- **warn** `tasks[3].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 238 is on the cited page but not in the quote
- **warn** `tasks[3].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 238 is on the cited page but not in the quote
- **warn** `tasks[3].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 238 is on the cited page but not in the quote
- **warn** `tasks[3].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 238 is on the cited page but not in the quote
- **warn** `tasks[0].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `estimates[est_E1_1]` number_not_in_source_row: mean_treat = 0.78 is not in the cited row “Traditional toolchain” nor its SE row
- **warn** `estimates[est_E2_1]` number_not_in_source_row: mean_treat = 0.78 is not in the cited row “Stable Diffusion baseline” nor its SE row
- **warn** `estimates[est_E3_1]` number_not_in_source_row: mean_treat = 0.78 is not in the cited row “SDXL-like heavy model” nor its SE row
- **warn** `estimates[est_E4_1]` number_not_in_source_row: mean_treat = 93.1 is not in the cited row “Stable Diffusion baseline” nor its SE row
- **warn** `estimates[est_E5_1]` number_not_in_source_row: mean_treat = 93.1 is not in the cited row “SDXL-like heavy model” nor its SE row
- **warn** `estimates[est_E8_1]` number_not_in_source_row: mean_treat = 4.5 is not in the cited row “Traditional toolchain” nor its SE row
- **warn** `estimates[est_E9_1]` number_not_in_source_row: mean_treat = 4.5 is not in the cited row “Stable Diffusion baseline” nor its SE row
- **warn** `estimates[est_E10_1]` number_not_in_source_row: mean_treat = 4.5 is not in the cited row “SDXL-like heavy model” nor its SE row
- **warn** `exhibits[Table 3].panels[0].rows[3]` exhibit_row_unreferenced: row “Proposed system (ours)” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Baseline Tools (Mean ± SD)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “Proposed System (Mean ± SD)” of Table 4 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O1_2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O1_1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O1_3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O1_1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O1_3

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 15 of 15; outcomes 11 of 11
- estimands: 29 in both runs, 0 only here, 0 only in r2
- estimates: 13 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 18/20, arms 103/120
- design cells over 0 runs and the primary: 127 agree, 20 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].task_label`: None by 2 of 3 readings; also thinking_creatively (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
- `tasks[0].arms[0].sample_representativeness`: 'not_applicable' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].sample_representativeness`: 'not_applicable' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[2].sample_representativeness`: 'not_applicable' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[3].sample_representativeness`: 'not_applicable' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[4].sample_representativeness`: 'not_applicable' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[5].sample_representativeness`: 'not_applicable' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].task_label`: 'thinking_creatively' by 2 of 3 readings; also None (1)
- `tasks[1].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also human_review (1)
- `tasks[2].task_label`: 'thinking_creatively' by 2 of 3 readings; also None (1)
- `tasks[2].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also human_review (1)
- `tasks[3].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[3].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[3].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also human_review (1)
- `tasks[4].task_label`: None by 2 of 3 readings; also thinking_creatively (1)
- `tasks[4].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
- `tasks[4].arms[0].sample_representativeness`: 'not_applicable' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[4].arms[1].sample_representativeness`: 'not_applicable' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[4].arms[2].sample_representativeness`: 'not_applicable' by 2 of 3 readings; also non_representative_sample (1)
