# The calibration gold standard (2026-10-31)

150 papers: verdicts {'exclude': 43, 'include': 93, 'open': 14}; T1 after the size threshold {'exclude': 43, 'yes': 39, 'n unknown': 5, 'no: n under the threshold': 49, 'open': 14}. Sources of the cells: {'one coder': 386, 'adjudicated': 91, 'decided': 44, 'consensus': 24, 'open': 1}. Adjudicated by the authors: 32 (31 verified).


**Open** (14): no verdict yet, a criterion neither decided nor labelled by a coder (still to be labelled, or left open):
- 33d3c15df2f2 The Impact of ChatGPT Utilization on the Co-Evolution Process in Multi (coder1): AI treatment –, work outcome –, per person –, design –
- 6927df2b9d3e From AI Drag to AI Boost: A Preceptorship Framework for Developing Sof (coder3): AI treatment true, work outcome –, per person true, design true
- 6ebd16081f76 AI-generated text in academic writing: Balancing structural proficienc (coder2): AI treatment true, work outcome true, per person –, design true
- 8aadf6a9816e How AI-Assisted Decision-Making Paradigms and Explainability Shape Hum (coder3): AI treatment true, work outcome –, per person true, design true
- 91f4fd8b019b GPT4 assistance for improvement of physician performance on patient ca (coder3+coder1): AI treatment –, work outcome –, per person –, design –
- 92c5ec92843e Implementation outcomes of AI documentation support in routine clinica (coder3): AI treatment true, work outcome true, per person –, design true
- 934628be22e0 Designing for Appropriate Reliance: The Role of Cognitive Bias and Tru (coder2): AI treatment –, work outcome –, per person –, design –
- 9ca08cf8e20f AI-Based EMG Reporting: A Randomized Controlled Trial (coder3+coder2): AI treatment true, work outcome true, per person true, design –
- a796d7ebc3ec Economic impact and productivity modeling of AI agents (coder2): AI treatment –, work outcome –, per person –, design –
- af044e33a478 AI Can Help Workers Gain New Technical Capabilities Without Gaining Kn (coder1+coder3): AI treatment –, work outcome –, per person –, design –
- df4812e19352 Experimental Comparative Study on Generative Images Created through th (coder2+coder3): AI treatment –, work outcome –, per person –, design –
- e08fcd8ba7d7 Framework for Adaptive and Creative Learning Based on Generative Artif (coder3): AI treatment true, work outcome –, per person true, design true
- edd6c12fc0b7 Essays on Using Large Language Models in Forecasting and Knowledge Aug (coder2): AI treatment –, work outcome –, per person –, design –
- ff1b17e7894b Difficult but Not Yet Discriminating: A Blinded Psychometric Compariso (coder1): AI treatment –, work outcome –, per person –, design –

Adjudication records not verified (their cells are not taken as decisions): 4691351b4b82 On Worker Behavior in the AI-Enabled Service Triad

## Agreement with the gold

Per criterion only the cells both sides set; the verdict include/exclude only where both are settled. coder1's cells on decided papers were replaced by the decisions at read time (calibration_collect), so coder1's numbers are the authors' own. The model's calls are the judge's probabilities at 0.5, made under the criteria text of the pool run.

| who | papers | AI treatment | work outcome | per person | design | verdict |
|---|---|---|---|---|---|---|
| coder1 | 49 | 1.00 (κ 1.00, n 49) | 0.98 (κ 0.94, n 46) | 1.00 (κ 1.00, n 47) | 1.00 (κ 1.00, n 47) | 0.98 (κ 0.96, n 49) |
| coder2 | 54 | 0.96 (κ 0.65, n 54) | 0.93 (κ 0.76, n 54) | 0.96 (κ 0.49, n 54) | 1.00 (κ 1.00, n 54) | 0.93 (κ 0.81, n 54) |
| coder3 | 43 | 1.00 (κ 1.00, n 42) | 1.00 (κ 1.00, n 38) | 0.97 (κ 0.65, n 39) | 0.97 (κ 0.79, n 36) | 0.98 (κ 0.95, n 43) |
| model | 150 | 0.98 (κ 0.91, n 141) | 0.89 (κ 0.64, n 133) | 0.96 (κ 0.61, n 136) | 0.99 (κ 0.80, n 135) | 0.88 (κ 0.74, n 136) |

## coder1: cells that differ from the gold (2)

- a1b85b3fc72f Does scientific writing converge to U.S. english? evidence from genera — work outcome: coder1 false, gold true (decided) — outcome is convergence to US english - don't see this as a work performance measure?
- a1b85b3fc72f Does scientific writing converge to U.S. english? evidence from genera — verdict: coder1 exclude, gold include — outcome is convergence to US english - don't see this as a work performance measure?

## coder2: cells that differ from the gold (12)

