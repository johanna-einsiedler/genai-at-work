# Split extraction, a trial — AI-enabled workforce: performance improvements in public sector tasks of varying innovative work behavior (3774fb533286)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 114,643 input and 65,669 output tokens, about $1.02. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Traffic violation processing (simple tasks) | Employees manually review AI-generated or manually gathered files for traffic violations, validate facts and legal articles, and make penalty decisions. | 102 AI-assisted and 102 non-AI-assisted employees | p. 11 ✓ “Employees are required to manually review these files for factual accuracy, validate the applicability of legal articles, and make final decisions regarding penalties” |
| T2 | Traffic accident handling (complex tasks) | Employees collect witness testimonies, verify visual/physical evidence, and confirm or revise liability assessments for traffic accidents. | 102 AI-assisted and 102 non-AI-assisted employees | p. 11 ✗ “Human officers arriving at the scene are responsible for collecting witness testimonies, verifying the accuracy of AI-identified elements, supplementing missing information due to blind spots” |
| T3 | Pooled over T1 and T2 | Pooled over T1 and T2 to evaluate the overall impact of AI assistance and the moderating effect of task complexity. | 408 employees across simple and complex tasks | p. 11 ✓ “The experiment focused on two specific types of tasks: traffic accident handling and traffic violation processing.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | non-AI-assisted simple task group | Employees independently performed the full traffic violation processing process, including video review and legal matching, without AI assistance. | Employees handling simple tasks without AI | 102 | p. 15 ✓ “non-AI-assisted simple task group 102” | p. 11 ✓ “In the manual group, employees independently perform the full process, including video review, extraction of all case details (e.g. time, location, vehicle IDs, violation type), legal matching, and documentation without AI assistance.” |
| T1 | T1 |  |  | AI-assisted simple task group | Received automated detection of infractions, structured case files with video evidence, and initial legal code matches. | Employees handling simple tasks with AI | 102 | p. 15 ✓ “AI-assisted simple task group 102” | p. 11 ✓ “In the traffic violation task, the AI system automatically detects common infractions (e.g. illegal turns, red-light violations) by analysing surveillance feeds and generates structured case files” |
| C2 | T2 | yes | no_ai_concurrent | non-AI-assisted complex task group | Employees manually gathered all relevant data for accidents from scratch, including physical details, oral testimonies, and written reports without algorithmic support. | Employees handling complex tasks without AI | 102 | p. 15 ✓ “non-AI-assisted complex task group 102” | p. 11 ✓ “employees in the non-AI (manual) condition must manually gather all relevant data from scratch. This includes recording physical details of the accident scene, obtaining oral testimonies” |
| T2 | T2 |  |  | AI-assisted complex task group | Received automated retrieval of surveillance footage, image recognition for vehicle positions, and system-recommended liability assessments. | Employees handling complex tasks with AI | 102 | p. 15 ✓ “AI-assisted complex task group 102” | p. 11 ✓ “upon receiving an accident report, the AI system automatically retrieves surrounding surveillance footage and uses image recognition to identify key visual indicators” |
| C3 | T3 | yes | no_ai_concurrent | non-AI-assisted overall/pooled group | Employees completed their assigned tasks (simple or complex) entirely manually without the support of the AI system. | All employees in the non-AI conditions | 204 | p. 12 ✓ “we randomly selected 204 employees and then randomly assigned them evenly across four experimental groups” | p. 12 ✓ “while manual groups performed all steps independently. This ensured a meaningful and realistic contrast between automation-supported and traditional workflows” |
| T3 | T3 |  |  | AI-assisted overall/pooled group | Employees completed their assigned tasks (simple or complex) with the support of the AI decision-support system. | All employees in the AI conditions | 204 | p. 12 ✓ “we randomly selected 204 employees and then randomly assigned them evenly across four experimental groups” | p. 12 ✓ “All employees assigned to AI-assisted groups received standardized training before the experiment, including system interface walkthroughs, case-based simulations, and hands-on exercises.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Work Performance | 1-5 rating | up | performance | rating | productivity_quality | output | Rated by a panel of three senior evaluators based on the final case handled, evaluating task process execution, evidence handling, judgement accuracy, procedural compliance, and efficiency. | p. 13 ✓ “Based on these, a single overall rating from 1 (very poor) to 5 (excellent) was assigned using predefined behavioural anchors.” |
| O2 | Innovative Work Behaviour | 1-5 rating | up | behaviour |  | other | worker | Supervisors assessed cumulative behavior across process innovation, method innovation, and problem-solving innovation on a five-point scale. | p. 14 ✓ “Supervisors evaluated IWB at the end of the experiment based on employees’ cumulative behaviour throughout the treatment period, capturing responses to the assigned AI condition.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T3 | T3 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 5, Table 6, Figure 2, Figure 7 | In Pooled over T1 and T2, AI-assisted overall/pooled group versus non-AI-assisted overall/pooled group on Work Performance. | p. 17 ✓ “Specifically, Model 2 tests the main effect of AI assistance on work performance, finding that AI assistance significantly enhances performance (β = 0.916, p < 0.01).” |
| E2 | T3 | T3 vs C3 | O1 | complex task vs simple task |  | interaction |  | Table 3, Figure 3, Figure 4 | In Pooled over T1 and T2, AI-assisted overall/pooled group versus non-AI-assisted overall/pooled group on Work Performance, for complex task vs simple task. | p. 17 ✓ “Model 4, which includes both main and interaction effects, shows that task complexity negatively impacts performance (β = −0.612, p < 0.01), while AI assistance has a more pronounced effect” |
| E3 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5, Figure 3 | In Traffic violation processing (simple tasks), AI-assisted simple task group versus non-AI-assisted simple task group on Work Performance. | p. 17 ✓ “We further conducted subgroup analyses by estimating separate models for simple and complex tasks (Models 5 and 6).” |
| E4 | T2 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5, Figure 3 | In Traffic accident handling (complex tasks), AI-assisted complex task group versus non-AI-assisted complex task group on Work Performance. | p. 17 ✓ “The results showed that employees with AI assistance outperformed those without in both task types (β complex tasks = 1.255; β simple tasks = 0.574, p < 0.01).” |
| E5 | T3 | T3 vs C3 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5, Figure 6, Figure 7 | In Pooled over T1 and T2, AI-assisted overall/pooled group versus non-AI-assisted overall/pooled group on Innovative Work Behaviour. | p. 20 ✓ “As shown in Figure 6, employees with AI assistance had significantly higher average IWB scores than those without AI assistance (Δ10 = 0.66, p < 0.01)” |
| E6 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Traffic violation processing (simple tasks), AI-assisted simple task group versus non-AI-assisted simple task group on Innovative Work Behaviour. | p. 20 ✓ “For simple tasks, we estimated Models 5, 8, and 11, while for complex tasks, we used Models 6, 9, and 12.” |
| E7 | T2 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Traffic accident handling (complex tasks), AI-assisted complex task group versus non-AI-assisted complex task group on Innovative Work Behaviour. | p. 20 ✓ “whereas in complex tasks, IWB serves as a partial mediator (Model 6: β = 1.255, p < 0.01; Model 12: β = 1.105, p < 0.01)” |
| E8 | T1 | T1 vs C | O1 | high-skilled employees |  | ai_vs_no_ai |  | Figure 5 | In Traffic violation processing (simple tasks), AI-assisted simple task group versus non-AI-assisted simple task group on Work Performance, for high-skilled employees. | p. 19 ✓ “In line with our hypothesis, we expected the effect of AI assistance to be more pronounced among employees with greater potential for improvement.” |
| E9 | T1 | T1 vs C | O1 | low-skilled employees |  | ai_vs_no_ai |  | Figure 5 | In Traffic violation processing (simple tasks), AI-assisted simple task group versus non-AI-assisted simple task group on Work Performance, for low-skilled employees. | p. 19 ✓ “To test this, we used the variation in work skills within the employee population.” |
| E10 | T1 | T1 vs C | O1 | low-skilled vs high-skilled |  | interaction |  | Figure 5 | In Traffic violation processing (simple tasks), AI-assisted simple task group versus non-AI-assisted simple task group on Work Performance, for low-skilled vs high-skilled. | p. 19 ✓ “Figure 5 shows that AI assistance significantly improved the performance of low-skilled employees more than high-skilled employees, in both simple tasks (Δ8 = 0.78 vs. Δ6 = 0.45) and complex tasks” |
| E11 | T2 | T2 vs C2 | O1 | high-skilled employees |  | ai_vs_no_ai |  | Figure 5 | In Traffic accident handling (complex tasks), AI-assisted complex task group versus non-AI-assisted complex task group on Work Performance, for high-skilled employees. | p. 19 ✓ “We then selected 204 employees from both the top and bottom halves of the ranking and randomly assigned them to the four experimental groups, ensuring skill levels were balanced across conditions.” |
| E12 | T2 | T2 vs C2 | O1 | low-skilled employees |  | ai_vs_no_ai |  | Figure 5 | In Traffic accident handling (complex tasks), AI-assisted complex task group versus non-AI-assisted complex task group on Work Performance, for low-skilled employees. | p. 19 ✓ “Furthermore, task complexity had a more substantial moderating effect on low-skilled employees.” |
| E13 | T2 | T2 vs C2 | O1 | low-skilled vs high-skilled |  | interaction |  | Figure 5 | In Traffic accident handling (complex tasks), AI-assisted complex task group versus non-AI-assisted complex task group on Work Performance, for low-skilled vs high-skilled. | p. 19 ✓ “These results strengthen the validity of our core hypothesis, suggesting that AI improves performance by reducing cognitive load and fostering innovative behaviour” |

