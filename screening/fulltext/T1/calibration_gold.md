# The calibration gold standard (2026-10-31)

150 papers: verdicts {'exclude': 40, 'include': 96, 'open': 14}; T1 after the size threshold {'exclude': 40, 'yes': 40, 'n unknown': 5, 'no: n under the threshold': 51, 'open': 14}. Sources of the cells: {'one coder': 386, 'adjudicated': 115, 'decided': 20, 'consensus': 24, 'open': 1}. Adjudicated by the authors: 32 (31 verified).

Decisions appended from the adjudication export: 24 cells on 21 papers.

**Reversed decisions** (the adjudication differs from an earlier decision; the later one wins):
- e30f80a03b9c Emergent Learner Agency in Implicit Human–AI Collaboration: How Suppor — work outcome: false (2026-10-26: Emergent Learner Agency: not a work outcome) -> true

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
| coder1 | 49 | 1.00 (κ 1.00, n 49) | 0.93 (κ 0.82, n 46) | 1.00 (κ 1.00, n 47) | 1.00 (κ 1.00, n 47) | 0.94 (κ 0.87, n 49) |
| coder2 | 54 | 0.96 (κ 0.65, n 54) | 0.93 (κ 0.76, n 54) | 0.96 (κ 0.49, n 54) | 1.00 (κ 1.00, n 54) | 0.93 (κ 0.81, n 54) |
| coder3 | 43 | 1.00 (κ 1.00, n 42) | 0.97 (κ 0.91, n 38) | 0.97 (κ 0.65, n 39) | 0.97 (κ 0.79, n 36) | 0.95 (κ 0.90, n 43) |
| model | 150 | 0.92 (κ 0.70, n 141) | 0.88 (κ 0.58, n 133) | 0.96 (κ 0.27, n 136) | 0.99 (κ 0.80, n 135) | 0.86 (κ 0.68, n 136) |

## coder1: cells that differ from the gold (6)

- 0ae57f3a2520 Chatbots in the Classroom: Understanding the Impact of Chatbot Integra — work outcome: coder1 false, gold true (adjudicated) — focused on test score only?
- a1b85b3fc72f Does scientific writing converge to U.S. english? evidence from genera — work outcome: coder1 false, gold true (adjudicated) — outcome is convergence to US english - don't see this as a work performance measure?
- e30f80a03b9c Emergent Learner Agency in Implicit Human–AI Collaboration: How Suppor — work outcome: coder1 false, gold true (adjudicated)
- 0ae57f3a2520 Chatbots in the Classroom: Understanding the Impact of Chatbot Integra — verdict: coder1 exclude, gold include — focused on test score only?
- a1b85b3fc72f Does scientific writing converge to U.S. english? evidence from genera — verdict: coder1 exclude, gold include — outcome is convergence to US english - don't see this as a work performance measure?
- e30f80a03b9c Emergent Learner Agency in Implicit Human–AI Collaboration: How Suppor — verdict: coder1 exclude, gold include

## coder2: cells that differ from the gold (12)

- 170c398fbad7 Impact of an AI-based laparoscopic cholecystectomy coaching program on — AI treatment: coder2 true, gold false (decided) — AI-based laparoscopic coaching: computer-vision scoring of surgical phases is image-analysis software; the criteria exclude it (as they do predictive radiology AI)
- ff417ba2920f The Implications of Artificial Intelligence Feedback for Worker Produc — AI treatment: coder2 true, gold false (adjudicated)
- 9732db6a7b8b Clinical Implementation of an AI Algorithm for Substance Misuse Screen — per person: coder2 true, gold false (adjudicated) — i think its a work outcome but not measured per worker
- d22b60b85ee4 Generative AI and Sales Productivity: Field Experiments in Online Reta — per person: coder2 true, gold false (adjudicated)
- 1e5ca8a844d7 Coaching or Crutching? The Impact of AI Collaboration Modalities on Jo — work outcome: coder2 false, gold true (adjudicated)
- 6577a6755ef0 Generative AI Based Learning In Computer Scince For Beginners — work outcome: coder2 false, gold true (adjudicated)
- 8161929b9a47 AI-ASSISTED LEARNING VS TRADITIONAL METHODS: A COMPARATIVE STUDY OF ST — work outcome: coder2 false, gold true (adjudicated)
- d22b60b85ee4 Generative AI and Sales Productivity: Field Experiments in Online Reta — work outcome: coder2 false, gold true (adjudicated)
- 1e5ca8a844d7 Coaching or Crutching? The Impact of AI Collaboration Modalities on Jo — verdict: coder2 exclude, gold include
- 6577a6755ef0 Generative AI Based Learning In Computer Scince For Beginners — verdict: coder2 exclude, gold include
- 8161929b9a47 AI-ASSISTED LEARNING VS TRADITIONAL METHODS: A COMPARATIVE STUDY OF ST — verdict: coder2 exclude, gold include
- ff417ba2920f The Implications of Artificial Intelligence Feedback for Worker Produc — verdict: coder2 include, gold exclude