- 170c398fbad7 Impact of an AI-based laparoscopic cholecystectomy coaching program on — AI treatment: coder2 true, gold false (decided) — AI-based laparoscopic coaching: computer-vision scoring of surgical phases is image-analysis software; the criteria exclude it (as they do predictive radiology AI)
- ff417ba2920f The Implications of Artificial Intelligence Feedback for Worker Produc — AI treatment: coder2 true, gold false (decided) — set on the adjudication dataset (calibration adjudication v2 coder1)
- 9732db6a7b8b Clinical Implementation of an AI Algorithm for Substance Misuse Screen — per person: coder2 true, gold false (decided) — i think its a work outcome but not measured per worker
- d22b60b85ee4 Generative AI and Sales Productivity: Field Experiments in Online Reta — per person: coder2 true, gold false (decided) — set on the adjudication dataset (calibration adjudication v2 coder1)
- 1e5ca8a844d7 Coaching or Crutching? The Impact of AI Collaboration Modalities on Jo — work outcome: coder2 false, gold true (decided) — set on the adjudication dataset (calibration adjudication v2 coder1)
- 6577a6755ef0 Generative AI Based Learning In Computer Scince For Beginners — work outcome: coder2 false, gold true (decided) — set on the adjudication dataset (calibration adjudication v2 coder1)
- 8161929b9a47 AI-ASSISTED LEARNING VS TRADITIONAL METHODS: A COMPARATIVE STUDY OF ST — work outcome: coder2 false, gold true (decided) — set on the adjudication dataset (calibration adjudication v2 coder1)
- d22b60b85ee4 Generative AI and Sales Productivity: Field Experiments in Online Reta — work outcome: coder2 false, gold true (decided) — set on the adjudication dataset (calibration adjudication v2 coder1)
- 1e5ca8a844d7 Coaching or Crutching? The Impact of AI Collaboration Modalities on Jo — verdict: coder2 exclude, gold include — set on the adjudication dataset (calibration adjudication v2 coder1)
- 6577a6755ef0 Generative AI Based Learning In Computer Scince For Beginners — verdict: coder2 exclude, gold include — set on the adjudication dataset (calibration adjudication v2 coder1)
- 8161929b9a47 AI-ASSISTED LEARNING VS TRADITIONAL METHODS: A COMPARATIVE STUDY OF ST — verdict: coder2 exclude, gold include — set on the adjudication dataset (calibration adjudication v2 coder1)
- ff417ba2920f The Implications of Artificial Intelligence Feedback for Worker Produc — verdict: coder2 include, gold exclude — set on the adjudication dataset (calibration adjudication v2 coder1)

## coder3: cells that differ from the gold (3)

- 9c03339cebe4 Can Banning AI-generated Content Save User-Generated Q&A Platforms? — design: coder3 false, gold true (decided) — set on the adjudication dataset (calibration adjudication v2 coder1)
- 0ae086733d81 Gender Differences in the Use of ChatGPT as Generative Artificial Inte — per person: coder3 false, gold true (decided) — set on the adjudication dataset (calibration adjudication v2 coder1)
- 0ae086733d81 Gender Differences in the Use of ChatGPT as Generative Artificial Inte — verdict: coder3 exclude, gold include — set on the adjudication dataset (calibration adjudication v2 coder1)

## model: cells that differ from the gold (40)