## b. The exhibits as printed

### Table 1 (p. 15) — The descriptive statistics of samples.

Cells found on the page: 60/60 (table_cells).

|  | Obs | Mean | Std | Min | Max |
|---|---|---|---|---|---|
| Age | 408 | 33.87 | 8.33 | 21 | 59 |
| Education | 408 | 2.57 | 0.75 | 1 | 4 |
| Gender | 408 | 1.30 | 0.46 | 1 | 2 |
| Tenure | 408 | 9.87 | 8.53 | 0 | 38 |
| Work Performance | 408 | 3.55 | 1.28 | 1 | 5 |
| AI Assistance | 408 | 0.50 | 0.50 | 0 | 1 |
| Task Complexity | 408 | 0.50 | 0.50 | 0 | 1 |
| Innovative Work Behaviour | 408 | 3.62 | 1.03 | 1 | 5 |

**Panel Work Performance**

**Work Performance**
|  | Obs | Mean | Std | Min | Max |
|---|---|---|---|---|---|
| non-AI-assisted simple task group | 102 | 3.34 | 1.27 | 1 | 5 |
| non-AI-assisted complex task group | 102 | 2.81 | 1.25 | 1 | 5 |
| AI-assisted simple task group | 102 | 3.96 | 1.15 | 1 | 5 |
| AI-assisted complex task group | 102 | 4.07 | 1.03 | 1 | 5 |

**Panel Innovative work behaviour**

**Innovative work behaviour**
|  | Obs | Mean | Std | Min | Max |
|---|---|---|---|---|---|
| non-AI-assisted simple task group | 102 | 3.13 | 1.06 | 1 | 5 |
| non-AI-assisted complex task group | 102 | 3.44 | 0.98 | 1 | 5 |
| AI-assisted simple task group | 102 | 4.01 | 0.89 | 1 | 5 |
| AI-assisted complex task group | 102 | 3.90 | 0.94 | 1 | 5 |

### Table 2 (p. 15) — Results of correlation analysis of variables.

Cells found on the page: 44/44 (table_cells).

|  | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1.Age | 1.00 |  |  |  |  |  |  |  |
| 2.Education | −0.14*** | 1.00 |  |  |  |  |  |  |
| 3.Gender | −0.01 | 0.22*** | 1.00 |  |  |  |  |  |
| 4. Tenure | 0.90*** | −0.17*** | 0.01 | 1.00 |  |  |  |  |
| 5.Work Performance | −0.11** | 0.33** | 0.10** | −0.07 | 1.00 |  |  |  |
| 6.AI Assistance | −0.01 | 0.01 | 0.07 | 0.01 | 0.37*** | 1.00 |  |  |
| 7.Task Complexity | 0.00 | 0.07 | 0.04 | 0.02 | −0.08* | 0.00 | 1.00 |  |
| 8. Innovative Work Behaviour | −0.07 | 0.21*** | 0.05 | −0.03 | 0.45*** | 0.32*** | 0.05** | 1.00 |

*Notes:* Note: * p < 0.1,** p < 0.05,*** p < 0.01.

### Table 3 (p. 18) — Regression results on work performance.

Cells found on the page: 60/60 (table_cells).

|  | Model 1 All | Model 2 All | Model 3 All | Model 4 All | Model 5 Simple Task | Model 6 Complex Task |
|---|---|---|---|---|---|---|
| Age | −0.042** | −0.035** | −0.037** | −0.035** | −0.045* | −0.023 |
| Age (SE) | (0.017) | (0.016) | (0.015) | (0.015) | (0.023) | (0.021) |
| Education | 0.546*** | 0.549*** | 0.561*** | 0.569*** | 0.690*** | 0.467*** |
| Education (SE) | (0.083) | (0.077) | (0.077) | (0.076) | (0.119) | (0.100) |
| Gender | 0.087 | 0.019 | 0.025 | 0.021 | −0.053 | 0.062 |
| Gender (SE) | (0.133) | (0.124) | (0.123) | (0.122) | (0.181) | (0.165) |
| Tenure | 0.034** | 0.027* | 0.029* | 0.028* | 0.039* | 0.013 |
| Tenure (SE) | (0.016) | (0.015) | (0.015) | (0.015) | (0.022) | (0.021) |
| AI Assistance |  | 0.916*** | 0.915*** | 0.579*** | 0.574*** | 1.255*** |
| AI Assistance (SE) |  | (0.111) | (0.110) | (0.154) | (0.157) | (0.152) |
| Task Complexity |  |  | −0.274** | −0.612*** |  |  |
| Task Complexity (SE) |  |  | (0.110) | (0.154) |  |  |
| AI Assistance * Task Complexity |  |  |  | 0.674*** |  |  |
| AI Assistance * Task Complexity (SE) |  |  |  | (0.217) |  |  |
| Constant | 3.129*** | 2.580*** | 2.706*** | 2.814*** | 2.835*** | 2.165*** |
| Constant (SE) | (0.499) | (0.467) | (0.466) | (0.463) | (0.705) | (0.609) |
| Observations | 408 | 408 | 408 | 408 | 204 | 204 |
| R2 | 0.1215 | 0.2492 | 0.2606 | 0.2780 | 0.2222 | 0.3289 |

*Notes:* Note: * p < 0.1,** p < 0.05,*** p < 0.01.All p-values are adjusted for multiple testing using the Romano-Wolf procedure (RW-adj p).

### Table 4 (p. 19) — One-way analysis of variance on employee’s demographic characteristics.

Cells found on the page: 28/28 (table_cells).

|  | N | Age | Education | Gender | Tenure |
|---|---|---|---|---|---|
| non-AI-assisted simple task group | 102 | 33.77 | 2.49 | 1.25 | 9.55 |
| non-AI-assisted complex task group | 102 | 34.16 | 2.64 | 1.28 | 9.95 |
| AI-assisted simple task group | 102 | 33.90 | 2.55 | 1.31 | 9.86 |
| AI-assisted complex task group | 102 | 33.64 | 2.60 | 1.35 | 10.13 |
| Prob> F |  | 0.98 | 0.53 | 0.47 | 0.97 |
| Prob > Chi Square |  | 0.64 | 0.08 | 0.82 | 0.90 |

### Table 5 (p. 21) — Regression results of the mediating effect of creativity.

Cells found on the page: 60/60 (table_cells).

**Panel Innovative Work Behaviour**