## coder3: cells that differ from the gold (5)

- 9c03339cebe4 Can Banning AI-generated Content Save User-Generated Q&A Platforms? — design: coder3 false, gold true (adjudicated)
- 0ae086733d81 Gender Differences in the Use of ChatGPT as Generative Artificial Inte — per person: coder3 false, gold true (adjudicated)
- 4f69f336a666 Enhancing Empathic Communication in Healthcare Education Through Virtu — work outcome: coder3 false, gold true (adjudicated)
- 0ae086733d81 Gender Differences in the Use of ChatGPT as Generative Artificial Inte — verdict: coder3 exclude, gold include
- 4f69f336a666 Enhancing Empathic Communication in Healthcare Education Through Virtu — verdict: coder3 exclude, gold include

## model: cells that differ from the gold (52)

- 043d0a7673fb Personality pairing improves human–AI collaboration — AI treatment: model false, gold true (adjudicated)
- 1e5ca8a844d7 Coaching or Crutching? The Impact of AI Collaboration Modalities on Jo — AI treatment: model false, gold true (adjudicated)
- 37e8d8fd459d AI- and Big Data-Driven Innovation in Vocational Education: A Case Stu — AI treatment: model false, gold true (adjudicated) — learning outcome- students aren't using the AI to complete a task but to learn sth
- 3c64a86d7ceb The Application of AI in Primary Care General Practitioners' Practice： — AI treatment: model true, gold false (one coder)
- 4691351b4b82 On Worker Behavior in the AI-Enabled Service Triad — AI treatment: model true, gold false (one coder)
- 46ed13df34b5 When Content is Goliath and Algorithm is David: The Style and Semantic — AI treatment: model false, gold true (one coder)
- 4a47eb92f39e AI-Augmented Predictions: LLM Assistants Improve Human Forecasting Acc — AI treatment: model false, gold true (one coder)
- 8aadf6a9816e How AI-Assisted Decision-Making Paradigms and Explainability Shape Hum — AI treatment: model false, gold true (one coder)
- 8c71242fbdd4 How AI Agents Reshape Knowledge Work: Autonomy, Efficiency, and Scope — AI treatment: model false, gold true (consensus)
- c14a4e6cd924 To Tell or to Ask? Comparing the Effects of Targeted vs. Socratic AI H — AI treatment: model false, gold true (adjudicated) — learning outcome
- c2994f6a8659 AI-Assisted Lesson Planning and Teacher Development: A Mixed-Methods S — AI treatment: model false, gold true (one coder) — AI-Assisted Lesson Planning: not a work outcome
- 80d87a2d68ad Impact of an AI medical scribe after 375 000 notes generated across ca — design: model true, gold false (decided) — AI medical scribe after 375 000 notes: retrospective survey with recalled baseline is not a comparison design
- 33594d56d790 Successful usage of a chatbot to standardize and automate history taki — per person: model true, gold false (one coder)
- 8e1009b68ca0 Evaluation of a Retrieval-Augmented Generation-Powered Chatbot for Pre — per person: model true, gold false (adjudicated) — unclear to me if it counts as work outcome since set up is kind of reversed?
- 9732db6a7b8b Clinical Implementation of an AI Algorithm for Substance Misuse Screen — per person: model true, gold false (adjudicated) — i think its a work outcome but not measured per worker
- 9c03339cebe4 Can Banning AI-generated Content Save User-Generated Q&A Platforms? — per person: model false, gold true (adjudicated)
- d22b60b85ee4 Generative AI and Sales Productivity: Field Experiments in Online Reta — per person: model true, gold false (adjudicated)
- 0ae57f3a2520 Chatbots in the Classroom: Understanding the Impact of Chatbot Integra — work outcome: model false, gold true (adjudicated) — focused on test score only?
- 1fbefde6583e Beyond Barriers: Generative Artificial Intelligence as a Catalyst for  — work outcome: model true, gold false (one coder)
- 2ff07497c0ed A randomized controlled trial on evaluating clinician-supervised gener — work outcome: model false, gold true (one coder)
- 4108c72f1005 Development and evaluation of an application-based system with LINE ch — work outcome: model true, gold false (one coder)
- 4691351b4b82 On Worker Behavior in the AI-Enabled Service Triad — work outcome: model true, gold false (one coder)
- 4f69f336a666 Enhancing Empathic Communication in Healthcare Education Through Virtu — work outcome: model false, gold true (adjudicated)
- 5c529dfac859 Uncovering the mediation of disciplinary literacy in the effect of GAI — work outcome: model false, gold true (one coder)
- 8ad73b0a2e8a Exploring the Impact of Different Tools on Metacognitive Performance — work outcome: model false, gold true (adjudicated)
- 8e1bd383f451 Investigating Collaborative Knowledge Construction Among Pre-Service T — work outcome: model false, gold true (adjudicated)
- 9c03339cebe4 Can Banning AI-generated Content Save User-Generated Q&A Platforms? — work outcome: model true, gold false (adjudicated)
- 9dcb74e22d4e Unraveling the Impact: An Empirical Investigation of ChatGPT’s Exclusi — work outcome: model true, gold false (decided) — ChatGPT's exclusion from Stack Overflow: platform contributions from trace data (a natural experiment); not a T1 work outcome; a T3 candidate
- c14a4e6cd924 To Tell or to Ask? Comparing the Effects of Targeted vs. Socratic AI H — work outcome: model false, gold true (adjudicated) — learning outcome
- d22b60b85ee4 Generative AI and Sales Productivity: Field Experiments in Online Reta — work outcome: model false, gold true (adjudicated)
- e30f80a03b9c Emergent Learner Agency in Implicit Human–AI Collaboration: How Suppor — work outcome: model false, gold true (adjudicated)
- e4335453631c Balancing Artificial Intelligence and Human Guidance in Teacher Educat — work outcome: model false, gold true (decided) — Balancing AI and Human Guidance in Teacher Education: AI as the treatment (AI-guided vs instructor-led)
- f7628adde73a Can ChatGPT Ease Digital Fatigue? Short-Cycle Content Curation for Uni — work outcome: model true, gold false (adjudicated) — lecture preparation is not a work task
- 043d0a7673fb Personality pairing improves human–AI collaboration — verdict: model exclude, gold include
- 0ae57f3a2520 Chatbots in the Classroom: Understanding the Impact of Chatbot Integra — verdict: model exclude, gold include — focused on test score only?
- 1e5ca8a844d7 Coaching or Crutching? The Impact of AI Collaboration Modalities on Jo — verdict: model exclude, gold include
- 1fbefde6583e Beyond Barriers: Generative Artificial Intelligence as a Catalyst for  — verdict: model include, gold exclude
- 2ff07497c0ed A randomized controlled trial on evaluating clinician-supervised gener — verdict: model exclude, gold include
- 3c64a86d7ceb The Application of AI in Primary Care General Practitioners' Practice： — verdict: model include, gold exclude
- 46ed13df34b5 When Content is Goliath and Algorithm is David: The Style and Semantic — verdict: model exclude, gold include
- 4a47eb92f39e AI-Augmented Predictions: LLM Assistants Improve Human Forecasting Acc — verdict: model exclude, gold include
- 4f69f336a666 Enhancing Empathic Communication in Healthcare Education Through Virtu — verdict: model exclude, gold include
- 80d87a2d68ad Impact of an AI medical scribe after 375 000 notes generated across ca — verdict: model include, gold exclude — AI medical scribe after 375 000 notes: retrospective survey with recalled baseline is not a comparison design
- 8ad73b0a2e8a Exploring the Impact of Different Tools on Metacognitive Performance — verdict: model exclude, gold include
- 8c71242fbdd4 How AI Agents Reshape Knowledge Work: Autonomy, Efficiency, and Scope — verdict: model exclude, gold include
- 8e1009b68ca0 Evaluation of a Retrieval-Augmented Generation-Powered Chatbot for Pre — verdict: model include, gold exclude — unclear to me if it counts as work outcome since set up is kind of reversed?
- 8e1bd383f451 Investigating Collaborative Knowledge Construction Among Pre-Service T — verdict: model exclude, gold include
- 9dcb74e22d4e Unraveling the Impact: An Empirical Investigation of ChatGPT’s Exclusi — verdict: model include, gold exclude — ChatGPT's exclusion from Stack Overflow: platform contributions from trace data (a natural experiment); not a T1 work outcome; a T3 candidate
- c14a4e6cd924 To Tell or to Ask? Comparing the Effects of Targeted vs. Socratic AI H — verdict: model exclude, gold include — learning outcome
- e30f80a03b9c Emergent Learner Agency in Implicit Human–AI Collaboration: How Suppor — verdict: model exclude, gold include
- e4335453631c Balancing Artificial Intelligence and Human Guidance in Teacher Educat — verdict: model exclude, gold include — Balancing AI and Human Guidance in Teacher Education: AI as the treatment (AI-guided vs instructor-led)
- f7628adde73a Can ChatGPT Ease Digital Fatigue? Short-Cycle Content Curation for Uni — verdict: model include, gold exclude — lecture preparation is not a work task