- 37e8d8fd459d AI- and Big Data-Driven Innovation in Vocational Education: A Case Stu — AI treatment: model false, gold true (adjudicated) — learning outcome- students aren't using the AI to complete a task but to learn sth
- 52cebb82ddd2 Effect of an AI-Based Clinical Decision Support System on Surgeons' Pr — AI treatment: model false, gold true (one coder)
- adc2e1f5559d Artificial Intelligence Enhances Human Creativity Through Real-Time Ev — AI treatment: model false, gold true (one coder)
- 80d87a2d68ad Impact of an AI medical scribe after 375 000 notes generated across ca — design: model true, gold false (decided) — AI medical scribe after 375 000 notes: retrospective survey with recalled baseline is not a comparison design
- 057d94eaeba5 Economic Evaluation of the Use of Artificial Intelligence in Stress Ec — per person: model false, gold true (adjudicated) — not GenAI
- 12f0bb0cf974 Large language model-assisted triage in sexual health clinics: Accurac — per person: model false, gold true (adjudicated)
- 3c64a86d7ceb The Application of AI in Primary Care General Practitioners' Practice： — per person: model false, gold true (one coder)
- 9c03339cebe4 Can Banning AI-generated Content Save User-Generated Q&A Platforms? — per person: model false, gold true (adjudicated) — set on the adjudication dataset (calibration adjudication v2 coder1)
- 9ca08cf8e20f AI-Based EMG Reporting: A Randomized Controlled Trial — per person: model false, gold true (one coder)
- debcb5d23d89 Application of Narrative and AI-Assisted Follow-Up After Voluntary Med — per person: model false, gold true (one coder)
- 170c398fbad7 Impact of an AI-based laparoscopic cholecystectomy coaching program on — work outcome: model true, gold false (one coder) — AI-based laparoscopic coaching: computer-vision scoring of surgical phases is image-analysis software; the criteria exclude it (as they do predictive radiology AI)
- 1fbefde6583e Beyond Barriers: Generative Artificial Intelligence as a Catalyst for  — work outcome: model true, gold false (one coder)
- 2ff07497c0ed A randomized controlled trial on evaluating clinician-supervised gener — work outcome: model false, gold true (one coder)
- 340cea3cbaf9 Effects of Gen AI in Enhancing Pre-service Teachers' Instructional Des — work outcome: model false, gold true (one coder)
- 4691351b4b82 On Worker Behavior in the AI-Enabled Service Triad — work outcome: model true, gold false (one coder)
- 57162b9da1cd "can You Tell Me?": Designing Copilots to Support Human Judgement in O — work outcome: model true, gold false (consensus)
- 6933be654d01 From Blueprint to Brilliance: ChatGPT-Driven improvements in Pre-Servi — work outcome: model false, gold true (one coder)
- 6b4381ee3bae How AI-Generated Prompts Shape Emotional Expression in Digital Drawing — work outcome: model true, gold false (decided) — Digital drawing and emotional expression: not a work outcome
- 8ad73b0a2e8a Exploring the Impact of Different Tools on Metacognitive Performance — work outcome: model false, gold true (decided) — set on the adjudication dataset (calibration adjudication v2 coder1)
- 8c71242fbdd4 How AI Agents Reshape Knowledge Work: Autonomy, Efficiency, and Scope — work outcome: model false, gold true (consensus)
- 8e1bd383f451 Investigating Collaborative Knowledge Construction Among Pre-Service T — work outcome: model false, gold true (decided) — set on the adjudication dataset (calibration adjudication v2 coder1)
- 9c03339cebe4 Can Banning AI-generated Content Save User-Generated Q&A Platforms? — work outcome: model true, gold false (adjudicated) — set on the adjudication dataset (calibration adjudication v2 coder1)
- 9dcb74e22d4e Unraveling the Impact: An Empirical Investigation of ChatGPT’s Exclusi — work outcome: model true, gold false (decided) — ChatGPT's exclusion from Stack Overflow: platform contributions from trace data (a natural experiment); not a T1 work outcome; a T3 candidate
- a1b85b3fc72f Does scientific writing converge to U.S. english? evidence from genera — work outcome: model false, gold true (decided) — outcome is convergence to US english - don't see this as a work performance measure?
- 12f0bb0cf974 Large language model-assisted triage in sexual health clinics: Accurac — verdict: model exclude, gold include
- 1fbefde6583e Beyond Barriers: Generative Artificial Intelligence as a Catalyst for  — verdict: model include, gold exclude
- 2ff07497c0ed A randomized controlled trial on evaluating clinician-supervised gener — verdict: model exclude, gold include
- 340cea3cbaf9 Effects of Gen AI in Enhancing Pre-service Teachers' Instructional Des — verdict: model exclude, gold include
- 52cebb82ddd2 Effect of an AI-Based Clinical Decision Support System on Surgeons' Pr — verdict: model exclude, gold include
- 57162b9da1cd "can You Tell Me?": Designing Copilots to Support Human Judgement in O — verdict: model include, gold exclude
- 6933be654d01 From Blueprint to Brilliance: ChatGPT-Driven improvements in Pre-Servi — verdict: model exclude, gold include
- 6b4381ee3bae How AI-Generated Prompts Shape Emotional Expression in Digital Drawing — verdict: model include, gold exclude — Digital drawing and emotional expression: not a work outcome
- 80d87a2d68ad Impact of an AI medical scribe after 375 000 notes generated across ca — verdict: model include, gold exclude — AI medical scribe after 375 000 notes: retrospective survey with recalled baseline is not a comparison design
- 8ad73b0a2e8a Exploring the Impact of Different Tools on Metacognitive Performance — verdict: model exclude, gold include — set on the adjudication dataset (calibration adjudication v2 coder1)
- 8c71242fbdd4 How AI Agents Reshape Knowledge Work: Autonomy, Efficiency, and Scope — verdict: model exclude, gold include
- 8e1bd383f451 Investigating Collaborative Knowledge Construction Among Pre-Service T — verdict: model exclude, gold include — set on the adjudication dataset (calibration adjudication v2 coder1)
- 9dcb74e22d4e Unraveling the Impact: An Empirical Investigation of ChatGPT’s Exclusi — verdict: model include, gold exclude — ChatGPT's exclusion from Stack Overflow: platform contributions from trace data (a natural experiment); not a T1 work outcome; a T3 candidate
- a1b85b3fc72f Does scientific writing converge to U.S. english? evidence from genera — verdict: model exclude, gold include — outcome is convergence to US english - don't see this as a work performance measure?
- adc2e1f5559d Artificial Intelligence Enhances Human Creativity Through Real-Time Ev — verdict: model exclude, gold include
- debcb5d23d89 Application of Narrative and AI-Assisted Follow-Up After Voluntary Med — verdict: model exclude, gold include