**Innovative Work Behaviour**
|  | Model 7 All | Model 8 Simple Task | Model 9 Complex Task |
|---|---|---|---|
| AI Assistance | 0.656*** | 0.863*** | 0.441*** |
| AI Assistance (SE) | (0.095) | (0.136) | (0.132) |
| Age | −0.022* | −0.011 | −0.033* |
| Age (SE) | (0.013) | (0.020) | (0.018) |
| Education | 0.289*** | 0.306*** | 0.258*** |
| Education (SE) | (0.066) | (0.104) | (0.087) |
| Gender | −0.045 | −0.074 | −0.019 |
| Gender (SE) | (0.106) | (0.157) | (0.143) |
| Tenure | 0.019 | 0.015 | 0.023 |
| Tenure (SE) | (0.013) | (0.019) | (0.018) |
| Constant | 3.174*** | 2.701*** | 3.675*** |
| Constant (SE) | (0.399) | (0.613) | (0.528) |
| N | 408 | 204 | 204 |
| R2 | 0.1523 | 0.2071 | 0.1145 |

**Panel Work Performance**

**Work Performance**
|  | Model 10 All | Model 11 Simple Task | Model 12 Complex Task |
|---|---|---|---|
| AI Assistance | 0.664*** | 0.152 | 1.105*** |
| AI Assistance (SE) | (0.111) | (0.156) | (0.150) |
| Innovative Work Behaviour | 0.385*** | 0.488*** | 0.339*** |
| Innovative Work Behaviour (SE) | (0.055) | (0.074) | (0.078) |
| Age | −0.027* | −0.039* | −0.012 |
| Age (SE) | (0.015) | (0.021) | (0.020) |
| Education | 0.437*** | 0.540*** | 0.379*** |
| Education (SE) | (0.075) | (0.111) | (0.098) |
| Gender | 0.036 | −0.017 | 0.069 |
| Gender (SE) | (0.117) | (0.164) | (0.158) |
| Tenure | 0.020 | 0.032 | 0.005 |
| Tenure (SE) | (0.014) | (0.020) | (0.020) |
| Constant | 1.359*** | 1.516** | 0.920 |
| Constant (SE) | (0.475) | (0.671) | (0.651) |
| N | 408 | 204 | 204 |
| R2 | 0.3305 | 0.3620 | 0.3869 |

*Notes:* Note: * p < 0.1,** p < 0.05,*** p < 0.01. All p-values are adjusted for multiple testing using the Romano-Wolf procedure (RW-adj p).

### Table 6 (p. 22) — Results of Bootstrap analysis.

Cells found on the page: 21/21 (table_cells).

| Effect | Obs.Coeff. | Boot SE | Bootstrapping Bias-corrected 95% CI Lower | Bootstrapping Bias-corrected 95% CI Upper | Bootstrapping Percentile 95% Lower | Bootstrapping Percentile 95% Upper | Effect Ratio |
|---|---|---|---|---|---|---|---|
| Total Effect | 0.916 | 0.115 | 0.677 | 1.140 | 0.678 | 1.145 | 100% |
| Indirect Effect | 0.252 | 0.051 | 0.166 | 0.366 | 0.162 | 0.362 | 27.51% |
| Direct Effect | 0.664 | 0.117 | 0.423 | 0.892 | 0.423 | 0.892 | 72.49% |

### Appendix A1 (p. 32) — Task 1-Traffic Accident Handling Standardized Performance Rating Table

Cells found on the page: 9/9 (table_cells).

| Score | Evaluation Label | Core Dimensions | Standardized Rating Language |
|---|---|---|---|
| 1 | Severely Inadequate | Compliance failure; Judgement error; Response inefficiency | Major case-handling failure: Misjudgement of liability or omission of critical evidence leading to administrative appeal or review rejection; severe procedural violations (e.g. missing witness statements, skipping mandatory on-site inspection); significant delay in completion (exceeding statutory time limit by more than 50%). |
| 2 | Needs Improvement | Partial procedural flaw; Disputed logic; Low task efficiency | Noticeable case flaws: Disputed or weak reasoning in liability determination; low completeness in reconstructing the incident scene; omission of key procedures (e.g. incomplete vehicle documentation); task exceeded deadline by 10–50%. |
| 3 | Acceptable/ Standard | Compliance met; Limited evidence completeness; Minor procedural flaws | Adequate performance: Liability determination is basically accurate; procedures are generally followed; minor evidence gaps or procedural flaws exist but do not affect overall conclusion; task completed within deadline. |
| 4 | Good Performance | Strong compliance; Clear reasoning; Timely execution | Solid and efficient performance: Comprehensive integration of scene data, testimonies, and physical evidence; logic is clear and procedural compliance is ensured; documentation is well-structured; task completed 10–20% ahead of schedule. |
| 5 | Outstanding | Full compliance; Judgement excellence; High efficiency & adaptability | Excellent performance: Demonstrates accurate and coherent judgement even under uncertain or complex case conditions; all evidence and procedures are complete; documentation is rigorous and logical; task completed more than 20% ahead of schedule with outstanding quality and efficiency. |

### Appendix A2 (p. 32) — Task 2-Traffic Violation Handling Standardized Performance Rating Table

Cells found on the page: 9/9 (table_cells).

| Score | Evaluation Label | Core Dimensions | Standardized Rating Language |
|---|---|---|---|
| 1 | Severely Inadequate | Compliance failure; Incorrect penalty; Documentation failure | Major procedural failure: Misjudgement or omission of violation; incorrect citation of legal provisions; serious errors or absence of documentation; substantial delay in case handling (exceeding deadline by more than 50%). |
| 2 | Needs Improvement | Incomplete fact-checking; Legal application error; Time overrun | Significant issues: Insufficient review of video evidence; incomplete documentation of involved parties; improper application of legal articles; insufficient justification for penalties or flawed documentation; slight delay (10–50%). |
| 3 | Acceptable/ Standard | Legal accuracy; Minor documentation flaws; Procedural completeness | Acceptable performance: Accurate identification of violation; penalties are generally appropriate; documentation is mostly complete but may have minor formatting issues; task completed on time. |
| 4 | Good Performance | Full procedure execution; Clear reasoning; Above-average efficiency | Standard-compliant performance: All violation elements are well verified; penalties are appropriate and justified; documentation is of good quality; displays ability to proactively supplement missing details; task completed 10–20% ahead of deadline. |
| 5 | Outstanding | Consistent legal reasoning; Perfect documentation; High responsiveness | Outstanding performance: Able to resolve ambiguous or incomplete cases with clarity; procedures are fully followed; documentation is professional and well-structured; task completed more than 20% ahead of schedule, demonstrating both speed and quality. |

### Appendix B (p. 33) — Innovative Work Behavior Rating Form

Cells found on the page: 15/15 (table_cells).

**Panel Dimension 1-Process Innovation**

**Dimension 1-Process Innovation**
| Score | Rating Description | Example Description |
|---|---|---|
| 1 (Very Poor) | Rigidly follows procedures without adjustments, even when inefficient or inappropriate | [Accident] Insists on full written statements from both parties in minor fender benders instead of proposing phone mediation; [Violation] Submits blurry surveillance footage through standard channels without proactively obtaining supplemental evidence |
| 2 (Poor) | Rarely adapts procedures, executes mechanically despite clear mismatches | [Accident] Fails to streamline unclear responsibility cases, still follows rigid steps (e.g. testimony → diagram); [Violation] Handles foreign parking violators without integrating translation, causing repeated communication |
| 3 (Moderate) | Occasionally rearranges tasks (e.g. document order), but overall process remains unchanged | [Accident] Prioritizes liability determination based on statements before completing minor details to accelerate process; [Violation] Uploads photo evidence early to speed up onsite ticket issuance |
| 4 (Good) | Frequently adjusts task sequences or documentation according to context to improve efficiency | [Accident] Suggests merging statements in multi-party crashes to reduce duplication; [Violation] Adjusts the sequence of patrol and ticketing on weekends to alleviate congestion. |
| 5 (Excellent) | Proactively redesigns workflow or proposes new processes adopted by peers or supervisors | [Accident] Creates a “Rapid Mediation Template” for handling minor traffic incidents; [Violation] Designs a checklist for batch processing of parking violations to speed up handling during busy hours. |

**Panel Dimension 2-Method Innovation**

**Dimension 2-Method Innovation**
| Score | Rating Description | Example Description |
|---|---|---|
| 1 (Very Poor) | Only uses default tools and methods, even when suboptimal | [Accident] Determines liability based only on vehicle damage position, ignoring footage or trajectory analysis; [Violation] Relies on visual judgement for illegal parking without using zoning maps |
| 2 (Poor) | Occasionally tries alternatives but lacks proficiency or systematization | [Accident] Checks driving routes via phone GPS but doesn’t cross-check with statements; [Violation] Attempts to use handheld printer for tickets but often fails due to improper handling |
| 3 (Moderate) | Uses contextual techniques but still relies mainly on standard methods | [Accident] Retrieves data from the in-car dashcam to examine sudden braking; [Violation] Refers to heatmaps of common violation spots to plan patrol routes. |
| 4 (Good) | Integrates multiple technical tools to support judgements or improve speed | [Accident] Combines skid mark measurements and vehicle idle time to identify collision point; [Violation] Cross-validates parking area geofencing with visual observation to confirm violation |
| 5 (Excellent) | Independently develops new techniques or significantly improves existing ones with reusability | [Accident] Designs a standardized template to visualize vehicle trajectories for accident reporting; [Violation] Creates a structured SOP for categorizing and processing different types of parking violations. |

**Panel Dimension 3-Problem-Solving Innovation**

**Dimension 3-Problem-Solving Innovation**
| Score | Rating Description | Example Description |
|---|---|---|
| 1 (Very Poor) | Relies entirely on standard operations or external help when faced with complexity | [Accident] When multiple parties shift blame at the scene, records passively without resolution; [Violation] Encounters unlicensed driver and avoids immediate handling by citing unclear jurisdiction |
| 2 (Poor) | Tends to avoid ambiguous problems, choosing the simplest path | [Accident] Marks both parties equally liable when statements conflict without deeper investigation; [Violation] Pushes foreign violation cases to the office without attempting mediation due to lack of translators |
| 3 (Moderate) | Can handle complex tasks with guidance, but offers only basic responses | [Accident] Makes conservative liability judgements based on vehicle positioning when lacking witness testimony; [Violation] Takes evidence photos of suspicious licence plates and defers to investigators |
| 4 (Good) | Effectively identifies and flexibly addresses non-standard problems with clear reasoning | [Accident] Refutes preliminary judgement by analysing travel direction and collision angle; [Violation] Traces frequent violations back to a commercial fleet that regularly places vehicles in restricted areas |
| 5 (Excellent) | Independently solves novel or highly uncertain problems with outstanding outcomes | [Accident] Cross-references surrounding streetlight logs to verify the actual accident time; [Violation] Suggests designating certain streets as high-risk areas based on repeated patrol observations. |

### Appendix C (p. 35) — Regression Model Table

Cells found on the page: 24/24 (table_cells).

| Model | Equation | Description |
|---|---|---|
| Model 1 | Work Performance = β10 + β11 * Controls + ε1 | Baseline model assessing the effect of control variables on work performance. |
| Model 2 | Work Performance = β20 + β21 * Controls + β22 * AIAssistant + ε2 | Tests the main effect of AI assistance on work performance, controlling for task complexity. |
| Model 3 | Work Performance = β30 + β31 * Controls + β32 * AIAssistant + β33 * Task Complexity + ε3 | A reduced model, excluding interaction effects, to verify the robustness of the main effect. |
| Model 4 | Work Performance = β40 + β41 * Controls + β42 * AI Assistant + β43 * Task Complexity + β44 * Interaction + ε4 | Full model including both main and interaction effects, testing AI assistance, task complexity and their interaction. |
| Model 5 (Simple Task Sample) | Work Performance = β50 + β51 * Controls + β52 * AI Assistant + ε5 | Subgroup analysis for simple tasks, assessing AI assistance’s effect on work performance in simple tasks. |
| Model 6 (Complex Task Sample) | Work Performance = β60 + β61 * Controls + β62 * AI Assistant + ε6 | Subgroup analysis for complex tasks, assessing AI assistance’s effect on work performance in complex tasks. |
| Model 7 | Innovative Work Behavior = β70 + β71 * Controls + β72 * AI Assistance + ε7 | Tests the main effect of AI assistance on IWB (Innovative Work Behavior) across the entire sample. |
| Model 8 (Simple Task Sample) | Innovative Work Behavior = β80 + β81 * Controls + β82 * AI Assistance + ε8 | Subgroup analysis for simple tasks, assessing AI assistance’s effect on IWB in simple tasks. |
| Model 9 (Complex Task Sample) | Innovative Work Behavior = β90 + β91 * Controls + β92 * AI Assistance + ε9 | Subgroup analysis for complex tasks, assessing AI assistance’s effect on IWB in complex tasks. |
| Model 10 | Work Performance = β100 + β101 * Controls + β102 * AI Assistance + β103 * Innovative Work Behavior + ε10 | Full model with IWB included as a mediator, testing AI assistance’s effect on work performance through IWB. |
| Model 11 (Simple Task Sample) | Work Performance = β110 + β111 * Controls + β112 * AI Assistance + β113 * Innovative Work Behavior + ε11 | Subgroup analysis for simple tasks, testing the mediating role of IWB in the relationship between AI and work performance in simple tasks. |
| Model 12 (Complex Task Sample) | Work Performance = β120 + β121 * Controls + β122 * AI Assistance + β123 * Innovative Work Behavior + ε12 | Subgroup analysis for complex tasks, testing the mediating role of IWB in the relationship between AI and work performance in complex tasks. |

### Figure 1 (p. 10) — Figure 1. The theoretical framework.



### Figure 2 (p. 16) — Figure 2. Comparison of work performance between AI-Assisted and non-AI-Assisted groups of employees.



### Figure 3 (p. 17) — Figure 3. Comparison of work performance among employees in four experimental groups.



### Figure 4 (p. 18) — Figure 4. Marginal effect plot of task complexity.



### Figure 5 (p. 19) — Figure 5. The role of AI assistance in work performance within high-skill and low-skill employee.



### Figure 6 (p. 20) — Figure 6. Innovative work behavior comparison: AI-Assisted versus non-AI-Assisted employees.



### Figure 7 (p. 22) — Figure 7. Summary of causal mediation analysis results.



### Numbers stated in the text

- p. 4 ✓ “Guided by these theoretical insights, we conducted a field experiment at a public security bureau in a major Southwest China city, using a 2 (AI assistance vs. no AI assistance) × 2 (simple tasks vs. complex tasks) full factorial design with 408 employees.” — Sample size and factorial design
- p. 12 ✓ “The experiment was conducted at the public security bureau from July to August 2023, lasting 30 days.” — Duration of the experiment
- p. 12 ✓ “From each skill stratum, we randomly selected 204 employees and then randomly assigned them evenly across four experimental groups in a 2 × 2 factorial design: (1) AI-assisted simple task, (2) non-AI-assisted simple task, (3) AI-assisted complex task, and (4) non-AI-assisted complex task.” — Stratified random sampling
- p. 12 ✓ “This stratified random assignment yielded a final sample of 408 employees, with 102 participants per group.” — Group sizes
- p. 13 ✓ “Based on these, a single overall rating from 1 (very poor) to 5 (excellent) was assigned using predefined behavioural anchors.” — Overall rating scale
- p. 14 ✓ “Prior to formal evaluation, the panel underwent standardization training involving 10 pilot cases to calibrate interpretations and harmonize scoring practices.” — Pilot cases for training
- p. 14 ✓ “Each dimension was rated on a five-point scale, and the average formed the employee’s final IWB score.” — Points on the dimension rating scale
- p. 14 ✓ “Standardized evaluation forms with detailed behavioural anchors (Appendix B) ensured scoring consistency, and internal reliability was high (α = 0.889).” — Reliability of IWB evaluation
- p. 15 ✓ “To assess whether our study had sufficient statistical power to detect meaningful effects, we conducted post-hoc power analyses using the actual sample size (N = 408).” — Post-hoc power analysis sample size
- p. 16 ✗ “For the main models, the minimal detectable effect size (Cohen’s f2) was 0.0193 at 80% power and α = 0.05, which corresponds to a small effect in conventional benchmarks.” — Power analysis effect size and thresholds
- p. 16 ✓ “Given that the observed effects in our models (ΔR2 = 0.1277) exceeded this threshold, we are confident that our study was adequately powered to detect the relationships of interest.” — Observed effect threshold
- p. 16 ✓ “Employees who received AI assistance performed significantly better, with an average score of 4.01, outperforming those in the no-AI group by 0.93 points (a statistically significant difference at the 1% level).” — Performance scores with and without AI
- p. 16 ✓ “However, with AI assistance, the performance boost was notably larger for complex tasks, with employees showing substantial improvement in complex tasks (Δ3 = 1.26) compared to simple tasks (Δ2 = 0.62).” — Performance boost by task complexity
- p. 17 ✓ “Specifically, Model 2 tests the main effect of AI assistance on work performance, finding that AI assistance significantly enhances performance (β = 0.916, p < 0.01).” — Model 2 main effect beta coefficient
- p. 17 ✓ “Model 4, which includes both main and interaction effects, shows that task complexity negatively impacts performance (β = −0.612, p < 0.01), while AI assistance has a more pronounced effect in complex tasks compared to simple tasks (β = 0.674, p < 0.01).” — Model 4 task complexity and interaction coefficients
- p. 17 ✓ “The results showed that employees with AI assistance outperformed those without in both task types (βcomplex tasks = 1.255; βsimple tasks = 0.574, p < 0.01).” — AI effect coefficients by task complexity
- p. 17 ✓ “To formally test the difference between these effects, we used seemingly unrelated estimation (SUEST), which confirmed that the improvement was more pronounced in complex tasks (χ2 = 9.80; p < 0.01), further supporting Hypothesis 2.” — Chi-square statistic comparing effect differences
- p. 19 ✓ “We then selected 204 employees from both the top and bottom halves of the ranking and randomly assigned them to the four experimental groups, ensuring skill levels were balanced across conditions.” — Employee sampling per group half
- p. 19 ✓ “Figure 5 shows that AI assistance significantly improved the performance of low-skilled employees more than high-skilled employees, in both simple tasks (Δ8 = 0.78 vs. Δ6 = 0.45) and complex tasks ((Δ9 = 1.47 vs. Δ7 = 1.04).” — Performance improvement by skill level
- p. 20 ✓ “As shown in Figure 6, employees with AI assistance had significantly higher average IWB scores than those without AI assistance (Δ10 = 0.66, p < 0.01), indicating that AI assistance enhances employee innovative work behaviour during task execution.” — Difference in IWB scores
- p. 20 ✓ “Specifically, AI assistance significantly improves both work performance (Model 2: β = 0.916, p < 0.01) and IWB (Model 7: β = 0.656, p < 0.01).” — Effects of AI on performance and IWB
- p. 20 ✓ “When IWB is included in the regression model (Model 10), the direct effect of AI assistance on work performance remains significant (β = 0.664, p < 0.01), while IWB itself also positively predicts work performance (β = 0.385, p < 0.01).” — AI direct effect with IWB as mediator
- p. 20 ✓ “The results showed that in simple tasks, IWB fully mediates the relationship between AI assistance and work performance (Model 5: β = 0.574, p < 0.01; Model 11: β = 0.152, p > 0.1), whereas in complex tasks, IWB serves as a partial mediator (Model 6: β = 1.255, p < 0.01; Model 12: β = 1.105, p < 0.01), further supporting Hypothesis 3.” — Mediating coefficients for simple and complex tasks
- p. 21 ✓ “The bias-corrected Bootstrap test based on 1,000 resamples also confirmed the partial mediating role of IWB.” — Number of bootstrap resamples
- p. 21 ✓ “Specifically, the direct effect coefficient of AI assistance on employee performance is 0.664, accounting for 72.49% of the total effect, while the indirect effect through IWB has a coefficient of 0.252, accounting for 27.51% of the total effect.” — Direct and indirect effect breakdowns
- p. 23 ✓ “Additionally, the short duration of the study (30 days) limits our understanding of the long-term effects.” — Number of days the study lasted

## c. The estimates mapped to the estimands

### E1 — In Pooled over T1 and T2, AI-assisted overall/pooled group versus non-AI-assisted overall/pooled group on Work Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e1_1 | main | Table 3, col Model 2 All, row AI Assistance | OLS with demographic controls |  |  |  |  |  |  | 408 | 0.916*** | 0.916 | regression_coefficient | points | 0.111 |  |  | *** |  |  | p. 18 ✓ “AI Assistance \| 0.916***” | p. 17 ✓ “Specifically, Model 2 tests the main effect of AI assistance on work performance, finding that AI assistance significantly enhances performance (β = 0.916, p < 0.01).” |
| est_e1_2 | supporting | Table 3, col Model 3 All, row AI Assistance | OLS with controls and task complexity |  |  |  |  |  |  | 408 | 0.915*** | 0.915 | regression_coefficient | points | 0.11 |  |  | *** |  |  | p. 18 ✓ “AI Assistance \| 0.915***” |  |
| est_e1_3 | supporting | text | Raw difference of means |  |  |  |  | 4.01 |  |  | 0.93 | 0.93 | mean_difference | points |  |  |  | 1% |  |  | p. 16 ✓ “Employees who received AI assistance performed significantly better, with an average score of 4.01, outperforming those in the no-AI group by 0.93 points (a statistically significant difference at the 1% level).” |  |
| est_e1_4 | robustness | Table 6, col Obs.Coeff., row Total Effect | Bootstrap analysis of total effect |  |  |  |  |  |  |  | 0.916 | 0.916 | regression_coefficient | points | 0.115 | [0.677, 1.14] |  |  |  |  | p. 22 ✓ “Total Effect \| 0.916” |  |
| est_e1_5 | robustness | Table 5, panel Work Performance, col Model 10 All, row AI Assistance | OLS controlling for mediator |  |  |  |  |  |  | 408 | 0.664*** | 0.664 | regression_coefficient | points | 0.111 |  |  | *** |  |  | p. 21 ✓ “AI Assistance \| 0.664***” | p. 20 ✓ “When IWB is included in the regression model (Model 10), the direct effect of AI assistance on work performance remains significant (β = 0.664, p < 0.01)” |
| est_e1_6 | robustness | Table 6, col Obs.Coeff., row Direct Effect | Bootstrap analysis of direct effect |  |  |  |  |  |  |  | 0.664 | 0.664 | regression_coefficient | points | 0.117 | [0.423, 0.892] |  |  |  |  | p. 22 ✓ “Direct Effect \| 0.664” | p. 21 ✓ “Specifically, the direct effect coefficient of AI assistance on employee performance is 0.664” |

*Why est_e1_1 is the main estimate:* The text explicitly states that Model 2 tests the main effect of AI assistance on work performance.

### E2 — In Pooled over T1 and T2, AI-assisted overall/pooled group versus non-AI-assisted overall/pooled group on Work Performance, for complex task vs simple task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e2_1 | main | Table 3, col Model 4 All, row AI Assistance * Task Complexity | OLS with interaction term |  |  |  |  |  |  | 408 | 0.674*** | 0.674 | regression_coefficient | points | 0.217 |  |  | *** |  |  | p. 18 ✓ “AI Assistance * Task Complexity \| 0.674***” | p. 17 ✓ “Model 4, which includes both main and interaction effects, shows that task complexity negatively impacts performance (β = −0.612, p < 0.01), while AI assistance has a more pronounced effect in complex tasks compared to simple tasks (β = 0.674, p < 0.01).” |

*Why est_e2_1 is the main estimate:* The interaction coefficient in the main regression model, specifically testing the moderation by task complexity.

### E3 — In Traffic violation processing (simple tasks), AI-assisted simple task group versus non-AI-assisted simple task group on Work Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e3_1 | main | Table 3, col Model 5 Simple Task, row AI Assistance | OLS with demographic controls in simple task sub-sample |  | 3.34 |  |  |  |  | 204 | 0.574*** | 0.574 | regression_coefficient | points | 0.157 |  |  | *** |  |  | p. 18 ✓ “AI Assistance \| 0.574***” | p. 17 ✓ “The results showed that employees with AI assistance outperformed those without in both task types (βcomplex tasks = 1.255; βsimple tasks = 0.574, p < 0.01).” |
| est_e3_2 | supporting | Table 3, col Model 4 All, row AI Assistance | OLS with interaction term |  | 3.34 |  |  |  |  | 408 | 0.579*** | 0.579 | regression_coefficient | points | 0.154 |  |  | *** |  |  | p. 18 ✓ “AI Assistance \| 0.579***” |  |
| est_e3_3 | supporting | text | Raw difference of means |  | 3.34 |  |  |  |  |  | 0.62 | 0.62 | mean_difference | points |  |  |  |  |  |  | p. 16 ✓ “However, with AI assistance, the performance boost was notably larger for complex tasks, with employees showing substantial improvement in complex tasks (Δ3 = 1.26) compared to simple tasks (Δ2 = 0.62).” |  |
| est_e3_4 | robustness | Table 5, panel Work Performance, col Model 11 Simple Task, row AI Assistance | OLS controlling for mediator |  | 3.34 |  |  |  |  | 204 | 0.152 | 0.152 | regression_coefficient | points | 0.156 |  |  |  |  |  | p. 21 ✓ “AI Assistance \| 0.152” | p. 20 ✓ “The results showed that in simple tasks, IWB fully mediates the relationship between AI assistance and work performance (Model 5: β = 0.574, p < 0.01; Model 11: β = 0.152, p > 0.1)” |

*Why est_e3_1 is the main estimate:* Subgroup analysis explicitly testing the effect of AI on performance in simple tasks.

### E4 — In Traffic accident handling (complex tasks), AI-assisted complex task group versus non-AI-assisted complex task group on Work Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e4_1 | main | Table 3, col Model 6 Complex Task, row AI Assistance | OLS with demographic controls in complex task sub-sample |  | 2.81 |  |  |  |  | 204 | 1.255*** | 1.255 | regression_coefficient | points | 0.152 |  |  | *** |  |  | p. 18 ✓ “AI Assistance \| 1.255***” | p. 17 ✓ “The results showed that employees with AI assistance outperformed those without in both task types (βcomplex tasks = 1.255; βsimple tasks = 0.574, p < 0.01).” |
| est_e4_2 | supporting | text | Raw difference of means |  | 2.81 |  |  |  |  |  | 1.26 | 1.26 | mean_difference | points |  |  |  |  |  |  | p. 16 ✓ “However, with AI assistance, the performance boost was notably larger for complex tasks, with employees showing substantial improvement in complex tasks (Δ3 = 1.26) compared to simple tasks (Δ2 = 0.62).” |  |
| est_e4_3 | robustness | Table 5, panel Work Performance, col Model 12 Complex Task, row AI Assistance | OLS controlling for mediator |  | 2.81 |  |  |  |  | 204 | 1.105*** | 1.105 | regression_coefficient | points | 0.15 |  |  | *** |  |  | p. 21 ✓ “AI Assistance \| 1.105***” | p. 20 ✓ “whereas in complex tasks, IWB serves as a partial mediator (Model 6: β = 1.255, p < 0.01; Model 12: β = 1.105, p < 0.01)” |

*Why est_e4_1 is the main estimate:* Subgroup analysis explicitly testing the effect of AI on performance in complex tasks.

### E5 — In Pooled over T1 and T2, AI-assisted overall/pooled group versus non-AI-assisted overall/pooled group on Innovative Work Behaviour.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e5_1 | main | Table 5, panel Innovative Work Behaviour, col Model 7 All, row AI Assistance | OLS with demographic controls |  |  |  |  |  |  | 408 | 0.656*** | 0.656 | regression_coefficient | points | 0.095 |  |  | *** |  |  | p. 21 ✓ “AI Assistance \| 0.656***” | p. 20 ✓ “Specifically, AI assistance significantly improves both work performance (Model 2: β = 0.916, p < 0.01) and IWB (Model 7: β = 0.656, p < 0.01).” |
| est_e5_2 | supporting | text | Raw difference of means |  |  |  |  |  |  |  | 0.66 | 0.66 | mean_difference | points |  |  |  | < 0.01 |  |  | p. 20 ✓ “As shown in Figure 6, employees with AI assistance had significantly higher average IWB scores than those without AI assistance (Δ10 = 0.66, p < 0.01)” |  |

*Why est_e5_1 is the main estimate:* The main regression model evaluating the effect of AI on Innovative Work Behaviour in the pooled sample.

### E6 — In Traffic violation processing (simple tasks), AI-assisted simple task group versus non-AI-assisted simple task group on Innovative Work Behaviour.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e6_1 | main | Table 5, panel Innovative Work Behaviour, col Model 8 Simple Task, row AI Assistance | OLS with demographic controls in simple task sub-sample |  | 3.13 |  |  |  |  | 204 | 0.863*** | 0.863 | regression_coefficient | points | 0.136 |  |  | *** |  |  | p. 21 ✓ “AI Assistance \| 0.863***” |  |

*Why est_e6_1 is the main estimate:* Subgroup analysis explicitly testing the effect of AI on IWB in simple tasks.

### E7 — In Traffic accident handling (complex tasks), AI-assisted complex task group versus non-AI-assisted complex task group on Innovative Work Behaviour.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e7_1 | main | Table 5, panel Innovative Work Behaviour, col Model 9 Complex Task, row AI Assistance | OLS with demographic controls in complex task sub-sample |  | 3.44 |  |  |  |  | 204 | 0.441*** | 0.441 | regression_coefficient | points | 0.132 |  |  | *** |  |  | p. 21 ✓ “AI Assistance \| 0.441***” |  |

*Why est_e7_1 is the main estimate:* Subgroup analysis explicitly testing the effect of AI on IWB in complex tasks.

### E8 — In Traffic violation processing (simple tasks), AI-assisted simple task group versus non-AI-assisted simple task group on Work Performance, for high-skilled employees.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e8_1 | main | text | Raw difference of means for subgroup |  |  |  |  |  |  |  | 0.45 | 0.45 | mean_difference | points |  |  |  |  |  |  | p. 19 ✓ “Figure 5 shows that AI assistance significantly improved the performance of low-skilled employees more than high-skilled employees, in both simple tasks (Δ8 = 0.78 vs. Δ6 = 0.45) and complex tasks ((Δ9 = 1.47 vs. Δ7 = 1.04).” |  |

*Why est_e8_1 is the main estimate:* The only numeric estimate provided for high-skilled employees in simple tasks.

### E9 — In Traffic violation processing (simple tasks), AI-assisted simple task group versus non-AI-assisted simple task group on Work Performance, for low-skilled employees.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e9_1 | main | text | Raw difference of means for subgroup |  |  |  |  |  |  |  | 0.78 | 0.78 | mean_difference | points |  |  |  |  |  |  | p. 19 ✓ “Figure 5 shows that AI assistance significantly improved the performance of low-skilled employees more than high-skilled employees, in both simple tasks (Δ8 = 0.78 vs. Δ6 = 0.45) and complex tasks ((Δ9 = 1.47 vs. Δ7 = 1.04).” |  |

*Why est_e9_1 is the main estimate:* The only numeric estimate provided for low-skilled employees in simple tasks.

### E10 — In Traffic violation processing (simple tasks), AI-assisted simple task group versus non-AI-assisted simple task group on Work Performance, for low-skilled vs high-skilled.

*No estimate mapped.*

### E11 — In Traffic accident handling (complex tasks), AI-assisted complex task group versus non-AI-assisted complex task group on Work Performance, for high-skilled employees.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e11_1 | main | text | Raw difference of means for subgroup |  |  |  |  |  |  |  | 1.04 | 1.04 | mean_difference | points |  |  |  |  |  |  | p. 19 ✓ “Figure 5 shows that AI assistance significantly improved the performance of low-skilled employees more than high-skilled employees, in both simple tasks (Δ8 = 0.78 vs. Δ6 = 0.45) and complex tasks ((Δ9 = 1.47 vs. Δ7 = 1.04).” |  |

*Why est_e11_1 is the main estimate:* The only numeric estimate provided for high-skilled employees in complex tasks.

### E12 — In Traffic accident handling (complex tasks), AI-assisted complex task group versus non-AI-assisted complex task group on Work Performance, for low-skilled employees.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e12_1 | main | text | Raw difference of means for subgroup |  |  |  |  |  |  |  | 1.47 | 1.47 | mean_difference | points |  |  |  |  |  |  | p. 19 ✓ “Figure 5 shows that AI assistance significantly improved the performance of low-skilled employees more than high-skilled employees, in both simple tasks (Δ8 = 0.78 vs. Δ6 = 0.45) and complex tasks ((Δ9 = 1.47 vs. Δ7 = 1.04).” |  |

*Why est_e12_1 is the main estimate:* The only numeric estimate provided for low-skilled employees in complex tasks.

### E13 — In Traffic accident handling (complex tasks), AI-assisted complex task group versus non-AI-assisted complex task group on Work Performance, for low-skilled vs high-skilled.

*No estimate mapped.*

### Estimands without a number

- E10: The text notes that AI improved performance of low-skilled employees more than high-skilled employees in simple tasks, but does not print the exact interaction estimate (the difference of the differences).
- E13: The text describes the moderation by skill level for complex tasks, but does not state the explicit numeric estimate of the interaction term (difference in differences).

### Effect estimates in the exhibits that belong to no estimand

- Table 3, row Task Complexity, column Model 3 All: The main effect of task complexity on work performance.
- Table 3, row Task Complexity, column Model 4 All: The effect of task complexity on work performance for the non-AI group (baseline).
- Table 5, row Innovative Work Behaviour, column Model 10 All: The effect of Innovative Work Behaviour on work performance.
- Table 5, row Innovative Work Behaviour, column Model 11 Simple Task: The effect of Innovative Work Behaviour on work performance in simple tasks.
- Table 5, row Innovative Work Behaviour, column Model 12 Complex Task: The effect of Innovative Work Behaviour on work performance in complex tasks.
- Table 6, row Indirect Effect: The indirect effect of AI assistance on work performance mediated through Innovative Work Behaviour.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 10 ✓) |
| identification_strategy | "random_assignment" (p. 12 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["experimental_data"] (p. 10 ✓) |
| period_start_year | 2023 (p. 12 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 12 ✓) |
| period_end_month | 8 |
| sample_size | 408 (p. 12 ✓) |
| preregistered | "no" (p. 13 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["other"] [proposed: innovative work behavior] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "" |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Traffic violation processing" |
| task_label | "analytical_problem_solving" (p. 11 ✓) |
| soc_major_group | "33" (p. 11 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | "Simple task where humans review cases either independently or aided by AI." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "non-AI-assisted simple task group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "In the manual group, employees" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["China"] (p. 10 ✓) |
| n_arm | 102 (p. 15 ✓) |
| arm_description | "Employees independently performed the full traffic violation processing process, including video review and legal matching, without AI assistance." (p. 11 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-assisted simple task group" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "employees in the AI-assisted groups" (p. 12 ✗) |
| sample_population_type | "professionals_in_domain" (p. 12 ✗) |
| sample_expertise | "expert" (p. 12 ✗) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["China"] (p. 10 ✓) |
| n_arm | 102 (p. 15 ✓) |
| arm_description | "Received automated detection of infractions, structured case files with video evidence, and initial legal code matches." (p. 11 ✓) |
| arm_notes | "" |
| ai_model | "an advanced AI-based traffic management system" (p. 11 ✓) |
| ai_role | "ai_advice" (p. 11 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Traffic accident handling" |
| task_label | "analytical_problem_solving" (p. 11 ✓) |
| soc_major_group | "33" (p. 11 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "co_present" (p. 11 ✓) |
| task_notes | "Complex task handling ambiguous elements with significant human oversight." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "non-AI-assisted complex task group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "employees in the non-AI (manual) condition" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["China"] (p. 10 ✓) |
| n_arm | 102 (p. 15 ✓) |
| arm_description | "Employees manually gathered all relevant data for accidents from scratch, including physical details, oral testimonies, and written reports without algorithmic support." (p. 11 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-assisted complex task group" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "employees in the AI-assisted groups" (p. 12 ✗) |
| sample_population_type | "professionals_in_domain" (p. 12 ✗) |
| sample_expertise | "expert" (p. 12 ✗) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["China"] (p. 10 ✓) |
| n_arm | 102 (p. 15 ✓) |
| arm_description | "Received automated retrieval of surveillance footage, image recognition for vehicle positions, and system-recommended liability assessments." (p. 11 ✓) |
| arm_notes | "" |
| ai_model | "an advanced AI-based traffic management system" (p. 11 ✓) |
| ai_role | "ai_advice" (p. 11 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Pooled over T1 and T2" |
| task_label | null (p. 16 ✓) |
| soc_major_group | "33" (p. 11 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | null (p. 16 ✓) |
| task_notes | "Pooled analysis over simple and complex tasks." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "non-AI-assisted overall/pooled group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "those in the no-AI group" (p. 16 ✓) |
| sample_population_type | "professionals_in_domain" (p. 16 ✓) |
| sample_expertise | "expert" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["China"] (p. 10 ✓) |
| n_arm | 204 (p. 12 ✓) |
| arm_description | "Employees completed their assigned tasks (simple or complex) entirely manually without the support of the AI system." (p. 12 ✓) |
| arm_notes | "Pooled over C1 and C2." |
| ai_model | null |
| ai_role | "none" (p. 16 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI-assisted overall/pooled group" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "Employees who received AI assistance" (p. 16 ✓) |
| sample_population_type | "professionals_in_domain" (p. 16 ✓) |
| sample_expertise | "expert" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["China"] (p. 10 ✓) |
| n_arm | 204 (p. 12 ✓) |
| arm_description | "Employees completed their assigned tasks (simple or complex) with the support of the AI decision-support system." (p. 12 ✓) |
| arm_notes | "Pooled over T1_AI and T2_AI." |
| ai_model | "an advanced AI-based traffic management system" (p. 11 ✓) |
| ai_role | "ai_advice" (p. 11 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 33 result row(s) (11 reference-arm rows, 22 marked main). Quotes found: 152/158.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Work Performance | full sample |  | reference | ✓ |  | 3.34 |  |  |  |  | Table 3, col Model 5 Simple Task, row AI Assistance |
| T1 | T1 | C | Work Performance | full sample |  | main | ✓ |  |  |  | 0.574*** | 0.157 | *** | Table 3, col Model 5 Simple Task, row AI Assistance |
| T1 | T1 | C | Work Performance | full sample |  | supporting |  |  |  |  | 0.579*** | 0.154 | *** | Table 3, col Model 4 All, row AI Assistance |
| T1 | T1 | C | Work Performance | full sample |  | supporting |  |  |  |  | 0.62 |  |  | text |
| T1 | T1 | C | Work Performance | full sample |  | robustness |  |  |  |  | 0.152 | 0.156 |  | Table 5, panel Work Performance, col Model 11 Simple Task, row AI Assistance |
| T1 | C |  | Innovative Work Behaviour | full sample |  | reference | ✓ |  | 3.13 |  |  |  |  | Table 5, panel Innovative Work Behaviour, col Model 8 Simple Task, row AI Assistance |
| T1 | T1 | C | Innovative Work Behaviour | full sample |  | main | ✓ |  |  |  | 0.863*** | 0.136 | *** | Table 5, panel Innovative Work Behaviour, col Model 8 Simple Task, row AI Assistance |
| T1 | C |  | Work Performance | high-skilled employees |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Work Performance | high-skilled employees |  | main | ✓ |  |  |  | 0.45 |  |  | text |
| T1 | C |  | Work Performance | low-skilled employees |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Work Performance | low-skilled employees |  | main | ✓ |  |  |  | 0.78 |  |  | text |
| T2 | C2 |  | Work Performance | full sample |  | reference | ✓ |  | 2.81 |  |  |  |  | Table 3, col Model 6 Complex Task, row AI Assistance |
| T2 | T2 | C2 | Work Performance | full sample |  | main | ✓ |  |  |  | 1.255*** | 0.152 | *** | Table 3, col Model 6 Complex Task, row AI Assistance |
| T2 | T2 | C2 | Work Performance | full sample |  | supporting |  |  |  |  | 1.26 |  |  | text |
| T2 | T2 | C2 | Work Performance | full sample |  | robustness |  |  |  |  | 1.105*** | 0.15 | *** | Table 5, panel Work Performance, col Model 12 Complex Task, row AI Assistance |
| T2 | C2 |  | Innovative Work Behaviour | full sample |  | reference | ✓ |  | 3.44 |  |  |  |  | Table 5, panel Innovative Work Behaviour, col Model 9 Complex Task, row AI Assistance |
| T2 | T2 | C2 | Innovative Work Behaviour | full sample |  | main | ✓ |  |  |  | 0.441*** | 0.132 | *** | Table 5, panel Innovative Work Behaviour, col Model 9 Complex Task, row AI Assistance |
| T2 | C2 |  | Work Performance | high-skilled employees |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Work Performance | high-skilled employees |  | main | ✓ |  |  |  | 1.04 |  |  | text |
| T2 | C2 |  | Work Performance | low-skilled employees |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Work Performance | low-skilled employees |  | main | ✓ |  |  |  | 1.47 |  |  | text |
| T3 | C3 |  | Work Performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 2 All, row AI Assistance |
| T3 | T3 | C3 | Work Performance | full sample |  | main | ✓ |  |  |  | 0.916*** | 0.111 | *** | Table 3, col Model 2 All, row AI Assistance |
| T3 | T3 | C3 | Work Performance | full sample |  | supporting |  |  |  |  | 0.915*** | 0.11 | *** | Table 3, col Model 3 All, row AI Assistance |
| T3 | T3 | C3 | Work Performance | full sample |  | supporting |  |  | 4.01 |  | 0.93 |  | 1% | text |
| T3 | T3 | C3 | Work Performance | full sample |  | robustness |  |  |  |  | 0.916 | 0.115 |  | Table 6, col Obs.Coeff., row Total Effect |
| T3 | T3 | C3 | Work Performance | full sample |  | robustness |  |  |  |  | 0.664*** | 0.111 | *** | Table 5, panel Work Performance, col Model 10 All, row AI Assistance |
| T3 | T3 | C3 | Work Performance | full sample |  | robustness |  |  |  |  | 0.664 | 0.117 |  | Table 6, col Obs.Coeff., row Direct Effect |
| T3 | C3 |  | Work Performance | complex task vs simple task |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 4 All, row AI Assistance * Task Complexity |
| T3 | T3 | C3 | Work Performance | complex task vs simple task |  | main | ✓ |  |  |  | 0.674*** | 0.217 | *** | Table 3, col Model 4 All, row AI Assistance * Task Complexity |
| T3 | C3 |  | Innovative Work Behaviour | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Innovative Work Behaviour, col Model 7 All, row AI Assistance |
| T3 | T3 | C3 | Innovative Work Behaviour | full sample |  | main | ✓ |  |  |  | 0.656*** | 0.095 | *** | Table 5, panel Innovative Work Behaviour, col Model 7 All, row AI Assistance |
| T3 | T3 | C3 | Innovative Work Behaviour | full sample |  | supporting |  |  |  |  | 0.66 |  | < 0.01 | text |

### Checks: 10 failing, 80 warnings

- **fail** `tasks[0].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 12): "employees in the AI-assisted groups"
- **fail** `tasks[0].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 12): "employees in the AI-assisted groups"
- **fail** `tasks[0].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 12): "employees in the AI-assisted groups"
- **fail** `tasks[1].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 12): "employees in the AI-assisted groups"
- **fail** `tasks[1].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 12): "employees in the AI-assisted groups"
- **fail** `tasks[1].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 12): "employees in the AI-assisted groups"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 3.34 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 3.13 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 2.81 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = 3.44 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.157 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.154 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.156 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.136 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.152 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.132 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:se` number_on_page_not_in_quote: se = 0.111 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[2].results[4].effect:se` number_on_page_not_in_quote: se = 0.115 is on the cited page but not in the quote
- **warn** `tasks[2].results[4].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.677 is on the cited page but not in the quote
- **warn** `tasks[2].results[4].effect:ci_high` number_on_page_not_in_quote: ci_high = 1.14 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:se` number_on_page_not_in_quote: se = 0.111 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].effect:se` number_on_page_not_in_quote: se = 0.117 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.423 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.892 is on the cited page but not in the quote
- **warn** `tasks[2].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[2].results[8].effect:se` number_on_page_not_in_quote: se = 0.217 is on the cited page but not in the quote
- **warn** `tasks[2].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[2].results[10].effect:se` number_on_page_not_in_quote: se = 0.095 is on the cited page but not in the quote
- **warn** `estimates[est_e3_1]` number_not_in_source_row: mean_ref = 3.34 is not in the cited row “AI Assistance” nor its SE row
- **warn** `estimates[est_e3_2]` number_not_in_source_row: mean_ref = 3.34 is not in the cited row “AI Assistance” nor its SE row
- **warn** `estimates[est_e3_4]` number_not_in_source_row: mean_ref = 3.34 is not in the cited row “AI Assistance” nor its SE row
- **warn** `estimates[est_e4_1]` number_not_in_source_row: mean_ref = 2.81 is not in the cited row “AI Assistance” nor its SE row
- **warn** `estimates[est_e4_3]` number_not_in_source_row: mean_ref = 2.81 is not in the cited row “AI Assistance” nor its SE row
- **warn** `estimates[est_e6_1]` number_not_in_source_row: mean_ref = 3.13 is not in the cited row “AI Assistance” nor its SE row
- **warn** `estimates[est_e7_1]` number_not_in_source_row: mean_ref = 3.44 is not in the cited row “AI Assistance” nor its SE row
- **warn** `exhibits[Table 3].panels[0].rows[0]` exhibit_row_unreferenced: row “Age” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[2]` exhibit_row_unreferenced: row “Education” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[4]` exhibit_row_unreferenced: row “Gender” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[6]` exhibit_row_unreferenced: row “Tenure” of Table 3 carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[0].rows[10]` exhibit_row_unreferenced: row “Task Complexity” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[14]` exhibit_row_unreferenced: row “Constant” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Model 1 All” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].rows[2]` exhibit_row_unreferenced: row “Age” of Table 5 Innovative Work Behaviour carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[4]` exhibit_row_unreferenced: row “Education” of Table 5 Innovative Work Behaviour carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[6]` exhibit_row_unreferenced: row “Gender” of Table 5 Innovative Work Behaviour carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[8]` exhibit_row_unreferenced: row “Tenure” of Table 5 Innovative Work Behaviour carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[10]` exhibit_row_unreferenced: row “Constant” of Table 5 Innovative Work Behaviour carries coefficients but no estimate cites it
- **info** `exhibits[Table 5].panels[1].rows[2]` exhibit_row_unreferenced: row “Innovative Work Behaviour” of Table 5 Work Performance carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[1].rows[4]` exhibit_row_unreferenced: row “Age” of Table 5 Work Performance carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[1].rows[6]` exhibit_row_unreferenced: row “Education” of Table 5 Work Performance carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[1].rows[8]` exhibit_row_unreferenced: row “Gender” of Table 5 Work Performance carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[1].rows[10]` exhibit_row_unreferenced: row “Tenure” of Table 5 Work Performance carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[1].rows[12]` exhibit_row_unreferenced: row “Constant” of Table 5 Work Performance carries coefficients but no estimate cites it
- **info** `exhibits[Table 6].panels[0].rows[1]` exhibit_row_unreferenced: row “Indirect Effect” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].header[2]` exhibit_column_unreferenced: column “Boot SE” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[3]` exhibit_column_unreferenced: column “Bootstrapping Bias-corrected 95% CI Lower” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[4]` exhibit_column_unreferenced: column “Bootstrapping Bias-corrected 95% CI Upper” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[5]` exhibit_column_unreferenced: column “Bootstrapping Percentile 95% Lower” of Table 6 is never cited although the panel is in use
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 6 of 6; outcomes 2 of 2
- estimands: 13 in both runs, 0 only here, 0 only in r2
- estimates: 22 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 12/12, arms 45/48
- design cells over 0 runs and the primary: 71 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
- `tasks[2].soc_major_group`: '33' by 2 of 3 readings; also None (1)
- `tasks[2].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
